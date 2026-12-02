/* maki website — newsletter form + small reveal effect */
(function () {
  var cfg = window.MAKI_CONFIG || {};
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  document.querySelectorAll('form[data-subscribe]').forEach(function (form) {
    var msgs = JSON.parse(form.getAttribute('data-messages') || '{}');
    var out = form.querySelector('[data-msg]');
    var btn = form.querySelector('button[type="submit"]');

    function show(kind, text) {
      out.textContent = text;
      out.className = 'form-msg ' + (kind === 'ok' ? 'ok' : 'err');
    }

    form.addEventListener('submit', async function (e) {
      e.preventDefault();
      if (form.website && form.website.value) { show('ok', msgs.ok); form.reset(); return; }

      var email = (form.email.value || '').trim().toLowerCase();
      if (!EMAIL_RE.test(email) || email.length > 254) { show('err', msgs.invalid); form.email.focus(); return; }
      if (!form.consent.checked) { show('err', msgs.consent); form.consent.focus(); return; }
      if (!cfg.supabaseUrl || !cfg.supabaseKey) { show('err', msgs.error); return; }

      btn.disabled = true;
      out.textContent = '';
      try {
        var res = await fetch(cfg.supabaseUrl + '/rest/v1/' + cfg.table, {
          method: 'POST',
          headers: {
            'apikey': cfg.supabaseKey,
            'Content-Type': 'application/json',
            'Prefer': 'return=minimal'
          },
          body: JSON.stringify({
            email: email,
            lang: form.getAttribute('data-lang') || 'ko',
            consent: true,
            source: location.pathname.slice(0, 120)
          })
        });
        if (res.status === 201 || res.status === 204) { show('ok', msgs.ok); form.reset(); }
        else if (res.status === 409) { show('ok', msgs.exists); form.reset(); }
        else { show('err', msgs.error); }
      } catch (err) {
        show('err', msgs.error);
      } finally {
        btn.disabled = false;
      }
    });
  });

  // Language choice: remember it (the root page uses it instead of the browser language)
  // and close the language menu on outside click or Escape.
  document.addEventListener('click', function (e) {
    var pick = e.target.closest && e.target.closest('a[data-set-lang]');
    if (pick) { try { localStorage.setItem('maki-lang', pick.getAttribute('data-set-lang')); } catch (err) {} }
    document.querySelectorAll('details.lang-menu[open]').forEach(function (d) {
      if (!d.contains(e.target)) d.removeAttribute('open');
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    document.querySelectorAll('details.lang-menu[open]').forEach(function (d) {
      d.removeAttribute('open');
      d.querySelector('summary').focus();
    });
  });

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -10% 0px' });
    document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('in'); });
  }
})();
