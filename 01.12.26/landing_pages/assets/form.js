// שליחת טופס הליד לפונקציה /api/lead. משותף לשלושת הדפים.
// הדף קובע את העסק ב-data-business על הטופס; הסקריפט מוסיף את פרמטרי ה-UTM מהכתובת.
(function () {
  const form = document.querySelector('form[data-business]');
  if (!form) return;
  const status = form.querySelector('.status');
  const button = form.querySelector('button[type="submit"]');

  // שדות שמופיעים רק אם יש רכב לטרייד-אין (מסלול)
  const toggle = form.querySelector('[data-toggle]');
  if (toggle) {
    const target = form.querySelector(toggle.dataset.toggle);
    const sync = () => { target.hidden = form.elements[toggle.name].value !== 'כן'; };
    form.querySelectorAll(`[name="${toggle.name}"]`).forEach((el) => el.addEventListener('change', sync));
    sync();
  }

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(form));
    data.business = form.dataset.business;
    const params = new URLSearchParams(location.search);
    for (const k of ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term']) {
      if (params.get(k)) data[k] = params.get(k);
    }
    data.page = location.pathname;

    button.disabled = true;
    status.textContent = 'שולחים…';
    status.className = 'status';
    try {
      const res = await fetch('/api/lead', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      });
      const out = await res.json().catch(() => ({}));
      if (res.ok && out.ok) {
        // בונים את הודעת התודה בלי innerHTML, כדי שטקסט שהגולש הקליד לא יפורש כ-HTML
        const box = document.createElement('div');
        box.className = 'thanks';
        const h = document.createElement('h2');
        h.textContent = `תודה, ${data.name || ''}!`;
        const p = document.createElement('p');
        p.textContent = form.dataset.thanks;
        box.append(h, p);
        form.replaceWith(box);
        return;
      }
      status.textContent = out.error === 'phone' ? 'מספר הטלפון לא נראה תקין.' : 'משהו השתבש. נסו שוב בעוד רגע.';
      status.className = 'status bad';
    } catch {
      status.textContent = 'אין חיבור. נסו שוב בעוד רגע.';
      status.className = 'status bad';
    }
    button.disabled = false;
  });
})();
