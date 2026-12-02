"""מדפיס את הקלט ל-update_tasks: לכל משימה, המשימות שהיא תלויה בהן (Blocked by).
שימוש: python3 build/deps.py N gid1 gid2 ...  (ה-GIDs בסדר שבו create_project החזיר אותם)
"""
import json, sys
n = int(sys.argv[1])
p = json.load(open("build/projects.json", encoding="utf-8"))[n - 1]
order = []                                    # אותו סדר כמו ב-payload.py: מקובץ לפי מקטע
for sec in dict.fromkeys(t["section"] for t in p["tasks"]):
    order += [t for t in p["tasks"] if t["section"] == sec]
gids = sys.argv[2:]
assert len(gids) == len(order), (len(gids), len(order))
by_key = {t["key"]: g for t, g in zip(order, gids)}
json.dump({t["name"]: g for t, g in zip(order, gids)},
          open(f"build/created/{n}.json", "w", encoding="utf-8"), ensure_ascii=False)
out = [{"task": by_key[t["key"]], "add_dependencies": [by_key[d] for d in t["deps"]]}
       for t in p["tasks"] if t["deps"]]
print(json.dumps(out, separators=(",", ":")))
