/* maki 1.1 website — newsletter form, language menu, scroll reveal, cycling FX screens, live Aura timer dial */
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
          headers: { 'apikey': cfg.supabaseKey, 'Content-Type': 'application/json', 'Prefer': 'return=minimal' },
          body: JSON.stringify({ email: email, lang: form.getAttribute('data-lang') || 'ko', consent: true, source: location.pathname.slice(0, 120) })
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

  // Language choice: remember it, close the menu on outside click or Escape.
  document.addEventListener('click', function (e) {
    var pick = e.target.closest && e.target.closest('a[data-set-lang]');
    if (pick) { try { localStorage.setItem('maki-lang', pick.getAttribute('data-set-lang')); } catch (err) {} }
    document.querySelectorAll('details.lang-menu[open]').forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute('open'); });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    document.querySelectorAll('details.lang-menu[open]').forEach(function (d) { d.removeAttribute('open'); d.querySelector('summary').focus(); });
  });

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('in'); });
  }

  // Screens that cycle (FX): one image every 2 s while the card is on screen. Still under reduced motion.
  document.querySelectorAll('[data-cycle]').forEach(function (box) {
    var imgs = box.querySelectorAll('img');
    if (reduce || imgs.length < 2) return;
    var i = 0, t = null, seen = !('IntersectionObserver' in window);
    function step() {
      var cur = imgs[i], nxt = imgs[(i + 1) % imgs.length];
      if (!nxt.complete || !nxt.naturalWidth) { nxt.loading = 'eager'; return; }  // wait for it, keep the current one
      imgs.forEach(function (im) { im.style.zIndex = 0; });
      cur.style.zIndex = 1; nxt.style.zIndex = 2;
      nxt.classList.add('on');
      setTimeout(function () { cur.classList.remove('on'); }, 500);
      i = (i + 1) % imgs.length;
    }
    function run() { if (!t) t = setInterval(step, 2000); }
    function stop() { clearInterval(t); t = null; }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) {
        seen = en[0].isIntersecting;
        if (seen) { imgs.forEach(function (im) { im.loading = 'eager'; }); run(); } else { stop(); }
      }, { rootMargin: '200px 0px' }).observe(box);
    } else { run(); }
    document.addEventListener('visibilitychange', function () { if (document.hidden) stop(); else if (seen) run(); });
  });

  // Hero dial: count down like the app (demo values, no data).
  var dial = document.querySelector('[data-dial]');
  if (!dial || reduce) return;
  var total = +dial.getAttribute('data-total'), elapsed = +dial.getAttribute('data-elapsed');
  var remainEl = dial.querySelector('[data-remain-text]'), elapsedEl = dial.querySelector('[data-elapsed-text]');
  var arcs = dial.querySelectorAll('.arc'), dots = dial.querySelectorAll('[data-dot] circle');
  var start = elapsed;
  function mmss(s) { var m = Math.floor(s / 60), r = s % 60; return (m < 10 ? '0' : '') + m + ':' + (r < 10 ? '0' : '') + r; }
  function draw() {
    var p = elapsed / total, a = p * 2 * Math.PI;
    var x = 200 + 184 * Math.sin(a), y = 200 - 184 * Math.cos(a);
    arcs.forEach(function (el) { el.setAttribute('stroke-dasharray', (p * 1000).toFixed(1) + ' 1000'); });
    dots.forEach(function (c) { c.setAttribute('cx', x.toFixed(1)); c.setAttribute('cy', y.toFixed(1)); });
    remainEl.textContent = mmss(total - elapsed);
    elapsedEl.textContent = mmss(elapsed);
  }
  // Aura: like a track change in the app, move to the next palette every 8 s (CSS blends it over 2.5 s).
  var PAL = [
    ['#ff6bd5', '#8b5cff', '#5fd4ff', '#ff9a3c', '#1f3bff', '#8fe6ff', '#b24bff', '#3f6bff', '#2ae0ff'],
    ['#2ae0ff', '#3f6bff', '#7a4dff', '#8fe6ff', '#1a2e8f', '#5fd4ff', '#2f8fff', '#5c7cff', '#9edcff'],
    ['#ff9a3c', '#ff6bd5', '#8b5cff', '#ffc24a', '#3a1f9f', '#ff7a59', '#b24bff', '#5c3cff', '#ff8fb8'],
    ['#b68cff', '#6e8dff', '#ff6bd5', '#8b5cff', '#241a7a', '#9edcff', '#5c7cff', '#c77dff', '#3f6bff'],
    ['#7fe3ff', '#ff8fb8', '#6e8dff', '#b24bff', '#1f2e9f', '#ff6bd5', '#2ae0ff', '#8b5cff', '#9edcff'],
    ['#ffc24a', '#3f6bff', '#ff6bd5', '#2ae0ff', '#16207a', '#ff9a3c', '#5c7cff', '#b68cff', '#8fe6ff']
  ];
  var pal = 0, tick = 0;
  function nextPalette() {
    pal = (pal + 1) % PAL.length;
    PAL[pal].forEach(function (c, i) { dial.style.setProperty('--a' + i, c); });
  }
  var timer = null;
  function run() { if (timer) return; timer = setInterval(function () {
    elapsed += 1; if (elapsed > start + 600) elapsed = start; draw();
    if (++tick % 8 === 0) nextPalette();
  }, 1000); }
  function stop() { clearInterval(timer); timer = null; }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (en) { en[0].isIntersecting ? run() : stop(); }).observe(dial);
  } else { run(); }
  document.addEventListener('visibilitychange', function () { document.hidden ? stop() : run(); });
})();
