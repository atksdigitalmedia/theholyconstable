{
  /* Set these when they're ready. */
  const BUY_BOOK_1 = '';  /* Amazon product link for Book One */
  const SIGNUP_URL = 'https://app.kit.com/forms/10411618/subscriptions';  /* Kit form: Holy Constable readers */

  if (BUY_BOOK_1) document.querySelectorAll('[data-buy="1"]').forEach(a => a.href = BUY_BOOK_1);
  document.querySelectorAll('a[href^="http"]').forEach(a => { a.target = '_blank'; a.rel = 'noopener'; });

  document.querySelectorAll('form.signup').forEach(f => {
    const em = f.querySelector('input[type=email]');
    const m = f.parentElement.querySelector('.msg');
    f.addEventListener('submit', async ev => {
      ev.preventDefault();
      const v = em.value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) { m.textContent = 'Enter a full email address, like name@example.com.'; em.focus(); return; }
      if (!SIGNUP_URL) { m.textContent = 'The readers’ list opens soon. Please check back.'; return; }
      try {
        const r = await fetch(SIGNUP_URL, {method: 'POST', body: new FormData(f), headers: {Accept: 'application/json'}});
        const d = await r.json().catch(() => ({}));
        if (r.ok && d.status === 'success') {
          m.textContent = 'Almost there. Check your inbox for an email from Guilherme Nunes and tap the link to confirm.';
          f.reset();
        } else {
          m.textContent = 'That didn’t go through. Check the address and try again.';
        }
      } catch (e) { m.textContent = 'That didn’t go through. Check your connection and try again.'; }
    });
  });
}
