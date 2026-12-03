"""מייצר את קובצי המצגת «638 לידים מדפי נחיתה ל-CRM דרך Make» תחת presentation/project/.

אותו תיקון RTL כמו במצגות הקודמות: Slides מתעלם מ-direction, ולכן כל טקסט ב-p/h1-h3/td/th
עטוף ב-RLE…PDF (חוץ מ-class שמכיל ltr), וכל שורת טבלה נכתבת בסדר תאים הפוך.
"""
import json, re, os

ROOT = os.path.join(os.path.dirname(__file__), "..", "presentation")
P = os.path.join(ROOT, "project")
os.makedirs(os.path.join(P, "slides"), exist_ok=True)

B = {  # הצילומים שהועלו לארטיפקט, לפי שם הקובץ ב-docs/shots/
    "01": "e6ad8c6f3a4b0b025a8e7d69deb03917", "02": "4d3752ae3369f618a0af3a5df8798e6d",
    "03": "5282691f31664269a048576304568473", "04": "ff36a17875ce60aaae514ad06b02ed4b",
    "05": "735dc15d2bd9e5e35cdec7818008720e", "10": "e411502dbbcbcdfaa6df64a94b8517b3",
    "11": "3714e250dd69edd3c4b610ebc4c0fc3b", "12": "7eeb6667e94ba487c3505fb32ee2d615",
    "13": "0240402924e57fc3122728fd2ee23655", "14": "09244eb7acbcd8163a55e996a56ede41",
    "15": "d358dd27cba5a7a67792163096b45719", "20": "78c59744641eb0deb83bc1167f30b8a2",
    "21": "56c46fda78ef53a4b2fc4b5b3a9c3bff", "22": "6abc4f314ed061b653e8a4f01469a0aa",
    "23": "179553232398162586ebef6e983ba5e0", "24": "1a6a8fa8e82f296201af2d99bde593db",
    "25": "f079e3d97c5ea50969fc27fd12b97ce4", "30": "075eb3dcb7099d8f5567e6a73fd3702f",
    "31": "934d1ad40e9752f3c1df769f6836f651", "32": "34f3742e7b75500808b00754c9aad90c",
    "33": "60a6df03c4a2435c7fc2a418f52a2378", "34": "c9517db8ad888fe74af123e0020217ec",
    "40": "ef5f5929d786f7ac7ee3d7dd3a606607", "41": "6d790d3638e81c2c4963788b37b87e1e",
    "42": "5d520bf8dc1f26d8757144d763c1f850", "43": "bfbf0ee736b35feec9d8888657026289",
    "44": "3d595dffced0bd0fbdeaa5e2a21987ec",
}
img = lambda k: f"/_blob/{B[k]}"
# צבעי היעדים: a = monday, b = HubSpot, c = Asana, d = Make / כללי
COL = {"a": "#5B45C9", "b": "#E07A3F", "c": "#17796D", "d": "#F2C14E"}


# ---------- רכיבים ----------
def router(hot=None):
    """המוטיב: קו אחד נכנס מימין לנתב, ויוצאים ממנו ארבעה קווים לארבעה יעדים."""
    ys = {"a": 220, "c": 440, "b": 660, "d": 880}
    out = ['<svg class="fork" aria-label="קו אחד שמתפצל בנתב לארבעה יעדים" width="560" height="1080" viewBox="0 0 560 1080">']
    out.append('<path d="M560 540 L440 540" stroke="#F1F2F4" stroke-width="8" stroke-linecap="round"/>')
    for k, y in ys.items():
        op = "1" if hot in (None, k) else "0.3"
        w = "14" if hot == k else "8"
        out.append(f'<path d="M440 540 C300 540 260 {y} 48 {y}" stroke="{COL[k]}" stroke-opacity="{op}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')
        out.append(f'<circle cx="48" cy="{y}" r="14" fill="{COL[k]}" fill-opacity="{op}"/>')
    out.append('<circle cx="440" cy="540" r="34" fill="#F2C14E"/><circle cx="440" cy="540" r="14" fill="#1F2A44"/>')
    out.append("</svg>")
    return "".join(out)


def head(eyebrow, title, cls="t"):
    return f'<div class="head">\n<p class="eyebrow">{eyebrow}</p>\n<h2 class="{cls}">{title}</h2>\n</div>'


def shot(id_, o, eyebrow, title, bodies, k, alt, note):
    b = "\n".join(f'<p class="body">{x}</p>' for x in bodies)
    return f'''<section id="{id_}" class="shot o{o}">
<div class="side">
<p class="eyebrow">{eyebrow}</p>
<h2 class="ts">{title}</h2>
{b}
</div>
<img class="shotimg" src="{img(k)}" alt="{alt}">
<aside>{note}</aside>
</section>'''


