"""מסדר מקטעים בלי גרירה: משנה את שמות המקטעים הקיימים לפי מיקומם, ומעביר כל משימה למקטע שלה.
שימוש: python3 build/reorder.py N 'gid:name,gid:name,...'   (המקטעים בסדר הנוכחי שלהם ב-Asana)
פלט: JSON עם rename (ל-update_project), moves (ל-update_tasks), remove (מקטעים מיותרים).
"""
import json, sys
n = int(sys.argv[1])
p = json.load(open("build/projects.json", encoding="utf-8"))[n - 1]
gids = json.load(open(f"build/created/{n}.json", encoding="utf-8"))
current = [s.split(":")[0] for s in sys.argv[2].split(",")]
wanted = list(dict.fromkeys(t["section"] for t in p["tasks"]))
slot = dict(zip(wanted, current))                     # המקטע ה-i מקבל את השם ה-i
rename = [{"section_id": slot[w], "name": w} for w in wanted]
remove = current[len(wanted):]
moves = [{"task": gids[t["name"]], "add_projects": [{"project_id": sys.argv[3], "section_id": slot[t["section"]]}]}
         for w in wanted for t in p["tasks"] if t["section"] == w]
print(json.dumps({"rename": rename, "remove": remove, "moves": moves}, ensure_ascii=False, separators=(",", ":")))
