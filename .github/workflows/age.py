#!/usr/bin/env python3
# Prints the age in seconds of evo-status.json (passed as stdin JSON).
# Exit 1 if timestamp missing/unparseable (caller stays silent).
import json, sys, datetime
d = json.load(sys.stdin)
ts = (d.get("updated") or "").replace("Z", "+00:00")
if not ts:
    sys.exit(1)
try:
    t = datetime.datetime.fromisoformat(ts)
except ValueError:
    sys.exit(1)
if t.tzinfo is None:
    t = t.replace(tzinfo=datetime.timezone.utc)
age = (datetime.datetime.now(datetime.timezone.utc) - t).total_seconds()
print(int(age))