def pair(id_, o, eyebrow, title, a, b, note):
    figs = "".join(f'<div class="fig"><img class="figimg" src="{img(k)}" alt="{alt}"><p class="cap">{cap}</p></div>' for k, alt, cap in (a, b))
    return f'''<section id="{id_}" class="o{o}">
{head(eyebrow, title, "ts")}
<div class="pair">
{figs}
</div>
<aside>{note}</aside>
</section>'''


def part(id_, eyebrow, title, lead, note, hot=None, h="h2"):
    return f'''<section id="{id_}" class="part" data-transition="fade">
{router(hot)}
<p class="eyebrow">{eyebrow}</p>
<{h} class="display">{title}</{h}>
<p class="lead">{lead}</p>
<aside>{note}</aside>
</section>'''


def cards(items, cls="cards"):
    out = [f'<div class="{cls}">']
    for it in items:
        tag = f'<p class="tag{(" " + it["tagcls"]) if it.get("tagcls") else ""}">{it["tag"]}</p>' if it.get("tag") else ""
        en = f'<p class="en ltr">{it["en"]}</p>' if it.get("en") else ""
        num = f'<p class="num">{it["num"]}</p>' if it.get("num") else ""
        extra = (" hl" if it.get("hl") else "") + ((" o" + it["o"]) if it.get("o") else "")
        out.append(f'<div class="card{extra}">{tag}{num}<h3 class="ct">{it["t"]}</h3>{en}<p class="body">{it["b"]}</p></div>')
    out.append("</div>")
    return "\n".join(out)


def table(header, rows, widths, hl=()):
    """header/rows נכתבים מימין לשמאל (כפי שקוראים). הפונקציה הופכת לסדר ה-HTML."""
    w = list(reversed(widths))
    hs = "".join(f'<th style="width:{w[i]}%; text-align:right">{c}</th>' for i, c in enumerate(reversed(header)))
    out = ['<table class="tb">', f"<tr>{hs}</tr>"]
    for i, r in enumerate(rows):
        cls = ' class="hl"' if i in hl else ""
        out.append(f"<tr{cls}>" + "".join(f"<td>{c}</td>" for c in reversed(r)) + "</tr>")
    out.append("</table>")
    return "\n".join(out)


def flow(steps):
    out = ['<div class="funnel">']
    for i, (t, k) in enumerate(steps):
        if i:
            out.append('<x-shape kind="arrow-left" class="arrow"></x-shape>')
        out.append(f'<p class="step{(" " + k) if k else ""}">{t}</p>')
    out.append("</div>")
    return "\n".join(out)


def code(lines):
    """בלוק קוד: שורה לכל <br>, משמאל לימין, בלי עטיפת RTL."""
    return '<p class="code ltr">' + "<br>".join(lines) + "</p>"


S = {}

# ===================== פתיחה =====================
S["cover"] = f'''<section id="cover" class="part" data-transition="fade">
{router(None)}
<p class="eyebrow">קורס A638 · 3 בדצמבר 2026</p>
<h1 class="display">מטופס באתר ל-CRM, דרך Make</h1>
<p class="lead">ארבעה דפי נחיתה, תרחיש אחד ב-Make, ושלוש מערכות יעד: monday, HubSpot ו-Asana. כל שלב כפי שבנינו אותו, כולל כל מה שנשבר בדרך.</p>
<aside>מצגת תיעוד. כל צילום כאן נלקח מהחשבונות שבנינו ב-3 בדצמבר 2026, וכל ליד שמופיע בה הוא ליד בדיקה עם פרטים בדויים.</aside>
</section>'''

S["why"] = f'''<section id="why" class="dark">
<p class="eyebrow">הבעיה</p>
<h2 class="t">הטופס יושב באתר שלכם. הלידים צריכים להגיע למערכת אחרת.</h2>
<p class="lead">לטופס המובנה של monday או של HubSpot יש מחיר: העיצוב, הדומיין והשדות שלהם. דף נחיתה משלכם נותן חופש, אבל אז <span class="strong">מישהו צריך להעביר את הליד</span>.</p>
{cards([
 {"t": "הדף", "en": "Vercel", "b": "HTML רגיל, בעיצוב של העסק, בדומיין שלכם.", "tag": "מציג", "tagcls": "mid"},
 {"t": "השרת הקטן", "en": "api/lead.js", "b": "מקבל את הטופס, בודק אותו ושולח הלאה. הכתובת של Make לא נחשפת לגולש.", "tag": "בודק", "tagcls": "mid"},
 {"t": "הגשר", "en": "Make", "b": "מקבל JSON, מחליט לאן הוא הולך, ויוצר רשומה במערכת היעד.", "tag": "מעביר", "tagcls": "od"},
])}
<aside>למה לא שולחים ישר מהדפדפן ל-Make? כי אז כתובת ה-webhook יושבת בקוד הדף, וכל מי שפותח את כלי המפתחים יכול להציף אותה. פונקציית השרת מחזיקה את הכתובת במשתנה סביבה.</aside>
</section>'''

