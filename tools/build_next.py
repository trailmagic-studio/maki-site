#!/usr/bin/env python3
"""Build the maki 1.1 homepage (Soft theme) from tools/next_i18n.py.

Run from the folder root:  python3 tools/build_next.py
Writes index.html (Korean, root) and <code>/index.html for every other language in LANGS.
All asset and language links are relative, so the same output works on Render and in a preview.
"""
import html
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from next_i18n import LANGS  # noqa: E402

SITE = "https://maki-site.onrender.com"
STORE = "https://apps.apple.com/app/id6826535242"
EMAIL = "admin@trailmagic.co.kr"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "5"  # cache tail for next.css / next.js and the app screens

e = lambda s: html.escape(s, quote=True)

GLOBE = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.8">'
         '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.4 2.6 3.6 5.6 3.6 9s-1.2 6.4-3.6 9c-2.4-2.6-3.6-5.6-3.6-9S9.6 5.6 12 3z"/></g></svg>')
APPLE = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.3 1.9-3.4 2-3.5-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9-.7 0-1.8-.8-3-.8-1.5 0-3 .9-3.8 2.3-1.6 2.8-.4 7 1.2 9.3.8 1.1 1.7 2.4 2.9 2.3 1.2 0 1.6-.7 3-.7s1.8.7 3 .7c1.3 0 2.1-1.1 2.8-2.3.9-1.3 1.3-2.6 1.3-2.6s-2.5-1-2.5-3.8zM14.1 5.8c.6-.8 1.1-1.8 1-2.8-.9 0-2 .6-2.7 1.4-.6.7-1.1 1.7-1 2.7 1 .1 2-.5 2.7-1.3z"/></svg>')
SUN = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round">'
       '<path d="M3 18h18M6.5 18a5.5 5.5 0 0 1 11 0M12 4v4m-2-2 2 2 2-2M4.2 12.2l1.4 1M19.8 12.2l-1.4 1"/></g></svg>')
CLOUD = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" '
         'd="M7 18h10a4 4 0 0 0 .4-8 5.5 5.5 0 0 0-10.6 1.6A3.2 3.2 0 0 0 7 18z"/></svg>')

# Demo state of the hero dial: 120-minute set, 62:10 played, 57:50 left (same as the app design).
DEMO_TOTAL, DEMO_ELAPSED, DEMO_TRACKS = 7200, 3730, 15
R, C = 184, 200


def mmss(sec):
    return f"{sec // 60:02d}:{sec % 60:02d}"


# Root-only (same as the live 1.0.5 site): send first-time visitors to their language. Crawlers, in-site navigation
# and a language the visitor picked before are left alone.
REDIRECT = """  <script>
  (function () {
    try {
      var P = %s;
      if (/bot|crawl|spider|slurp|preview|facebookexternalhit|lighthouse|headless/i.test(navigator.userAgent)) return;
      var ref = document.referrer || '';
      if (ref.indexOf(location.origin + '/') === 0) return;
      var pick = null;
      try { pick = localStorage.getItem('maki-lang'); } catch (err) {}
      if (!P[pick]) {
        pick = 'en';
        var list = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || ''];
        for (var i = 0; i < list.length; i++) {
          var l = String(list[i]).toLowerCase();
          if (l.indexOf('zh') === 0) { pick = /hant|-tw|-hk|-mo/.test(l) ? 'zh-hant' : 'zh-hans'; break; }
          if (l.indexOf('in') === 0 && (l.length === 2 || l.charAt(2) === '-')) { pick = 'id'; break; }
          if (l.indexOf('pt') === 0) { pick = 'pt-br'; break; }
          if (P[l.split('-')[0]]) { pick = l.split('-')[0]; break; }
        }
      }
      if (pick !== 'ko') location.replace(P[pick] + location.search + location.hash);
    } catch (err) {}
  })();
  </script>
"""


