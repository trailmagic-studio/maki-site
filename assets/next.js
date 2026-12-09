/* maki website — newsletter form, language menu, scroll reveal, scroll story (screen recordings of the app, step by step) */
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

  // ── Highlights (12-09): one card per tab in a row that swipes; the dots and the play button work it like Apple's.
  // It advances every few seconds while it is on screen and playing; reduced motion starts it paused.
  (function () {
    var sec = document.querySelector('.hl');
    if (!sec) return;
    var track = sec.querySelector('[data-hl]'), btn = sec.querySelector('.hl-play');
    var cards = [].slice.call(sec.querySelectorAll('.hl-card')), dots = [].slice.call(sec.querySelectorAll('.hl-dot'));
    var cur = 0, playing = !reduce, visible = false, timer = null, settle = null, DELAY = 5200;
    function mid(el) { var r = el.getBoundingClientRect(); return r.left + r.width / 2; }
    function mark(i) {
      dots.forEach(function (d, k) {
        d.classList.toggle('on', k === i);
        if (k === i) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current');
      });
    }
    function go(i) {
      cur = (i + cards.length) % cards.length;
      track.scrollBy({ left: mid(cards[cur]) - mid(track), behavior: reduce ? 'auto' : 'smooth' });
      mark(cur);
    }
    function schedule() {
      clearTimeout(timer);
      if (playing && visible) timer = setTimeout(function () { go(cur + 1); schedule(); }, DELAY);
    }
    function setPlaying(p) {
      playing = p;
      btn.classList.toggle('paused', !p);
      btn.setAttribute('aria-label', btn.getAttribute(p ? 'data-pause' : 'data-play'));
      schedule();
    }
    btn.addEventListener('click', function () { setPlaying(!playing); });
    dots.forEach(function (d, k) { d.addEventListener('click', function () { go(k); schedule(); }); });
    track.addEventListener('scroll', function () {
      clearTimeout(settle);
      settle = setTimeout(function () {
        var m = mid(track), best = 0, bd = Infinity;
        cards.forEach(function (c, k) { var dd = Math.abs(mid(c) - m); if (dd < bd) { bd = dd; best = k; } });
        if (best !== cur) { cur = best; mark(cur); }
        schedule();
      }, 90);
    }, { passive: true });
    track.addEventListener('pointerdown', function () { clearTimeout(timer); }, { passive: true });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { visible = en[0].isIntersecting; schedule(); }, { threshold: 0.45 }).observe(track);
    }
    document.addEventListener('visibilitychange', function () { if (document.hidden) clearTimeout(timer); else schedule(); });
    setPlaying(playing);
  })();

  // ── Scroll story. Each [data-story] section is tall with a sticky stage; progress p (0–1) = how far it has been scrolled.
  var stories = [].slice.call(document.querySelectorAll('[data-story]'));
  if (!stories.length) return;
  function clamp(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
  function ease(v) { return 1 - Math.pow(1 - v, 3); }

  // Screen recordings of the real app (1.2). data-steps: [[start, end, loop, p], ...] — when p passes a step's p, that
  // step's part of the video plays once (or loops) and stops on its last frame. Stills under the video show the end of
  // each step; they stay when the video can't play (no autoplay, Low Power Mode, reduced motion).
  var clips = [];
  stories.forEach(function (sec) {
    var raw = sec.getAttribute('data-steps'), v = sec.querySelector('video.clip');
    if (!raw || !v) return;
    clips.push({ sec: sec, v: v, steps: JSON.parse(raw), stills: sec.querySelectorAll('.still'), marks: sec.querySelectorAll('[data-step]'),
                 step: -1, seg: null, loaded: false, near: false, seen: false });
  });
  function loadClip(c) {
    if (c.loaded || reduce) return;
    c.loaded = true;
    c.v.preload = 'auto';
    c.v.src = c.v.getAttribute('data-src');
    c.v.addEventListener('playing', function () { c.v.classList.add('ready'); });
    c.v.addEventListener('seeked', function () { if (c.v.readyState >= 2 && c.played) c.v.classList.add('ready'); });
    c.v.addEventListener('error', function () { c.v.classList.remove('ready'); });
  }
  function playSeg(c) {
    var s = c.seg;
    if (!s || reduce || !c.loaded || !c.near) return;
    var v = c.v;
    try {
      if (c.fresh || v.currentTime < s[0] - 0.05 || v.currentTime > s[1] + 0.05) v.currentTime = s[0];
    } catch (err) { /* not seekable yet: play() starts at the start of the file */ }
    c.fresh = false;
    if (v.currentTime >= s[1] - 0.04 && !s[2]) return;     // already at the end of a one-shot step
    var pr = v.play();
    c.played = true;
    if (pr && pr.catch) pr.catch(function () { v.classList.remove('ready'); });
  }
  function setStep(c, k) {
    if (k === c.step) return;
    c.step = k; c.seg = c.steps[k]; c.fresh = true;
    c.stills.forEach(function (im, i) { im.classList.toggle('on', i === k); });
    c.marks.forEach(function (m) { m.classList.toggle('on', +m.getAttribute('data-step') === k); });
    playSeg(c);
  }
  // Keep each playing step inside its range: loop it, or stop on its last frame.
  function guard() {
    clips.forEach(function (c) {
      var v = c.v, s = c.seg;
      if (!s || v.paused || !c.loaded) return;
      if (v.currentTime >= s[1] - 0.04) {
        if (s[2]) { v.currentTime = s[0]; } else { v.pause(); try { v.currentTime = Math.max(s[0], s[1] - 0.05); } catch (err) {} }
      } else if (v.currentTime < s[0] - 0.3) { v.currentTime = s[0]; }
    });
    requestAnimationFrame(guard);
  }
  if (clips.length && !reduce) requestAnimationFrame(guard);

  // One column (phones, tablets): the caption gets a fixed band as tall as its tallest caption, so the phone never jumps.
  function bands() {
    stories.forEach(function (sec) {
      var h = 0;
      sec.querySelectorAll('.cap').forEach(function (c) { h = Math.max(h, c.scrollHeight); });
      sec.style.setProperty('--caph', Math.ceil(h) + 'px');
      // phones: the step marker above the pinned phone takes its own height; the phone gets the rest
      var m = sec.querySelector('.rail-mini');
      sec.style.setProperty('--mini', m && m.offsetHeight ? Math.ceil(m.offsetHeight + 8) + 'px' : '0px');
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
      var c = null;
      for (var i = 0; i < clips.length; i++) if (clips[i].sec === sec) c = clips[i];
      if (c) {
        var near = r.top < vh * 2.2 && r.bottom > -vh * 0.5;              // load a little before it arrives
        if (near) loadClip(c);
        var inView = r.top < vh && r.bottom > hh;
        if (inView !== c.near) {
          c.near = inView;
          if (!inView) c.v.pause(); else playSeg(c);
        }
      }
      if (r.bottom < -vh || r.top > vh * 2) return;           // far away: skip
      var p = span > 0 ? clamp((hh - r.top) / span) : 0;
      var e = reduce ? 1 : ease(clamp((vh - r.top) / (vh * 0.9)));  // rises in as it arrives
      sec.style.setProperty('--p', p.toFixed(4));
      sec.style.setProperty('--e', e.toFixed(4));
      sec.querySelectorAll('.cap[data-from]').forEach(function (cp) {
        cp.classList.toggle('on', p >= +cp.getAttribute('data-from') && p < +cp.getAttribute('data-to'));
      });
      if (c) {
        var k = 0;
        for (var j = 0; j < c.steps.length; j++) if (p >= c.steps[j][3]) k = j;
        setStep(c, k);
      }
    });
  }
  // Phones: the header steps aside while scrolling down, so the app screen can use the whole height; it comes back on the way up.
  var phone = window.matchMedia('(max-width: 760px)'), lastY = window.scrollY, root = document.documentElement;
  function header() {
    var y = window.scrollY;
    if (!phone.matches || y < 120) root.classList.remove('head-away');
    else if (y > lastY + 6) root.classList.add('head-away');
    else if (y < lastY - 6) root.classList.remove('head-away');
    if (Math.abs(y - lastY) > 6 || y < 120) lastY = y;
  }
  function onScroll() { header(); if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', function () { vh = window.innerHeight; bands(); onScroll(); });
  document.addEventListener('visibilitychange', function () {
    clips.forEach(function (c) { if (document.hidden) c.v.pause(); else if (c.near) playSeg(c); });
  });
  update();
})();
