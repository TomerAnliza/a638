# מפת הצילומים — «638 monday com»

> צולם ב-1 בדצמבר 2026, בחשבון `analiza-college-inc.monday.com` (Pro בתקופת ניסיון, monday CRM).
> העסק «קורת גג — תיווך נדל״ן» בדיוני. כל השמות, הטלפונים והאימיילים (`@example.com`) בדויים.
> הפס הכחול בראש רוב המסכים («Please confirm your email address») מופיע כי טרם אושרה כתובת האימייל של החשבון.

## חלק ג׳ 1 — כניסה למערכת

| קובץ | מה רואים | שקופית |
|---|---|---|
| 01-crm-landing.jpg | דף הבית של monday CRM, כפתור Get Started | הרשמה |
| 02-signup.jpg | טופס הרשמה: Google או אימייל עבודה (לא נשלח) | הרשמה |
| 03-login.jpg | מסך התחברות: אימייל / Google / Microsoft | התחברות |
| 04-login-google.jpg | בחירת חשבון Google (SSO) | התחברות |
| 05-invite-team.jpg | הזמנת צוות: קישור דומיין והזמנה במייל | התחברות |

## חלק ג׳ 2 — אשף הלוח הראשון (מלמד את אבני היסוד)

| קובץ | מה רואים | אבן יסוד |
|---|---|---|
| 06-wizard-board-name.jpg | «boards are the place where all your content lives» | לוח |
| 07-wizard-columns.jpg | בחירת סוגי עמודות: Owner, Status, Due date, Priority… | עמודה = שדה עם טיפוס |
| 08-wizard-dashboard.jpg | ווידג׳טים לדשבורד | דשבורד |
| 09-wizard-views.jpg | תצוגות: Table, Kanban, Calendar, Gantt… | תצוגה |
| 10-wizard-items.jpg | הזנת פריטים ראשונים | פריט |
| 11-first-board.jpg | הלוח הראשון עם סיור היכרות | לוח |
| 12-board-anatomy.jpg | לוח נקי — לסימון אנטומיה: קבוצה, פריט, עמודה, תצוגה | אנטומיה |

## חלק ג׳ 3 — הוספת monday CRM

| קובץ | מה רואים |
|---|---|
| 13-products-menu.jpg | מחליף המוצרים (Work OS products) |
| 14-product-store.jpg | חנות המוצרים: CRM, dev, Service, campaigns |
| 15-crm-product-page.jpg | עמוד monday CRM — Try for free |
| 16-crm-installing.jpg | התקנה: «Creating template views» |
| 17-crm-welcome.jpg | ברוכים הבאים ל-monday CRM |
| 18–22 | אשף ההתאמה: שימוש, עדיפות, כלי נוכחי, סנכרון אנשי קשר (דולג), אינטגרציות |
| 23-crm-setup-page.jpg | דף ההקמה ולוחות ה-CRM בסרגל: Leads, Contacts, Accounts, Deals… |
| 24-leads-template.jpg | לוח הלידים כפי שמגיע מהתבנית (באנגלית) |
| 25-deals-template.jpg | לוח העסקאות מהתבנית |

## חלק ג׳ 4 — ה-CRM של «קורת גג»

| קובץ | מה רואים |
|---|---|
| 44-workspace-home.jpg | סביבת העבודה «קורת גג נדל״ן — CRM» |
| 26-leads-board.jpg | לוח לידים: סטטוס, אזור, מה מחפש, אימייל — שתי קבוצות |
| 40-leads-broker-and-convert.jpg | עמודת «מתווך» וכפתור «Move to Contacts» |
| 27-contacts-board.jpg | אנשי קשר עם קישור לעסקאות ו-Mirror של שווי עסקאות |
| 28-deals-board.jpg | עסקאות: שלב, שווי (₪), איש קשר — פעילות / שנסגרו, סכום ₪200,200 |
| 29-properties-board.jpg | לוח «נכסים» שבנינו מאפס: סטטוס, עיר, כתובת, חדרים, מחיר |
| 30-deal-card-overview.jpg | כרטיס עסקה: Overview |
| 31-deal-card-updates.jpg | עדכון (Update) מסיור בנכס, בתוך הפריט |
| 32-deals-pipeline-kanban.jpg | Pipeline — Kanban לפי שלב, עם סכום לכל עמודה |
| 33-sales-dashboard.jpg | דשבורד מכירות: יעד שנתי, ממוצע עסקה |
| 34-sales-dashboard-charts.jpg | התפלגות שלבים והכנסה לפי חודש (₪111,200 בנובמבר) |

## חלק ג׳ 5 — זרימה חיה: מהאתר ועד איש קשר

| קובץ | מה רואים |
|---|---|
| 35-lead-form-public.jpg | הטופס הציבורי בעברית (RTL) |
| 36-lead-form-filled.jpg | הטופס ממולא בליד בדוי |
| 37-lead-form-thankyou.jpg | אישור שליחה |
| 38-new-lead-notification.jpg | האוטומציה שלנו: «ליד חדש נכנס: נועם ושירה לבנון» |
| 39-new-lead-in-board.jpg | הליד בלוח — סטטוס «ליד חדש» נקבע אוטומטית |
| 41-convert-lead-moved.jpg | Move to Contacts — «An automation moved an item to a board» |
| 43-automations-leads.jpg | אוטומציות הלידים: התראה, סטטוס ברירת מחדל, העברה לקבוצה |
| 42-automations-deals.jpg | אוטומציות העסקאות: «נסגרה» ← מעבר לקבוצה, התראה, Client Projects |

## לקח שעלה בבנייה (טוב לשקופית «מלכודות»)

תבנית ה-CRM מגיעה עם אוטומציות מובנות. כששינינו ליד לסטטוס «מתאים» דרך ה-API, האוטומציה
יצרה **מעצמה** איש קשר ועסקה בשם «כפר סבא Deal». וגם: ליד חדש מקבל אוטומטית «ליד חדש»
ודורס סטטוס שהוזן ביצירה. **לפני שמזינים נתונים — קוראים את רשימת האוטומציות של הלוח.**
