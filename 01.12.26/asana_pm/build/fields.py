"""מדפיס update_tasks שממלא את «צוות / קבלן» ו«עלות משוערת» לכל משימה בפרויקט N.
שימוש: python3 build/fields.py N TEAM_FIELD COST_FIELD  (ה-GIDs של השדות באותו פרויקט)
"""
import json, sys
n, team_f, cost_f = int(sys.argv[1]), sys.argv[2], sys.argv[3]
opts = json.load(open("build/created/field_options.json", encoding="utf-8"))
p = json.load(open("build/projects.json", encoding="utf-8"))[n - 1]
gid = json.load(open(f"build/created/{n}.json", encoding="utf-8"))
out = []
for t in p["tasks"]:
    cf = {team_f: opts[t["team"]]}
    if t["cost"]:
        cf[cost_f] = t["cost"]
    out.append({"task": gid[t["name"]], "custom_fields": cf})
print(json.dumps(out, separators=(",", ":")))