S["arch"] = f'''<section id="arch">
{head("המבנה", "ליד אחד, חמש תחנות")}
{flow([("טופס בדף", ""), ("api/lead", ""), ("webhook", ""), ("נתב + מסננים", "win"), ("CRM", "")])}
{table(["תחנה", "מה קורה בה", "איפה"], [
 ["טופס", "הגולש ממלא, הדפדפן שולח JSON עם מזהה העסק", "assets/form.js"],
 ["פונקציית שרת", "שדות חובה, מלכודת לבוטים, טלפון בפורמט E.164, ערכים פנימיים ל-HubSpot", "api/lead.js ב-Vercel"],
 ["webhook", "כתובת אחת שמקבלת את כל העסקים", "Make, מודול 1"],
 ["נתב", "ארבעה מסלולים, ומסנן על business בכל אחד", "Make, מודול 2"],
 ["יעד", "פריט, איש קשר ועסקה, או משימה", "monday · HubSpot · Asana"],
], [18, 52, 30], hl=(3,))}
<aside>התחנה המעניינת היא הנתב: תרחיש אחד לכל העסקים. בתוכנית החינמית של Make מותרים שני תרחישים פעילים בלבד, ולכן זו לא רק אלגנטיות.</aside>
</section>'''

S["four"] = f'''<section id="four">
{head("ארבעה עסקים", "כל עסק, והמערכת שלו")}
{table(["עסק", "דף", "יעד", "מה נוצר"], [
 ["קורת גג — תיווך", "/korat-gag/", "monday (analiza)", "פריט בלוח «לידים», קבוצת «לידים חדשים»"],
 ["מסלול — יבוא רכב", "/maslul/", "HubSpot", "איש קשר, ועסקה מקושרת בצינור «מכירת רכב»"],
 ["ממדי העתיד — שיפוצים", "/mimadey/", "Asana", "משימה במקטע «ליד חדש»"],
 ["סלע ואורן — עורכי דין", "/sela-oren/", "monday (TMX)", "פריט בלוח «פניות ולידים», קבוצת «פניות פתוחות»"],
], [26, 16, 18, 40])}
<p class="path">‫כתובת: <span class="ltr">a638-landing-pages.vercel.app</span>‬</p>
<aside>שני עסקים הולכים ל-monday, אבל לשני חשבונות שונים. ב-Make זה פשוט חיבור אחר באותו סוג מודול, וזה הלקח: החיבור הוא חלק מהמודול, לא מהתרחיש.</aside>
</section>'''

S["pages1"] = pair("pages1", "a", "הדפים", "כל דף בצבעי העסק שלו",
    ("02", "דף הנחיתה של קורת גג", "קורת גג: מה מחפשים, אזור ותקציב"),
    ("03", "דף הנחיתה של מסלול", "מסלול: דגם, ושדות טרייד-אין שנפתחים ב«כן»"),
    "השדות בכל טופס נבחרו לפי מה שהלוח או האובייקט ביעד יודעים לקבל. זה סדר העבודה הנכון: מתחילים מהיעד, ובונים את הטופס אחריו.")

S["pages2"] = pair("pages2", "c", "הדפים", "ועוד שניים",
    ("04", "דף הנחיתה של ממדי העתיד", "ממדי העתיד: מה בונים ומתי מתחילים"),
    ("05", "דף הנחיתה של סלע ואורן", "סלע ואורן: תחום ושירות, באותן תוויות כמו בלוח"),
    "בסלע ואורן הערכים ברשימות זהים אות באות לתוויות בעמודות של monday. כך Make ממפה תווית לתווית בלי טבלת תרגום.")

# ===================== חלק א׳ — הצנרת =====================
S["part-pipe"] = part("part-pipe", "חלק א׳", "הצנרת: מהדף ל-webhook", "פונקציית שרת קטנה, ו-webhook שצריך תרחיש שמאזין לו.", "החלק הזה זהה לכל ארבעת העסקים.", "d")

S["server"] = f'''<section id="server">
{head("api/lead.js", "מה עושה פונקציית השרת", "t")}
{cards([
 {"o": "d", "t": "מסננת", "b": "מקבלת רק את השדות שמוגדרים לעסק, ומחזירה 400 אם חסר שדה חובה."},
 {"o": "d", "t": "מפילה בוטים", "b": "שדה website מוסתר. אדם לא רואה אותו; בוט שממלא אותו מקבל «הצלחה», ושום דבר לא נשלח."},
 {"o": "d", "t": "מנרמלת", "b": "טלפון ל-E.164, ובמסלול גם תרגום לערכים הפנימיים של HubSpot."},
 {"o": "d", "t": "מסתירה", "b": "הכתובת של Make במשתנה סביבה. בלי המשתנה: מדפיסה ללוג ולא שולחת."},
])}
{code(['{ "business": "maslul", "crm": "hubspot",', '  "lead": { "name": "…", "phone_e164": "+972525550177", "hs": {…} },', '  "tracking": { "utm_source": "class-demo", "page": "/maslul/" } }'])}
<aside>המבנה שמגיע ל-Make זהה לכל העסקים: business, crm, lead, tracking ו-submitted_at. זה מה שמאפשר נתב אחד עם מסנן על שדה אחד.</aside>
</section>'''

