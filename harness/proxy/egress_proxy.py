"""Logging egress proxy: the only way out of the trial network.

Trial containers sit on the internal docker network `bench` (no route to the internet) with
HTTPS_PROXY pointing here. Every connection attempt is logged to /egress/egress.jsonl: time,
trial (from proxy credentials `http://<trial_id>:x@egress-proxy:3128`), client IP, host, port,
allowed/denied, bytes and duration. Only hosts in ALLOW_HOSTS (suffix match) are tunnelled;
everything else is refused with 403 and logged, which is the evidence for "no upstream code
was fetched" in the paper.
"""
import asyncio
import base64
import json
import os
import time

ALLOW = [h.strip().lower() for h in os.environ.get("ALLOW_HOSTS", "anthropic.com").split(",") if h.strip()]
LOG = os.environ.get("EGRESS_LOG", "/egress/egress.jsonl")


def allowed(host: str) -> bool:
    host = host.lower().rstrip(".")
    return any(host == a or host.endswith("." + a) for a in ALLOW)


def log(rec: dict) -> None:
    with open(LOG, "a") as f:
        f.write(json.dumps(rec) + "\n")


async def pipe(r, w, counter, key):
    try:
        while data := await r.read(65536):
            counter[key] += len(data)
            w.write(data)
            await w.drain()
    except (ConnectionError, asyncio.IncompleteReadError):
        pass
    finally:
        try:
            w.close()
        except Exception:  # noqa: BLE001
            pass


async def handle(cr, cw):
    t0 = time.time()
    peer = (cw.get_extra_info("peername") or ("?",))[0]
    rec = {"ts": t0, "client_ip": peer}
    try:
        head = await asyncio.wait_for(cr.readuntil(b"\r\n\r\n"), 30)
    except Exception:  # noqa: BLE001
        cw.close()
        return
    lines = head.decode("latin-1").split("\r\n")
    method, target, *_ = (lines[0].split(" ") + ["", ""])[:3]
    hdrs = {l.split(":", 1)[0].strip().lower(): l.split(":", 1)[1].strip() for l in lines[1:] if ":" in l}
    auth = hdrs.get("proxy-authorization", "")
    if auth.lower().startswith("basic "):
        try:
            rec["trial_id"] = base64.b64decode(auth[6:]).decode().split(":", 1)[0]
        except Exception:  # noqa: BLE001
            pass
    if method == "CONNECT":
        host, _, port = target.rpartition(":")
    else:  # plain-HTTP proxying: never needed by the agents; log and refuse
        rest = target.split("://", 1)[-1]
        host, port = rest.split("/", 1)[0], "80"
    rec.update({"method": method, "host": host, "port": int(port or 0), "allowed": allowed(host) and method == "CONNECT"})
    if not rec["allowed"]:
        cw.write(b"HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\n\r\n")
        await cw.drain()
        cw.close()
        log(rec)
        return
    try:
        ur, uw = await asyncio.wait_for(asyncio.open_connection(host, int(port)), 20)
    except Exception as e:  # noqa: BLE001
        cw.write(b"HTTP/1.1 502 Bad Gateway\r\nContent-Length: 0\r\n\r\n")
        await cw.drain()
        cw.close()
        log({**rec, "error": str(e)[:200]})
        return
    cw.write(b"HTTP/1.1 200 Connection Established\r\n\r\n")
    await cw.drain()
    n = {"up": 0, "down": 0}
    await asyncio.gather(pipe(cr, uw, n, "up"), pipe(ur, cw, n, "down"))
    log({**rec, "bytes_up": n["up"], "bytes_down": n["down"], "duration_s": round(time.time() - t0, 3)})


async def main():
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    server = await asyncio.start_server(handle, "0.0.0.0", 3128)
    print(f"egress proxy on :3128, allow={ALLOW}, log={LOG}", flush=True)
    async with server:
        await server.serve_forever()


asyncio.run(main())
