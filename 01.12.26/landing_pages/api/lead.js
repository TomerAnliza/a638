// פונקציית שרת ב-Vercel: מקבלת ליד מאחד משלושת דפי הנחיתה ומעבירה אותו ל-webhook של העסק ב-Make.
// הכתובות של Make שמורות במשתני סביבה — הן לא מופיעות בקוד הדף, ולכן גולש לא יכול להציף אותן ישירות.

// לכל עסק: משתנה הסביבה עם כתובת ה-webhook, והשדות שמותר לקבל (שם ← חובה?)
const BUSINESSES = {
  'korat-gag': {
    env: 'MAKE_HOOK_KORAT',
    crm: 'monday',
    fields: { name: true, phone: true, email: false, intent: true, area: true, budget: false, notes: false },
  },
  maslul: {
    env: 'MAKE_HOOK_MASLUL',
    crm: 'hubspot',
    fields: {
      name: true, phone: true, email: true, model: true, has_tradein: true,
      tradein_make: false, tradein_model: false, tradein_year: false, tradein_km: false,
      tradein_hand: false, tradein_condition: false,
    },
  },
  mimadey: {
    env: 'MAKE_HOOK_MIMADEY',
    crm: 'asana',
    fields: { name: true, phone: true, email: false, city: true, job_type: true, timing: true, description: false },
  },
  // סלע ואורן — משרד עורכי דין. הערכים של area ו-service זהים לתוויות בלוח «פניות ולידים» ב-monday של TMX
  'sela-oren': {
    env: 'MAKE_HOOK_SELA',
    crm: 'monday',
    fields: { name: true, phone: true, email: false, area: true, service: true, details: false },
  },
};

// שדות מעקב שמגיעים מהכתובת (מאיזה קמפיין הגיע הגולש)
const TRACKING = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'page'];

// פרטי פנייה במשרד עורכי דין ארוכים יותר מהערות של שאר הטפסים, ולכן התקרה 2000 (כמו בטופס של monday)
const clean = (v, max = 2000) => (typeof v === 'string' ? v.trim().slice(0, max) : '');
const PHONE = /^[0-9+\-\s()]{9,20}$/; // טלפון ישראלי או בינלאומי, בלי לנסות להיות חכמים מדי

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'method' });

  const body = req.body || {};
  const biz = BUSINESSES[body.business];
  if (!biz) return res.status(400).json({ ok: false, error: 'business' });

  // מלכודת לבוטים: שדה מוסתר שאדם אמיתי לא רואה ולא ממלא. בוט שמילא — מקבל «הצלחה» ולא נשלח כלום.
  if (clean(body.website)) return res.status(200).json({ ok: true });

  // אוספים רק את השדות שמוגדרים לעסק, ובודקים חובה
  const lead = {};
  for (const [key, required] of Object.entries(biz.fields)) {
    const value = clean(body[key]);
    if (required && !value) return res.status(400).json({ ok: false, error: 'missing', field: key });
    if (value) lead[key] = value;
  }
  if (!PHONE.test(lead.phone)) return res.status(400).json({ ok: false, error: 'phone' });

  // מערכות CRM מצפות לטלפון בפורמט בינלאומי (E.164): 050-5550192 ← +972505550192.
  // monday דחה את הליד הראשון בגלל זה, ולכן מנרמלים כאן — פעם אחת, לכל המערכות.
  const digits = lead.phone.replace(/\D/g, '');
  lead.phone_e164 = lead.phone.trim().startsWith('+') ? `+${digits}`
    : digits.startsWith('972') ? `+${digits}`
    : digits.startsWith('0') ? `+972${digits.slice(1)}`
    : `+${digits}`;

  // HubSpot מקבל ברשימות בחירה רק ערכים פנימיים (taiga_x5, hand_1...), לא את הטקסט העברי שבטופס.
  // מתרגמים כאן, ולא ב-Make, כדי שהגוף ב-Make יישאר מיפוי פשוט של שדות.
  if (body.business === 'maslul') {
    // הערכים הפנימיים ב-HubSpot נשארו מהשמות הקודמים; התוויות שם כבר BMW / Mercedes-Benz
    const MODEL = { 'BMW X5': 'taiga_x5', 'BMW X7': 'taiga_x7', 'Mercedes-Benz eSprinter': 'volta_evan' };
    const HAND = { '1': 'hand_1', '2': 'hand_2', '3': 'hand_3', '4 ומעלה': 'hand_4_plus' };
    const CONDITION = { 'מצוין': 'excellent', 'טוב': 'good', 'סביר': 'fair', 'דורש תיקון': 'needs_repair' };
    lead.hs = {
      requested_model: MODEL[lead.model] || '',
      has_trade_in: lead.has_tradein === 'כן' ? 'true' : 'false',
      tradein_year: (lead.tradein_year || '').replace(/\D/g, ''),
      tradein_km: (lead.tradein_km || '').replace(/\D/g, ''),
      tradein_hand: HAND[lead.tradein_hand] || '',
      tradein_condition: CONDITION[lead.tradein_condition] || '',
    };
  }

  const tracking = {};
  for (const key of TRACKING) if (clean(body[key], 300)) tracking[key] = clean(body[key], 300);

  // המבנה שמגיע ל-Make: אותו מבנה לשלושת העסקים, כדי שהתרחישים ייראו דומים
  const payload = {
    business: body.business,
    crm: biz.crm,
    lead,
    tracking,
    submitted_at: new Date().toISOString(),
  };

  const url = process.env[biz.env];
  if (!url) {
    // מסלול offline: בלי משתנה סביבה לא שולחים לשום מקום, רק מדפיסים ללוג — טוב לבדיקה מקומית
    console.log('[lead:offline]', JSON.stringify(payload));
    return res.status(200).json({ ok: true, forwarded: false });
  }

  try {
    const r = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    if (!r.ok) {
      console.error('[lead:make-error]', r.status, await r.text());
      return res.status(502).json({ ok: false, error: 'make' });
    }
    return res.status(200).json({ ok: true, forwarded: true });
  } catch (err) {
    console.error('[lead:network-error]', err.message);
    return res.status(502).json({ ok: false, error: 'network' });
  }
}
