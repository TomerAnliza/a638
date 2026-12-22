import { getCustomerIdentity } from './customer-id.js';

const API_BASE = 'https://shahar-api.31.97.32.188.sslip.io';
const form = document.querySelector('#chat-form');
const nameInput = document.querySelector('#name');
const emailInput = document.querySelector('#email');
const messageInput = document.querySelector('#message');
const send = document.querySelector('#send');
const errors = document.querySelector('#error');
const conversation = document.querySelector('#conversation');
const contactDetails = document.querySelector('#customer-details');
const status = document.querySelector('#chat-status');
let busy = false;
let pending = null;

const identity = getCustomerIdentity();
document.querySelector('.privacy').textContent = identity.persistent
  ? 'מזהה לקוח נשמר בדפדפן כדי לזהות פניות חוזרות. פרטי הקשר וההודעות מועברים לשירות הלקוחות לצורך טיפול בפנייה. רענון העמוד מנקה את תצוגת השיחה בלבד.'
  : 'שמירת נתונים בדפדפן חסומה, ולכן המזהה זמני ללשונית זו. פרטי הקשר וההודעות מועברים לשירות הלקוחות לצורך טיפול בפנייה.';

function scrollToLatest() {
  conversation.scrollTop = conversation.scrollHeight;
}

function bubble(text, kind) {
  const node = document.createElement('div');
  node.className = 'bubble ' + kind;
  if (kind === 'assistant') {
    const author = document.createElement('span');
    author.className = 'bubble-author';
    author.textContent = 'שחר · עוזר השירות';
    node.append(author);
  }
  const content = document.createElement('p');
  content.className = 'bubble-text';
  content.dir = 'auto';
  content.textContent = text;
  node.append(content);
  const meta = document.createElement('div');
  meta.className = 'bubble-meta';
  const state = document.createElement('span');
  const time = document.createElement('time');
  time.dateTime = new Date().toISOString();
  time.textContent = new Intl.DateTimeFormat('he-IL', { hour: '2-digit', minute: '2-digit' }).format(new Date());
  meta.append(state, time);
  node.append(meta);
  conversation.append(node);
  scrollToLatest();
  return { node, state };
}

function typingIndicator() {
  const node = document.createElement('div');
  node.className = 'bubble assistant typing';
  const label = document.createElement('span');
  label.className = 'bubble-author';
  label.textContent = 'ממתינים לתשובה משחר…';
  const dots = document.createElement('span');
  dots.className = 'typing-dots';
  dots.setAttribute('aria-hidden', 'true');
  dots.append(...Array.from({ length: 3 }, () => document.createElement('i')));
  node.append(label, dots);
  conversation.append(node);
  scrollToLatest();
  return node;
}

function resizeComposer() {
  messageInput.style.height = 'auto';
  messageInput.style.height = Math.min(messageInput.scrollHeight, 130) + 'px';
  document.querySelector('#counter').textContent = messageInput.value.length.toLocaleString('en-US') + ' / 2,000';
}
messageInput.addEventListener('input', resizeComposer);
messageInput.addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) {
    event.preventDefault();
    if (!busy) form.requestSubmit();
  }
});
for (const field of [nameInput, emailInput]) {
  field.addEventListener('invalid', () => { contactDetails.open = true; });
}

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
    errors.textContent = 'נא למלא שם ולכתוב הודעה לפני השליחה.';
    errors.hidden = false;
    if (!payload.name) { contactDetails.open = true; nameInput.focus(); }
    else messageInput.focus();
    return;
  }
  const fingerprint = JSON.stringify(payload);
  if (!pending || pending.fingerprint !== fingerprint) {
    pending = { fingerprint, requestId: crypto.randomUUID(), bubble: bubble(payload.message, 'user') };
  }
  const outgoing = pending;
  outgoing.bubble.node.classList.remove('failed');
  outgoing.bubble.state.textContent = 'נשלחת…';
  busy = true;
  send.disabled = true;
  for (const field of [messageInput, nameInput, emailInput]) field.readOnly = true;
  contactDetails.open = false;
  document.querySelector('#identity-summary').textContent = payload.name + ' · פרטי הקשר שלכם';
  messageInput.value = '';
  resizeComposer();
  status.textContent = 'ההודעה בדרך, ממתינים לתשובה…';
  const typing = typingIndicator();
  try {
    const response = await fetch(API_BASE + '/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ...payload, requestId: outgoing.requestId, source: 'shahar-bakery' }),
      signal: AbortSignal.timeout(60000)
    });
    if (!response.ok) throw new Error('Request failed');
    const data = await response.json();
    if (!data || typeof data.reply !== 'string' || !data.reply.trim()) throw new Error('Invalid reply');
    typing.remove();
    outgoing.bubble.state.textContent = 'נשלחה ✓';
    bubble(data.reply, data.hasReply === false ? 'system' : 'assistant');
    pending = null;
    status.textContent = 'עוזר השירות של המאפייה';
  } catch {
    typing.remove();
    outgoing.bubble.node.classList.add('failed');
    outgoing.bubble.state.textContent = 'לא התקבל אישור';
    messageInput.value = payload.message;
    resizeComposer();
    errors.textContent = 'לא התקבלה תשובה כרגע. ייתכן שההודעה כבר הגיעה. הטקסט נשמר כאן; לחיצה נוספת על שליחה תנסה לקבל אישור לאותה הודעה.';
    errors.hidden = false;
    status.textContent = 'החיבור התעכב. אפשר לנסות שוב.';
    scrollToLatest();
  } finally {
    busy = false;
    send.disabled = false;
    for (const field of [messageInput, nameInput, emailInput]) field.readOnly = false;
    messageInput.focus({ preventScroll: true });
  }
});