S["hook"] = pair("hook", "d", "Make · webhook", "ה-webhook לומד את המבנה מהבקשה הראשונה",
    ("10", "webhook שמחכה לנתונים", "«Listening for data»: שולחים ליד בדיקה אחד"),
    ("11", "חמישה שדות זוהו", "«5 values detected»: עכשיו אפשר למפות"),
    "סדר הפעולות: יוצרים webhook, לוחצים עליו כדי שיאזין, ושולחים ליד אחד מהאתר או ב-curl. רק אחרי שהמבנה זוהה מופיעים השדות לבחירה במודולים הבאים.")

S["t410"] = f'''<section id="t410" class="dark">
<p class="eyebrow">מלכודת 1</p>
<h2 class="t">410: «There is no scenario listening for this webhook»</h2>
<p class="lead">יצרנו webhook דרך ה-API ושלחנו אליו ליד. Make החזיר 410 <span class="strong">ולא שמר כלום</span>. כתובת בלי תרחיש מאזין דוחה את הבקשה.</p>
<p class="verdict">‫הכלל: קודם תרחיש שהמודול הראשון שלו הוא ה-webhook, ורק אחר כך שולחים.‬</p>
<aside>זה גם מסביר למה ליד שנשלח כשהתרחיש כבוי כן נשמר בתור: יש תרחיש, הוא רק לא פעיל. ליד ל-webhook בלי תרחיש בכלל — אבד.</aside>
</section>'''

S["router-s"] = shot("router-s", "d", "Make · נתב", "מסלול לכל עסק, ומסנן על business",
    ["ארבעה מסלולים יוצאים מהנתב.", "במסנן: ‎{{1.business}}‎ שווה ל-maslul.", "שם המסנן מופיע על הקו, וכך רואים מה הולך לאן."],
    "25", "מסנן המסלול של מסלול ← HubSpot", "בלי מסנן, כל ליד היה עובר בכל ארבעת המסלולים. ליד של עורכי דין היה נוצר גם ב-HubSpot וגם ב-Asana.")

S["scenario"] = shot("scenario", "d", "Make · התרחיש המלא", "מודול 1 עד מודול 11",
    ["webhook ← נתב ← ארבעה מסלולים.", "ב-HubSpot שני מודולים בשרשרת: איש קשר ואז עסקה.", "התרחיש פועל «Immediately as data arrives»."],
    "20", "התרחיש המלא ב-Make", "המספרים על המודולים הם המזהים שמופיעים במיפוי: ‎{{1.lead.name}}‎ הוא שדה מהמודול הראשון, ‎{{6.body…}}‎ הוא פלט מודול 6.")

# ===================== חלק ב׳ — monday =====================
S["part-monday"] = part("part-monday", "חלק ב׳", "monday: פריט בלוח", "קורת גג ב-analiza, וסלע ואורן ב-TMX. אותו מודול, «Create an Item», עם חיבור אחר.", "שני חשבונות monday, שני חיבורים, תרחיש אחד.", "a")

S["m-map"] = shot("m-map", "a", "monday · מיפוי", "עמודה בלוח ← שדה מהליד",
    ["Make טוען את עמודות הלוח ומציג שדה לכל אחת.", "גוררים מהחלון הסגול, או מקלידים ‎{{1.lead.email}}‎.", "בעמודת סטטוס בוחרים תווית קבועה: «ליד חדש»."],
    "13", "מיפוי עמודות במודול monday", "עמודת אימייל ב-monday היא שני שדות: הכתובת והטקסט שמוצג. ממלאים את שניהם באותו ערך.")

S["m-phone"] = f'''<section id="m-phone" class="shot oa">
<div class="side">
<p class="eyebrow">מלכודת 2</p>
<h2 class="ts">monday דחה את הטלפון</h2>
<p class="body">«050-5550192» קיבל <span class="strong">invalid value</span>, והליד לא נוצר.</p>
<p class="body">עמודת טלפון דורשת פורמט בינלאומי, E.164.</p>
{code(['050-5550192', '→ +972505550192'])}
<p class="body">התיקון בשרת, פעם אחת, לכל המערכות.</p>
</div>
<img class="shotimg" src="{img("14")}" alt="שגיאת ColumnValueException על עמודת טלפון">
<aside>הפונקציה: מורידים כל מה שאינו ספרה; אם מתחיל ב-0, מחליפים אותו ב-+972. אותו שדה, phone_e164, משמש גם את HubSpot וגם את Asana.</aside>
</section>'''

