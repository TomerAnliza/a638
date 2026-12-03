# דפי נחיתה ← Make ← monday / HubSpot / Asana

ארבעה דפי נחיתה של עסקים בדיוניים. כל טופס שולח ליד לתרחיש אחד ב-Make,
ומשם הליד ממשיך למערכת של העסק. נבנה ונבדק ב-3 בדצמבר 2026.

| עסק | דף | יעד ב-Make | מה נוצר |
|---|---|---|---|
| קורת גג — תיווך | `/korat-gag/` | monday (analiza), לוח «לידים» | פריט בקבוצה «לידים חדשים» |
| מסלול — יבוא רכב | `/maslul/` | HubSpot, שתי קריאות API | איש קשר + עסקה מקושרת בצינור «מכירת רכב» |
| ממדי העתיד — שיפוצים | `/mimadey/` | Asana | משימה במקטע «ליד חדש» |
| סלע ואורן — עורכי דין | `/sela-oren/` | monday (TMX), לוח «פניות ולידים» | פריט בקבוצה «פניות פתוחות» |

כתובת הייצור: https://a638-landing-pages.vercel.app

## איך זה בנוי

```text
טופס (HTML)  ──POST JSON──►  api/lead.js (Vercel)  ──POST──►  webhook ב-Make
                                                                │
                                         נתב: מסנן לפי {{1.business}}
                           ┌──────────────┬───────────┴──┬─────────────────┐
                       korat-gag        mimadey         maslul          sela-oren
                        monday           Asana     HubSpot: contact     monday TMX
                                                    ← ואז deal
```

- **הדפים** לא מכירים את כתובת ה-webhook. היא שמורה במשתני סביבה ב-Vercel.
- **פונקציית השרת** `api/lead.js` עושה כמה דברים:
  - מסננת שדות לפי העסק ובודקת שדות חובה.
  - מפילה בוטים בעזרת שדה מלכודת מוסתר.
  - ממירה טלפון לפורמט E.164.
  - במסלול, מתרגמת את הערכים בטופס לערכים הפנימיים של HubSpot.
- **אין מסלול offline לחוד.** בלי משתנה סביבה הפונקציה רק מדפיסה את הליד ללוג.

## איך מריצים מקומית

```bash
npm i -g vercel
vercel dev
```

הדף נפתח בכתובת `http://localhost:3000`. אם הקובץ `.env.local` חסר, שליחת טופס מחזירה
`{"ok":true,"forwarded":false}`, והליד מודפס בטרמינל בשורה שמתחילה ב-`[lead:offline]`.

שליחת ליד בדיקה מהטרמינל:

```bash
curl -s -X POST https://a638-landing-pages.vercel.app/api/lead -H 'Content-Type: application/json' -d '{"business":"sela-oren","name":"בדיקה - שם","phone":"050-5550100","area":"דיני משפחה","service":"הסכם ממון"}'
```

תשובה תקינה: `{"ok":true,"forwarded":true}`.

## משתני סביבה

| משתנה | עסק |
|---|---|
| `MAKE_HOOK_KORAT` | קורת גג |
| `MAKE_HOOK_MASLUL` | מסלול |
| `MAKE_HOOK_MIMADEY` | ממדי העתיד |
| `MAKE_HOOK_SELA` | סלע ואורן |

כרגע ארבעתם מצביעים על אותו webhook. הנתב ב-Make מפצל לפי `business`.
המשתנים נשמרים ב-Vercel כ-sensitive. מקומית הם נמצאים ב-`.env.local`, שמוחרג מגיט.

## פריסה

```bash
vercel deploy --prod --yes --scope tmx-aa90
```

## לקחים מהבנייה

1. **ה-webhook דחה בקשה עם 410:** «There is no scenario listening for this webhook». כתובת webhook
   בלי תרחיש שמאזין לה לא שומרת את הבקשה. קודם בונים תרחיש, ורק אחר כך שולחים.
2. **monday דחה את הטלפון** «050-5550192» בשגיאה «invalid value». הפתרון: נרמול ל-E.164,
   ‎+972505550192, פעם אחת בשרת. צילום: `docs/shots/14-monday-phone-error.jpg`.
3. **ברשימות בחירה, HubSpot מקבל רק ערך פנימי** (`taiga_x7`, `hand_2`) ולא את התווית.
   התרגום נעשה בשרת, כדי שהגוף ב-Make יישאר מיפוי פשוט.
4. **מודול מובנה מול Make an API Call:** במודול «Create a Deal», שדות מפתח-ערך נשברו בהקלדה.
   גוף JSON בקריאת API עובד, ואפשר לקרוא אותו.
5. **הרשאות HubSpot מגיעות משני מקומות:**
   - **ב-Make:** ה-scopes של החיבור.
   - **ב-HubSpot:** ה-Data Permissions של האפליקציה.

   ההגדרה ב-HubSpot נמצאת ב-Connected Apps ← Approved apps ← Make ← Manage access ← Data Permissions.
   כל עוד היא כבויה, ה-OAuth נכשל, וגם «Reauthorize» לא עוזר. צילומים: `docs/shots/30-…` עד `34-…`.
6. **Make כיבה את התרחיש** אחרי שגיאה בהרצה אוטומטית. אחרי תיקון צריך להפעיל אותו מחדש,
   ולהחליט מה לעשות עם התור: לעבד או למחוק.
7. **בתוכנית החינמית של Make** מותרים שני תרחישים פעילים. לכן כל העסקים עוברים בתרחיש אחד עם נתב.
8. **עסקה שמקושרת לאיש קשר** מעבירה את שלב מחזור החיים שלו ב-HubSpot ל-Opportunity, אוטומטית.

## פתוח

- **הרשאות מיותרות:** ב-HubSpot הופעלו ל-Make כל ההרשאות («Enable All»), והתרחיש צריך רק אנשי קשר ועסקאות.
  כדאי לסגור את השאר.
- **חשבון Make הישן** (tomer.bu, eu2): נשארו בו שלושה webhooks שאינם בשימוש (4562237–4562239).
- **שמות ישנים ב-HubSpot:** שמות המוצרים עדיין «טאיגה», למרות שהתוויות של הדגמים כבר BMW / Mercedes-Benz.

## מקורות

- **monday:** שגיאת ColumnValueException בעמודת טלפון, מתוך פלט ההרצה ב-Make. הקישור לתיעוד מופיע בשגיאה עצמה:
  https://developer.monday.com/api-reference/docs/change-column-values. נבדק ב-3 בדצמבר 2026.
- **HubSpot:** שגיאת ה-OAuth על scopes שלא אושרו, ומסך Data Permissions. שניהם מתוך החשבון, 3 בדצמבר 2026.
- **ההתנהגויות ב-Make:** 410, כיבוי אחרי שגיאה, תור ה-webhook ומגבלת שני תרחישים פעילים. נצפו בחשבון TMX,
  3 בדצמבר 2026. מגבלת שני התרחישים נלקחה ממסך התוכנית, ולא נבדקה מול דף התמחור.
