import { getCustomerIdentity } from './customer-id.js';
const API_BASE = 'https://shahar-api.31.97.32.188.sslip.io';
async function request(path        , data          ) {
  const response = await fetch(API_BASE + path, {
    method: data === undefined ? 'GET' : 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: data === undefined ? undefined : JSON.stringify(data),
    signal: AbortSignal.timeout(25000)
  });
  if (!response.ok) throw new Error('Request failed');
  return { data: await response.json() };
}
const api = { get: (path        ) => request(path), post: request };

                 
                        
                                                         
                
                                                                                                                                                   
 
const form = document.querySelector                 ('#chat-form') ;
const nameInput = document.querySelector                  ('#name') ;
const emailInput = document.querySelector                  ('#email') ;
const messageInput = document.querySelector                     ('#message') ;
const send = document.querySelector                   ('#send') ;
const errors = document.querySelector                      ('#error') ;
const conversation = document.querySelector                ('#conversation') ;
const result = document.querySelector                ('#result') ;
const modeLabel = document.querySelector                ('#mode-label') ;
const behind = document.querySelector                    ('.behind') ;
let busy = false;
let configured = true;
send.disabled = true;
let pendingId                = null;
let pendingPayload = '';
const identity = getCustomerIdentity();
const privacyNotice = identity.persistent
  ? 'מזהה לקוח נשמר בדפדפן ונשלח עם השם, הדוא״ל והפנייה ל־Make. רענון מנקה את תצוגת השיחה בלבד.'
  : 'שמירה בדפדפן חסומה: מזהה הלקוח זמני ללשונית זו. השם, הדוא״ל והפנייה נשלחים ל־Make.';
document.querySelector('.privacy') .textContent = privacyNotice;

function bubble(text        , kind                      ) {
  const node = document.createElement('div');
  node.className = 'bubble ' + kind;
  node.textContent = text;
  conversation.append(node);
  conversation.scrollTop = conversation.scrollHeight;
}

function showReceipt(response       ) {
  result.replaceChildren();
  const card = document.createElement('section');
  card.className = 'receipt';
  const heading = document.createElement('h3');
  heading.textContent = response.mode === 'live' ? 'תשובת התרחיש' :
    response.route === 'thanks' ? 'הדמיית מייל תודה' :
    response.route === 'complaint' ? 'הדמיית שורת תלונה' : 'נדרש בירור נוסף';
  card.append(heading);
  if (response.action) {
    const labels                         = {
      tool: 'הכלי', recipient: 'לכבוד', subject: 'נושא', body: 'תוכן המייל',
      name: 'שם הלקוח', email: 'דוא״ל', message: 'תוכן הפנייה', status: 'סטטוס'
    };
    const dl = document.createElement('dl');
    Object.entries(response.action).forEach(([key, value]) => {
      if (!labels[key] || typeof value !== 'string') return;
      const dt = document.createElement('dt');
      const dd = document.createElement('dd');
      dt.textContent = labels[key];
      dd.textContent = value;
      if (['recipient', 'email', 'tool'].includes(key)) dd.dir = 'auto';
      dl.append(dt, dd);
    });
    card.append(dl);
  } else {
    const text = document.createElement('p');
    text.textContent = response.reply;
    card.append(text);
  }
  const note = document.createElement('p');
  note.textContent = response.mode === 'demo' ? 'הדמיה בלבד — לא נשלח מייל ולא נכתבה שורה בטבלה.' : 'התרחיש אישר קבלת הפנייה. אישור קבלה אינו אישור שנשלח מייל או שנרשמה שורה.';
  card.append(note);
  result.append(card);
  behind.open = true;
}

document.querySelectorAll                   ('[data-example]').forEach(button => {
  button.addEventListener('click', () => {
    if (busy) return;
    if (!nameInput.value.trim()) nameInput.value = 'נועה';
    if (!emailInput.value.trim()) emailInput.value = 'noa@example.com';
    messageInput.value = button.dataset.example === 'thanks'
      ? 'תודה רבה על השירות המצוין! הקרואסונים היו נהדרים והצוות היה מקסים.'
      : 'קניתי הבוקר לחם מחמצת, ולצערי הוא היה יבש וקשה. התאכזבתי מאוד.';
    messageInput.dispatchEvent(new Event('input'));
    messageInput.focus();
  });
});
messageInput.addEventListener('input', () => {
  document.querySelector('#counter') .textContent = messageInput.value.length + ' / 2,000';
});

form.addEventListener('submit', async event => {
  event.preventDefault();
  if (busy) return;
  errors.hidden = true;
  if (!form.reportValidity()) return;
  const payload = {
    customerId: getCustomerIdentity().id,
    name: nameInput.value.trim(),
    email: emailInput.value.trim(),
    message: messageInput.value.trim()
  };
  if (!payload.name || !payload.message) {
    errors.textContent = 'נא למלא שם ופנייה שאינם ריקים.';
    errors.hidden = false;
    return;
  }
  const fingerprint = JSON.stringify(payload);
  if (pendingPayload !== fingerprint || !pendingId) {
    pendingPayload = fingerprint;
    pendingId = crypto.randomUUID();
  }
  busy = true;
  send.disabled = true;
  send.textContent = 'שולחים את הפנייה…';
  try {
    const { data } = await api.post('/api/chat', { ...payload, requestId: pendingId, source: 'shahar-bakery' });
    const response = data         ;
    if (!response || typeof response.reply !== 'string') throw new Error('invalid response');
    bubble(payload.message, 'user');
    bubble(response.reply, 'assistant');
    showReceipt(response);
    messageInput.value = '';
    messageInput.dispatchEvent(new Event('input'));
    pendingId = null;
    pendingPayload = '';
  } catch {
    errors.textContent = configured
      ? 'לא התקבל אישור מהתרחיש. ייתכן שהפנייה כבר התקבלה; לפני ניסיון נוסף כדאי לבדוק את היסטוריית הריצות ב־Make. ההודעה נשארה כאן.'
      : 'לא הצלחנו לעבד את הפנייה כרגע. ההודעה נשארה כאן — אפשר לנסות שוב.';
    errors.hidden = false;
  } finally {
    busy = false;
    send.disabled = false;
    send.innerHTML = 'שליחת פנייה <span aria-hidden="true">↖</span>';
  }
});

async function loadMode() {
  try {
    const { data } = await api.get('/api/config');
    configured = data.mode === 'live';
    send.disabled = !configured;
    if (configured) {
      modeLabel.textContent = 'מחובר לתרחיש ב־Make · הפניות נשלחות לטיפול';
      document.querySelector('.behind > p') .textContent = 'הפנייה נשלחת לתרחיש ב־Make, שבו הסוכן בוחר בין מייל תודה לבין רישום תלונה בטבלה.';
      document.querySelector('.privacy') .textContent = privacyNotice;
    }
  } catch {
    modeLabel.textContent = 'לא ניתן לבדוק את מצב החיבור. נסו לרענן את העמוד.';
    send.disabled = true;
  }
}
void loadMode();