S["m-done"] = pair("m-done", "a", "monday · התוצאה", "ליד מהאתר ← פריט בלוח",
    ("15", "הרצה מוצלחת עד monday", "קורת גג: הסימן הירוק על כל מודול"),
    ("43", "לוח פניות ולידים של TMX", "סלע ואורן: «בדיקה - שירה אלון» בפניות הפתוחות"),
    "בסלע ואורן «תחום» הוא עמודת סטטוס ו«שירות מבוקש» הוא dropdown. בשניהם הדלקנו Map ומיפינו את התווית מהטופס. אם התווית לא קיימת בלוח, monday ידחה אותה, כי «Create Labels if Missing» כבוי.")

# ===================== חלק ג׳ — HubSpot =====================
S["part-hubspot"] = part("part-hubspot", "חלק ג׳", "HubSpot: איש קשר ואז עסקה", "שתי קריאות API בשרשרת. השנייה משתמשת במזהה שהראשונה החזירה.", "כאן הייתה רוב העבודה, ורוב הלקחים.", "b")

S["h-why-api"] = f'''<section id="h-why-api">
{head("HubSpot · איזה מודול", "Make an API Call, ולא המודול המובנה")}
{cards([
 {"o": "b", "tag": "נכשל", "tagcls": "bad", "t": "Create a Contact / Deal", "b": "המאפיינים הם רשימת מפתח-ערך שממלאים בתפריטים. בהקלדה השדות התבלבלו, ו-Escape סגר את המודול בלי לשמור."},
 {"o": "b", "tag": "עבד", "tagcls": "ok", "t": "Make an API Call", "b": "כתובת, שיטה וגוף JSON. כל הגוף בשדה אחד שאפשר לקרוא, להעתיק ולבדוק."},
])}
<p class="lead"><span class="strong">היתרון הנוסף:</span> גוף ה-JSON זהה למה שכתוב בתיעוד של HubSpot. מה שעובד ב-curl עובד ב-Make.</p>
<aside>מודול מובנה עדיין עדיף כשיש לו את השדות שצריך ומעט מהם. כאן היו עשרה מאפיינים מותאמים, ושם הוא נשבר.</aside>
</section>'''

S["h-contact"] = shot("h-contact", "b", "HubSpot · מודול 6", "איש קשר: upsert לפי אימייל",
    ["POST /crm/v3/objects/contacts/batch/upsert", "idProperty: email. אותו אימייל פעמיים מעדכן ולא משכפל.", "ערכי הטרייד-אין מגיעים מ-lead.hs."],
    "21", "גוף הבקשה של מודול 6", "upsert הוא הבחירה הנכונה לטופס: אדם שממלא פעמיים לא נהיה שני אנשי קשר.")

S["h-values"] = f'''<section id="h-values">
{head("מלכודת 3", "ברשימת בחירה, HubSpot מקבל רק את הערך הפנימי")}
{table(["בטופס", "התווית ב-HubSpot", "הערך הפנימי שנשלח"], [
 ["BMW X7", "BMW X7", "taiga_x7"],
 ["יד 2", "2", "hand_2"],
 ["מצב: טוב", "טוב", "good"],
 ["טרייד-אין: כן", "כן", "true"],
 ["קילומטראז׳: 64,000", "64,000", "64000"],
], [32, 30, 38], hl=(0,))}
<p class="body">התרגום נעשה ב-<span class="strong">api/lead.js</span>, ולא ב-Make: פונקציות switch שהוקלדו בתוך Make לא פוענחו, והגוף נשאר מיפוי פשוט של שדות.</p>
<aside>הערך הפנימי taiga_x7 נשאר מהשם הקודם של הדגם. שינינו את התווית ל-BMW X7, אבל ערך פנימי לא משנים אחרי שיש בו נתונים. זו הסיבה שהמיפוי חי בקוד.</aside>
</section>'''

S["h-deal"] = shot("h-deal", "b", "HubSpot · מודול 10", "עסקה, מקושרת לאיש הקשר",
    ["POST /crm/v3/objects/deals", "pipeline ו-dealstage: מזהים, לא שמות.", "associations: המזהה ממודול 6, ‎{{6.body.results[].id}}‎, וסוג קישור 3."],
    "22", "גוף הבקשה של מודול 10", "סוג קישור 3 הוא deal ← contact. ‎results[]‎ בלי מספר פירושו הפריט הראשון במערך. השלב 6562316488 הוא «ליד חדש» בצינור «מכירת רכב».")

S["h-perm"] = pair("h-perm", "b", "מלכודת 4", "שגיאת 403, ואז OAuth שנכשל",
    ("30", "שגיאת OAuth של HubSpot", "«this app hasn’t been approved to access the required scopes»"),
    ("32", "הרשאות הנתונים של Make", "הסיבה: הרשאות העסקאות כבויות אצל HubSpot"),
    "הוספנו ב-Make הרשאה מותאמת לעסקאות ואישרנו מחדש. השגיאה חזרה, כי החסימה לא הייתה ב-Make. מנהל-העל של HubSpot מחליט אילו הרשאות אפליקציה מקבלת, וזה גובר על כל מה שמבקשים מצד Make.")

