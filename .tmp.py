import json
d=json.load(open(r"N:\Witnis\.tmp-w.json",encoding="utf-8-sig"))
print("private", d.get("private"), "public", d.get("public"), "html", d.get("html_url"))
