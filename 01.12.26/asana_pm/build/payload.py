"""מדפיס את הקלט לכלי create_project עבור פרויקט אחד (לפי מספר)."""
import json, sys
data = json.load(open("build/projects.json", encoding="utf-8"))
p = data[int(sys.argv[1]) - 1]
sections = {}
for t in p["tasks"]:
    task = {"name": t["name"], "due_on": t["due"], "assignee": "me"}
    if not t["milestone"] and t["start"] != t["due"]:
        task["start_on"] = t["start"]
    if t["milestone"]:
        task["resource_subtype"] = "milestone"
    elif t["kind"] == "אישור לקוח" and "היתר" not in t["name"]:
        task["resource_subtype"] = "approval"
        task["approval_status"] = "approved" if t["completed"] else "pending"
    if t["completed"]:
        task["completed"] = True
    task["notes"] = f'צוות / קבלן: {t["team"]}' + (f' · עלות משוערת: ₪{t["cost"]:,}' if t["cost"] else "")
    sections.setdefault(t["section"], []).append(task)
out = {"name": p["name"], "start_on": p["start_on"], "due_on": p["due_on"],
       "notes": f'שלב נוכחי (2 בדצמבר 2026): {p["stage"]}. פרויקט בדוי לשיעור Asana.',
       "sections": [{"sectionName": k, "tasks": v} for k, v in sections.items()]}
print(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
