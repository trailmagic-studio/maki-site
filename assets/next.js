/* maki 1.1 website — newsletter form, language menu, scroll reveal, scroll story (live Aura timer, FX screens, rising phones) */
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

  // ── Scroll story. Each [data-story] section is tall with a sticky stage; progress p (0–1) = how far it has been scrolled.
  var stories = [].slice.call(document.querySelectorAll('[data-story]'));
  if (!stories.length) return;
  function clamp(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
  function ease(v) { return 1 - Math.pow(1 - v, 3); }
  function mmss(s) { s = Math.max(0, Math.round(s)); var m = Math.floor(s / 60), r = s % 60; return (m < 10 ? '0' : '') + m + ':' + (r < 10 ? '0' : '') + r; }

  // Aura palettes (Figma "Aura · 1.1 reference"): six for tracks, mint for the last track.
  var PAL = [
    ['#ff6bd5', '#8b5cff', '#5fd4ff', '#ff9a3c', '#1f3bff', '#8fe6ff', '#b24bff', '#3f6bff', '#2ae0ff'],
    ['#2ae0ff', '#3f6bff', '#7a4dff', '#8fe6ff', '#1a2e8f', '#5fd4ff', '#2f8fff', '#5c7cff', '#9edcff'],
    ['#ff9a3c', '#ff6bd5', '#8b5cff', '#ffc24a', '#3a1f9f', '#ff7a59', '#b24bff', '#5c3cff', '#ff8fb8'],
    ['#b68cff', '#6e8dff', '#ff6bd5', '#8b5cff', '#241a7a', '#9edcff', '#5c7cff', '#c77dff', '#3f6bff'],
    ['#7fe3ff', '#ff8fb8', '#6e8dff', '#b24bff', '#1f2e9f', '#ff6bd5', '#2ae0ff', '#8b5cff', '#9edcff'],
    ['#ffc24a', '#3f6bff', '#ff6bd5', '#2ae0ff', '#16207a', '#ff9a3c', '#5c7cff', '#b68cff', '#8fe6ff']
  ];
  var MINT = ['#0f5e5a', '#2ad7b0', '#2f8fff', '#7af0c9', '#0b3a55', '#3ee6b5', '#2f8fff', '#b8ffe9', '#1fc9a0'];

  // The timer: counts down with the scroll, a new colour every track, mint on the last track, then the overtime.
  var T = document.querySelector('.story-timer'), timer = null;
  if (T) {
    var scr = T.querySelector('.timer-screen');
    timer = {
      total: +T.getAttribute('data-total'), start: +T.getAttribute('data-elapsed'),
      el: T.querySelector('[data-el]'), rem: T.querySelector('[data-rem]'), n: T.querySelector('[data-n]'),
      arcs: T.querySelectorAll('.t-ring .arc'), dots: T.querySelectorAll('.t-ring .dot circle'),
      pal: -1, idle: 0, last: ''
    };
    timer.perTrack = (timer.total - timer.start) / 15;
    timer.setPalette = function (i) {
      if (i === timer.pal) return; timer.pal = i;
      (i === 6 ? MINT : PAL[i]).forEach(function (c, k) { T.style.setProperty('--a' + k, c); });
    };
    timer.draw = function (elapsed) {
      var t = timer, left = t.total - elapsed, prog = Math.min(1, elapsed / t.total), a = prog * 2 * Math.PI;
      var key = Math.round(elapsed);
      if (key === t.last) return; t.last = key;
      var x = 170 + 168.5 * Math.sin(a), y = 170 - 168.5 * Math.cos(a);
      t.arcs.forEach(function (el) { el.setAttribute('stroke-dasharray', (prog * 1000).toFixed(1) + ' 1000'); });
      t.dots.forEach(function (c) { c.setAttribute('cx', x.toFixed(1)); c.setAttribute('cy', y.toFixed(1)); });
      t.el.textContent = mmss(elapsed);
      t.rem.textContent = left >= 0 ? mmss(left) : '+' + mmss(-left);
      var tracks = Math.max(1, Math.ceil(left / t.perTrack));
      t.n.textContent = tracks;
      var isLast = tracks === 1 || left < 0;
      scr.classList.toggle('is-last', isLast);
      if (!t.hold || isLast) t.setPalette(isLast ? 6 : (15 - tracks) % 6);
    };
  }

  // One column (phones, tablets): the caption gets a fixed band as tall as its tallest caption, so the phone never jumps.
  function bands() {
    stories.forEach(function (sec) {
      var h = 0;
      sec.querySelectorAll('.cap').forEach(function (c) { h = Math.max(h, c.scrollHeight); });
      sec.style.setProperty('--caph', Math.ceil(h) + 'px');
    });
  }
  bands();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(bands);
  var vh = window.innerHeight, ticking = false;
  function update() {
    ticking = false;
    var hh = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--hh')) || 68;
    stories.forEach(function (sec) {
      var r = sec.getBoundingClientRect(), span = r.height - (vh - hh);
      if (r.bottom < -vh || r.top > vh * 2) return;           // far away: skip
      var p = span > 0 ? clamp((hh - r.top) / span) : 0;
      var e = reduce ? 1 : ease(clamp((vh - r.top) / (vh * 0.9)));  // rises in as it arrives
      sec.style.setProperty('--p', p.toFixed(4));
      sec.style.setProperty('--e', e.toFixed(4));
      sec.querySelectorAll('.cap[data-from]').forEach(function (c) {
        c.classList.toggle('on', p >= +c.getAttribute('data-from') && p < +c.getAttribute('data-to'));
      });
      var kind = sec.getAttribute('data-story');
      if (kind === 'fx') {
        var imgs = sec.querySelectorAll('.fx-screen > img'), n = imgs.length;
        var i = Math.min(n - 1, Math.floor(clamp((p - 0.06) / 0.88) * n));
        imgs.forEach(function (im, k) { im.classList.toggle('on', k === i); });
      } else if (kind === 'timer' && timer) {
        timer.p = p;
        timer.hold = p < 0.1 && !reduce;   // at the top the colours cycle on their own
        // 0–.1 hero (ticks by itself), .1–.68 the set runs out, .68–.95 overtime up to +02:10
        var el;
        if (p < 0.1) el = timer.start + timer.idle;
        else if (p < 0.68) el = timer.start + (timer.total - timer.start) * clamp((p - 0.1) / 0.56);
        else el = timer.total + 130 * clamp((p - 0.7) / 0.25);
        timer.draw(el);
      }
    });
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', function () { vh = window.innerHeight; bands(); onScroll(); });
  update();

  // At the top the timer runs by itself (one second a second, a new colour every 8 s), like a set in progress.
  if (timer && !reduce) {
    var beat = 0, run = null;
    function tick() {
      if (timer.p >= 0.1) return;
      timer.idle = (timer.idle + 1) % 600; beat++;
      if (beat % 8 === 0) timer.setPalette((timer.pal + 1) % 6);
      timer.draw(timer.start + timer.idle);
    }
    function go() { if (!run) run = setInterval(tick, 1000); }
    function halt() { clearInterval(run); run = null; }
    go();
    document.addEventListener('visibilitychange', function () { document.hidden ? halt() : go(); });
  }
  // Load all six FX screens early so stepping through them never shows a gap.
  document.querySelectorAll('.fx-screen > img').forEach(function (im) { im.loading = 'eager'; });
})();