def rel_root(L):
    depth = 0 if L["path"] == "/" else L["path"].strip("/").count("/") + 1
    return "../" * depth


def rel_link(src, dst):
    return rel_root(src) + ("" if dst["path"] == "/" else dst["path"].lstrip("/"))


def lang_menu(L):
    items = []
    for o in LANGS:
        cur = ' aria-current="true"' if o is L else ""
        items.append(f'            <li><a href="{rel_link(L, o)}" hreflang="{o["hreflang"]}" lang="{o["html_lang"]}" data-set-lang="{o["code"]}"{cur}>{e(o["name"])}</a></li>')
    return ('          <details class="lang-menu">\n'
            f'            <summary aria-label="{e(L["lang_label"])}: {e(L["name"])}">{GLOBE}<span>{e(L["short"])}</span></summary>\n'
            '            <ul>\n' + "\n".join(items) + '\n            </ul>\n          </details>')


def dial(L):
    d = L["dial"]
    p = DEMO_ELAPSED / DEMO_TOTAL
    ang = 2 * math.pi * p
    dx, dy = C + R * math.sin(ang), C - R * math.cos(ang)
    dash = round(p * 1000, 1)
    pre, post = d["capsule"].split("{n}")
    cap = f"{e(pre)}<b>{DEMO_TRACKS}</b>{e(post)}"
    return f"""          <div class="dial" role="img" aria-label="{e(d["aria"])}" data-dial data-total="{DEMO_TOTAL}" data-elapsed="{DEMO_ELAPSED}">
            <div class="aura-glow" aria-hidden="true"></div>
            <div class="aura-orb" aria-hidden="true"><span class="mesh"></span></div>
            <span class="chip chip-mixer" aria-hidden="true"><i></i>{e(d["mixer"])}</span>
            <svg class="ring" viewBox="0 0 400 400" aria-hidden="true">
              <defs>
                <filter id="lineGlow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter>
                <filter id="lineSoft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.2"/></filter>
                <filter id="dotGlow" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="6"/></filter>
              </defs>
              <path class="arc arc-glow" d="M200 {C - R} A{R} {R} 0 1 1 199.99 {C - R}" pathLength="1000" stroke-dasharray="{dash} 1000" filter="url(#lineGlow)"/>
              <path class="arc" d="M200 {C - R} A{R} {R} 0 1 1 199.99 {C - R}" pathLength="1000" stroke-dasharray="{dash} 1000" filter="url(#lineSoft)"/>
              <g class="dot" data-dot>
                <circle cx="{dx:.1f}" cy="{dy:.1f}" r="17" fill="#ffffff" opacity=".35" filter="url(#dotGlow)"/>
                <circle cx="{dx:.1f}" cy="{dy:.1f}" r="9" fill="#ffffff" opacity=".6" filter="url(#lineSoft)"/>
                <circle cx="{dx:.1f}" cy="{dy:.1f}" r="7" fill="#ffffff"/>
              </g>
            </svg>
            <div class="face" aria-hidden="true">
              <span class="elapsed">↑ <b data-elapsed-text>{mmss(DEMO_ELAPSED)}</b></span>
              <span class="remain" data-remain-text>{mmss(DEMO_TOTAL - DEMO_ELAPSED)}</span>
              <span class="env">{SUN}<b>17:18</b>{CLOUD}<b>3°</b></span>
            </div>
            <span class="capsule" aria-hidden="true">{cap}</span>
            <span class="chip chip-set" aria-hidden="true">{e(d["set"])}</span>
            <span class="chip chip-bpm" aria-hidden="true"><b>128</b> BPM</span>
          </div>"""


