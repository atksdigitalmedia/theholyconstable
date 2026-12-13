{
  /* Set these when they're ready. */
  const BUY_BOOK_1 = '';  /* Amazon product link for Book One */
  const SIGNUP_URL = '';  /* form endpoint from the email service */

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
        const r = await fetch(SIGNUP_URL, {method: 'POST', body: new FormData(f)});
        m.textContent = r.ok ? 'You’re on the list. Watch for a confirmation email.' : 'That didn’t go through. Try again in a moment.';
        if (r.ok) f.reset();
      } catch (e) { m.textContent = 'That didn’t go through. Check your connection and try again.'; }
    });
  });
}
