import json,sys
raw=sys.stdin.read()
try:
 d=json.loads(raw)
 print(sys.argv[1], "private=", d.get("private"), "public=", d.get("public"), "msg=", d.get("message") or d.get("messages"))
except Exception as e:
 print(sys.argv[1], "raw", raw[:200], e)