S["h-perm-fix"] = f'''<section id="h-perm-fix">
{head("הפתרון", "שני מקומות, ושניהם חייבים להסכים")}
{cards([
 {"o": "b", "num": "1", "t": "ב-HubSpot: מנהל-העל", "b": "בהגדרות האפליקציה מדליקים את הרשאות העסקאות: קריאה וכתיבה."},
 {"o": "d", "num": "2", "t": "ב-Make: החיבור", "b": "מאשרים מחדש את החיבור, ומאשרים את החלון של HubSpot. מופיע ✓."},
])}
<p class="path ltr">1 · Settings → Integrations → Connected Apps → Approved apps → Make → Manage access → Data Permissions</p>
<p class="path ltr">2 · Make → Credentials → HubSpot CRM connection → Reauthorize</p>
<p class="verdict">‫לא ללחוץ «Enable All»: זה נותן ל-Make את כל 92 ההרשאות. מדליקים רק מה שהתרחיש צריך.‬</p>
<aside>אצלנו נלחץ Enable All, ולכן ל-Make יש עכשיו הרשאות לחשבוניות, לעגלות ולתהליכים אוטומטיים. משימה פתוחה: לסגור אותן. הדרך הנכונה היא להדליק מתג לכל הרשאה, לפי מה שהשגיאה מציינת.</aside>
</section>'''

S["h-done"] = pair("h-done", "b", "HubSpot · התוצאה", "איש קשר, ועסקה בצינור",
    ("41", "איש הקשר דנה לוי", "הטלפון ב-E.164, ושלב החיים עבר לבד ל-Opportunity"),
    ("40", "העסקה של דנה לוי", "«מכירת רכב» · «ליד חדש» · מקושרת לאיש הקשר"),
    "שימו לב לשלב החיים: שלחנו lead, ו-HubSpot העביר ל-Opportunity, כי לאיש הקשר יש עכשיו עסקה פתוחה. זו התנהגות של HubSpot, לא של התרחיש.")

# ===================== חלק ד׳ — Asana =====================
S["part-asana"] = part("part-asana", "חלק ד׳", "Asana: משימה במקטע", "ליד הוא עבודה שצריך לעשות: משימה בפרויקט «לידים», במקטע «ליד חדש».", "Asana היא לא CRM. היא מתאימה לעסק שבו ליד הוא תחילת פרויקט, כמו שיפוץ.", "c")

S["a-mod"] = pair("a-mod", "c", "Asana · מודול 5", "יעד, שם ותיאור",
    ("23", "יעד המשימה במודול Asana", "Projects And Sections: מזהה פרויקט ומזהה מקטע"),
    ("24", "שם ותיאור המשימה", "שם: סוג עבודה — שם, עיר. בתיאור: כל השאר"),
    "המזהים נלקחו מה-API של Asana. מקטע הוא עמודה בתצוגת Board, ולכן המשימה נוחתת ישר בעמודה «ליד חדש».")

S["a-done"] = shot("a-done", "c", "Asana · התוצאה", "המשימה בעמודה «ליד חדש»",
    ["«ממ״ד יביל — אבי כהן (בדיקה), מודיעין».", "בתיאור: טלפון, אימייל, מועד, תיאור ומקור.", "אין לה עדיין אחראי ותאריך: את זה עושה מנהלת הפרויקטים."],
    "42", "המשימה החדשה ב-Asana", "אפשר למפות גם אחראי ותאריך יעד, אבל לליד חדש עדיף שאדם יחליט. התרחיש רק מוודא שהליד לא נשכח.")

# ===================== חלק ה׳ — הפעלה ולקחים =====================
S["run"] = shot("run", "d", "Make · היסטוריה", "כל הרצה נרשמת",
    ["Success: כמה פעולות, וכמה קרדיטים.", "Error: לחיצה פותחת את הקלט והפלט של כל מודול.", "אחרי שגיאה בהרצה אוטומטית, Make <span class='strong'>כיבה את התרחיש</span>."],
    "44", "היסטוריית ההרצות של התרחיש", "בשורה התחתונה: «Scenario was deactivated by Make because of reason… [403]». אחרי תיקון מפעילים שוב, ומחליטים מה לעשות עם הלידים שהצטברו בתור: לעבד או למחוק.")

