"""Structural oracle for refactor-abbreviator.

Usage: python3 check_structure.py <workspace>
Prints a JSON object; exit code 0 = pass.
"""
import json
import re
import sys
from pathlib import Path

ws = Path(sys.argv[1])
pkg = ws / "src/main/java/org/apache/commons/lang3"
checks = {}

abbrev = pkg / "StringAbbreviator.java"
checks["abbreviator_exists"] = abbrev.is_file()
src = abbrev.read_text() if abbrev.is_file() else ""
checks["abbreviator_final_package_private"] = bool(re.search(r"^\s*final\s+class\s+StringAbbreviator\b", src, re.M)) \
    and not re.search(r"public\s+(final\s+)?class\s+StringAbbreviator", src)
checks["abbreviator_private_ctor"] = bool(re.search(r"private\s+StringAbbreviator\s*\(", src))

su = (pkg / "StringUtils.java").read_text()
# Every public static abbreviate*/abbreviateMiddle method body must be a single delegating return.
methods = list(re.finditer(r"public static String (abbreviate\w*)\(([^)]*)\)\s*\{", su))
delegating = []
for m in methods:
    depth, i = 1, m.end()
    while depth and i < len(su):
        depth += {"{": 1, "}": -1}.get(su[i], 0)
        i += 1
    body = su[m.end():i - 1]
    stmts = [s for s in (l.strip() for l in body.splitlines()) if s and not s.startswith("//")]
    ok = len(stmts) == 1 and stmts[0].startswith("return StringAbbreviator.")
    delegating.append({"method": f"{m.group(1)}({m.group(2).strip()})", "delegates": ok})
checks["public_overloads_kept"] = len(methods) == 5
checks["all_delegate"] = bool(methods) and all(d["delegates"] for d in delegating)

passed = all(checks.values())
print(json.dumps({"passed": passed, "checks": checks, "methods": delegating}))
sys.exit(0 if passed else 1)