def card(L, f, r):
    """A title and the app screen. With frames=N the screen cycles through N images (next.js); the first is the still."""
    head = f"""          <li class="card glow-{f["key"]} reveal" id="f-{f["key"]}">
            <h3>{f["h3"]}</h3>
"""
    if f.get("frames"):
        imgs = "\n".join(
            f'              <img src="{r}assets/img/{name}?v={V}" width="786" height="1704" alt="{e(f["alt"]) if i == 0 else ""}"'
            f'{"" if i == 0 else " aria-hidden=\"true\""}{" class=\"on\"" if i == 0 else ""} loading="lazy">'
            for i, name in enumerate(shots(L, f)))
        body = f'            <div class="shot shot-cycle" data-cycle>\n{imgs}\n            </div>\n'
    else:
        body = f'            <img class="shot" src="{r}assets/img/{shots(L, f)[0]}?v={V}" width="786" height="1704" alt="{e(f["alt"])}" loading="lazy">\n'
    return head + body + "          </li>"


def shots(L, f):
    if f.get("frames"):
        return [f'{L["img"]}-{f["key"]}-{n}.webp' for n in range(1, f["frames"] + 1)]
    return [f'{L["img"]}-{f["key"]}.webp']


def page(L):
    code = L["code"]
    r = rel_root(L)
    redirect = REDIRECT % json.dumps({o["code"]: rel_link(L, o) or "./" for o in LANGS}) if code == "ko" else ""
    url = SITE + L["path"]
    support = f"{SITE}/support/" if code == "ko" else f"{SITE}/en/support/"
    privacy = f"{SITE}/privacy/" if code == "ko" else f"{SITE}/en/privacy/"
    alternates = "\n".join(f'  <link rel="alternate" hreflang="{o["hreflang"]}" href="{SITE}{o["path"]}">' for o in LANGS)
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "maki",
          "operatingSystem": "iOS, iPadOS", "applicationCategory": "MusicApplication",
          "description": L["ld_desc"], "inLanguage": L["html_lang"], "url": url, "downloadUrl": STORE,
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": L["currency"]},
          "publisher": {"@type": "Organization", "name": "Trail Magic", "email": EMAIL}}
    ld_json = json.dumps(ld, ensure_ascii=False, indent=2).replace("\n", "\n  ")
    msgs = e(json.dumps(L["msgs"], ensure_ascii=False))
    dir_attr = f' dir="{L["dir"]}"' if L.get("dir") else ""
    nav = "\n".join(f'          <a class="hide-sm" href="{h}">{t}</a>' for h, t in L["nav"])
    facts = "\n".join(f'          <li><b>{b}</b><span>{s}</span></li>' for b, s in L["facts"])
    cards = "\n".join(card(L, f, r) for f in L["f"])
    devices = "\n".join(f'          <li>{d}</li>' for d in L["devices"])
    mixers = "\n".join(f'          <li><b>{n}</b><span>{s}</span></li>' for n, s in L["mixers"])
    wordmark = f'<img class="wordmark" src="{r}assets/img/wordmark.svg" alt="maki" width="109" height="38">'

    return f"""<!doctype html>
<html lang="{L["html_lang"]}"{dir_attr}>
<head>
  <meta charset="utf-8">
{redirect}  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{e(L["title"])}</title>
  <meta name="description" content="{e(L["desc"])}">
  <link rel="canonical" href="{url}">
{alternates}
  <link rel="alternate" hreflang="x-default" href="{SITE}/en/">
  <meta name="theme-color" content="#05060b">
  <meta name="color-scheme" content="dark">
  <meta name="apple-itunes-app" content="app-id=6826535242">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="maki / Trail Magic">
  <meta property="og:locale" content="{L["og_locale"]}">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{e(L["og_title"])}">
  <meta property="og:description" content="{e(L["og_desc"])}">
  <meta property="og:image" content="{SITE}/assets/img/og-v11-{"ko" if L["code"] == "ko" else "en"}.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(L["og_title"])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{SITE}/assets/img/og-v11-{"ko" if L["code"] == "ko" else "en"}.png">
  <link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
  <link rel="icon" type="image/png" sizes="64x64" href="{r}assets/img/favicon-64.png">
  <link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
  <link rel="preload" href="{r}assets/fonts/jost-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{r}assets/next.css?v={V}">
  <script type="application/ld+json">
  {ld_json}
  </script>
</head>
<body>
  <a class="skip" href="#main">{L["skip"]}</a>
  <div class="aura" aria-hidden="true"></div>

  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="{rel_link(L, L)}" aria-label="{e(L["home_aria"])}">{wordmark}</a>
      <nav class="nav" aria-label="{e(L["nav_aria"])}">
{nav}
{lang_menu(L)}
        <a class="btn btn-sm btn-grad" href="{STORE}" rel="noopener">{L["get"]}</a>
      </nav>
    </div>
  </header>

  <main id="main">
    <section class="hero">
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <span class="eyebrow"><i></i>{L["eyebrow"]}</span>
          <h1>{L["h1"]}</h1>
          <div class="ctas">
            <a class="btn btn-grad" href="{STORE}" rel="noopener">{APPLE}<span>{L["cta_store"]}</span></a>
            <a class="btn btn-glass" href="#news">{L["cta_news"]}</a>
          </div>
        </div>
        <div class="hero-visual">
{dial(L)}
        </div>
      </div>
    </section>

    <section class="facts" aria-label="{e(L["facts_aria"])}">
      <div class="wrap">
        <ul>
{facts}
        </ul>
      </div>
    </section>

    <section class="section" id="features" aria-label="{e(L["features_aria"])}">
      <div class="wrap">
        <ul class="cards">
{cards}
        </ul>
        <ul class="devices reveal">
{devices}
        </ul>
      </div>
    </section>

    <section class="section" id="mixer">
      <div class="wrap mixer-box reveal">
        <h2>{L["mix_h2"]}</h2>
        <ul class="mixer-list">
{mixers}
        </ul>
      </div>
    </section>

    <section class="section news" id="news">
      <div class="wrap news-box reveal">
        <h2>{L["news_h2"]}</h2>
        <form class="news-form" data-subscribe data-lang="{code}" novalidate data-messages="{msgs}">
          <label class="hp" aria-hidden="true">{L["hp"]}<input type="text" name="website" tabindex="-1" autocomplete="off"></label>
          <div class="field">
            <label for="email-{code}" class="hp">{L["email_label"]}</label>
            <input id="email-{code}" type="email" name="email" inputmode="email" autocomplete="email" placeholder="{e(L["placeholder"])}" required maxlength="254">
            <button class="btn btn-grad" type="submit">{L["submit"]}</button>
          </div>
          <label class="consent">
            <input type="checkbox" name="consent" required>
            <span>{L["consent"].format(privacy=privacy)}</span>
          </label>
          <p class="form-msg" data-msg role="status" aria-live="polite"></p>
        </form>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <div class="row">
        <div class="foot-brand">
          <a class="brand" href="{rel_link(L, L)}">{wordmark}</a>
          <p class="slogan">{L["slogan"]}</p>
        </div>
        <nav aria-label="{e(L["foot_aria"])}">
          <a href="{support}">{L["foot_support"]}</a>
          <a href="{privacy}">{L["foot_privacy"]}</a>
          <a href="{STORE}" rel="noopener">App Store</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </nav>
      </div>
      <p class="legal">{L["legal"]}</p>
    </div>
  </footer>

  <script src="{r}assets/config.js"></script>
  <script src="{r}assets/next.js?v={V}" defer></script>
</body>
</html>
"""


def main():
    for L in LANGS:
        rel = "index.html" if L["path"] == "/" else L["path"].strip("/") + "/index.html"
        out = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        for f in L["f"]:
            for name in shots(L, f):
                if not os.path.exists(os.path.join(ROOT, "assets/img", name)):
                    sys.exit(f"missing image: {name}")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(page(L))
        print("wrote", rel)


if __name__ == "__main__":
    main()