S["lessons"] = f'''<section id="lessons">
{head("לקחים", "שמונה דברים שנשברו, ומה עשינו")}
{table(["מה קרה", "מה עושים"], [
 ["410 על webhook בלי תרחיש", "קודם תרחיש שמאזין, אחר כך שולחים"],
 ["monday דחה טלפון", "E.164 בשרת, פעם אחת לכל המערכות"],
 ["HubSpot דחה ערך ברשימה", "שולחים ערך פנימי; התרגום בקוד"],
 ["מודול מובנה נשבר במיפוי", "Make an API Call עם גוף JSON"],
 ["403 ואז OAuth שנכשל", "Data Permissions ב-HubSpot, ואז Reauthorize ב-Make"],
 ["Make כיבה את התרחיש", "מתקנים, מפעילים, ומחליטים על התור"],
 ["שני תרחישים פעילים בחינמי", "תרחיש אחד עם נתב"],
 ["עסקה שינתה את שלב החיים", "לדעת שזה קורה; לא לתקן בכוח"],
], [48, 52])}
<aside>שלושה מהלקחים קשורים לפורמט: טלפון, ערכים ברשימות, ותוויות ב-monday. הכלל הכללי: המערכת ביעד מחליטה על הפורמט, והטופס מתאים את עצמו אליה.</aside>
</section>'''

S["add-one"] = f'''<section id="add-one">
{head("איך מוסיפים עסק חמישי", "שישה צעדים, בסדר הזה")}
{flow([("יעד", ""), ("טופס", ""), ("api/lead.js", ""), ("Vercel", ""), ("מסלול בנתב", "win"), ("ליד בדיקה", "")])}
{table(["צעד", "מה עושים"], [
 ["1. יעד", "פותחים את הלוח, האובייקט או הפרויקט, ורושמים שדות, תוויות ומזהים"],
 ["2. טופס", "דף חדש עם data-business חדש, ושדות שמתאימים ליעד"],
 ["3. שרת", "כניסה חדשה ב-BUSINESSES: משתנה סביבה ושדות חובה"],
 ["4. Vercel", "משתנה סביבה חדש, ופריסה"],
 ["5. Make", "Add route בנתב, מסנן על business, ומודול היעד"],
 ["6. בדיקה", "ליד ב-curl, היסטוריה ב-Make, והרשומה במערכת היעד"],
], [20, 80])}
<aside>כך בדיוק נוסף סלע ואורן: לוח קיים ב-monday של TMX, דף חדש, שורה אחת בשרת, משתנה סביבה, ומסלול רביעי בנתב. ליד הבדיקה הגיע בניסיון הראשון.</aside>
</section>'''

S["exercise"] = f'''<section id="exercise">
{head("תרגיל", "חברו דף נחיתה ל-CRM שלכם")}
{cards([
 {"o": "d", "num": "1", "t": "דף ושרת", "b": "העתיקו את landing_pages, שנו עסק אחד לעסק שלכם, ופרסו ל-Vercel."},
 {"o": "d", "num": "2", "t": "תרחיש", "b": "webhook, נתב ומסלול אחד ליעד שבחרתם: monday, HubSpot או Asana."},
 {"o": "d", "num": "3", "t": "שני לידים", "b": "אחד תקין, ואחד עם טלפון בלי קידומת. הראו ששניהם נוחתים נכון."},
], "cards")}
<p class="body"><span class="strong">תוצר:</span> קישור לדף, צילום של ההיסטוריה ב-Make, וצילום של הרשומה ביעד.</p>
<aside>הליד השני הוא העיקר. הוא בודק שהנרמול בשרת עובד, ולא רק שהצנרת מחוברת.</aside>
</section>'''

S["interview"] = f'''<section id="interview">
{head("שאלות ראיון", "ארבע שאלות, ארבע תשובות קצרות", "ts")}
{table(["שאלה", "תשובה"], [
 ["למה לא לשלוח מהדפדפן ישר ל-webhook?", "הכתובת נחשפת בקוד הדף, וכל אחד יכול להציף אותה. פונקציית שרת מחזיקה אותה במשתנה סביבה ובודקת את הקלט."],
 ["מה זה upsert, ולמה הוא מתאים לטופס?", "יצירה או עדכון לפי מפתח, כאן אימייל. אדם שממלא פעמיים נשאר איש קשר אחד."],
 ["אפליקציה מקבלת 403 למרות שאישרת אותה. איפה מחפשים?", "בהרשאות שמנהל החשבון נתן לאפליקציה, למשל Data Permissions ב-HubSpot. ההרשאות שהאפליקציה מבקשת לא גוברות עליהן."],
 ["למה תרחיש אחד עם נתב ולא תרחיש לכל עסק?", "מגבלת תרחישים פעילים, מקום אחד לתחזק, ומבנה JSON אחיד שמאפשר מסנן על שדה אחד."],
], [40, 60])}
<aside>התשובות כאן קצרות בכוונה. בראיון, אחרי כל אחת כדאי להוסיף דוגמה אחת מהבנייה.</aside>
</section>'''

