import json, sys, time
# Adds a wall-clock timestamp to every JSONL event (stream-json has none).
for line in sys.stdin:
    t = time.time()
    line = line.rstrip("\n")
    if not line:
        continue
    try:
        obj = json.loads(line)
        if not isinstance(obj, dict):
            obj = {"_value": obj}
    except ValueError:
        obj = {"_raw": line}
    obj["_ts"] = t
    sys.stdout.write(json.dumps(obj) + "\n")
    sys.stdout.flush()
