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
        /* Kit's form endpoint may not share its reply with other sites, so the post is sent without reading it. */
        await fetch(SIGNUP_URL, {method: 'POST', mode: 'no-cors', body: new FormData(f)});
        m.textContent = 'Almost there. Check your inbox for an email from Guilherme Nunes and tap the link to confirm.';
        f.reset();
      } catch (e) { m.textContent = 'That didn’t go through. Check your connection and try again.'; }
    });
  });
}