S["summary"] = f'''<section id="summary" class="dark">
<p class="eyebrow">סיכום</p>
<h2 class="t">הטופס שלכם, הגשר ב-Make, והפורמט של היעד</h2>
{cards([
 {"t": "דף + שרת", "b": "Vercel מחזיק את הדף ואת הכתובת הסודית, ומנרמל לפני שליחה."},
 {"t": "תרחיש אחד", "b": "webhook ונתב. מסלול ומסנן לכל עסק."},
 {"t": "היעד מחליט", "b": "פורמט טלפון, ערכים פנימיים, תוויות והרשאות. מתאימים את עצמנו אליו."},
])}
<p class="lead"><span class="strong">משפט לזכור:</span> קודם פותחים את היעד, אחר כך בונים את הטופס.</p>
<aside>המצגת הבאה בסדרה יכולה להמשיך מכאן: מה קורה לליד אחרי שהוא נוחת, ואיך עסקה שנסגרת ב-HubSpot פותחת פרויקט ב-Asana.</aside>
</section>'''

S["sources"] = f'''<section id="sources">
{head("מקורות", "מאיפה כל מה שבמצגת", "ts")}
{table(["מקור", "מה נלקח ממנו"], [
 ["החשבונות שבנינו, 3 בדצמבר 2026", "כל הצילומים, ארבעת לידי הבדיקה, וכל המלכודות"],
 ["הודעות השגיאה עצמן", "monday ColumnValueException (עם קישור לתיעוד change-column-values) · HubSpot OAuth scopes · Make 410"],
 ["תיעוד monday API", "developer.monday.com/api-reference/docs/change-column-values, מתוך השגיאה, 3 בדצמבר 2026"],
 ["לא אומת מול מקור רשמי", "מגבלת שני תרחישים פעילים (ממסך התוכנית ב-Make), סוג קישור 3 (נבדק בפועל בלבד)"],
], [30, 70])}
<p class="cap">הקוד המלא, ה-README והצילומים: התיקייה landing_pages בריפו של הקורס.</p>
<aside>לפי כללי הקורס: כל טענה מסומנת — נבדקה בעצמנו, אומתה מול מקור, או לא אומתה.</aside>
</section>'''

ORDER = ["cover", "why", "arch", "four", "pages1", "pages2",
         "part-pipe", "server", "hook", "t410", "router-s", "scenario",
         "part-monday", "m-map", "m-phone", "m-done",
         "part-hubspot", "h-why-api", "h-contact", "h-values", "h-deal", "h-perm", "h-perm-fix", "h-done",
         "part-asana", "a-mod", "a-done",
         "run", "lessons", "add-one", "exercise", "interview", "summary", "sources"]
SECTIONS = {
    "s1": {"description": "הבעיה, המבנה וארבעת העסקים", "start": "cover"},
    "s2": {"description": "הצנרת: פונקציית שרת, webhook ונתב", "start": "part-pipe"},
    "s3": {"description": "monday: מיפוי עמודות ופורמט טלפון", "start": "part-monday"},
    "s4": {"description": "HubSpot: איש קשר, עסקה והרשאות", "start": "part-hubspot"},
    "s5": {"description": "Asana: משימה במקטע", "start": "part-asana"},
    "s6": {"description": "הפעלה, לקחים, הרחבה, תרגיל וסיכום", "start": "run"},
}

# ---------- תיקון RTL ----------
RLE, PDF = "‫", "‬"
TAG = re.compile(r'(<(p|h1|h2|h3|td|th)\b([^>]*)>)(.*?)(</\2>)', re.S)


def rtl(html):
    body, sep, aside = html.partition("<aside>")

    def wrap(m):
        if "ltr" in m.group(3) or not m.group(4).strip():
            return m.group(0)
        return f"{m.group(1)}{RLE}{m.group(4)}{PDF}{m.group(5)}"
    body = re.sub(r'(\d+)–(\d+)(?= ?[֐-׿])', r'\1 עד \2', body)  # טווח מספרים מתהפך ב-RTL
    body = body.replace('\\"', '"')
    return TAG.sub(wrap, body) + sep + aside


assert set(ORDER) == set(S), (set(ORDER) ^ set(S))
for f in os.listdir(os.path.join(P, "slides")):
    os.remove(os.path.join(P, "slides", f))
for k, v in S.items():
    open(os.path.join(P, "slides", f"{k}.html"), "w", encoding="utf-8").write(rtl(v) + "\n")

deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-03T13:00:00Z"}, "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]}, "title": "638 לידים מדפי נחיתה ל-CRM דרך Make", "cover": "cover",
        "order": ORDER, "sections": SECTIONS,
        "faces": {"heebo": {"family": "Heebo", "href": "https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700;800&display=swap"},
                  "jetbrains-mono": {"family": "JetBrains Mono", "href": "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&display=swap"}},
        "designSystems": [{"title": "מצפן — השוואה והחלטה", "namespace": "matzpen",
                           "artifact": "https://claude.ai/artifact/5dNB6kLCCRc6tRSipXUEZM", "version": None,
                           "copiedAt": "2026-12-03T13:00:00Z"}]}
json.dump(deck, open(os.path.join(P, "deck.json"), "w", encoding="utf-8"), ensure_ascii=False)
print(len(ORDER), "שקופיות")
