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
V = "7"  # cache tail for next.css / next.js and the app screens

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


def story(L, r):
    """The app shown big. Each chapter is a tall section with a sticky stage: a caption and a phone.
    next.js turns scroll position into progress (0–1) per chapter: the timer counts down, the colours change per track,
    the last track turns mint, then the overtime runs; the FX screens step through six effects; the other phones rise in."""
    f, d, img = L["f"], L["dial"], L["img"]
    pre, post = d["capsule"].split("{n}")
    def h(i):
        return f[i]["h3"]

    def phone(inner, cls="", aria=None):
        role = f' role="img" aria-label="{e(aria)}"' if aria else ""
        return f'''        <div class="device" dir="ltr">
          <div class="screen {cls}"{role}>
{inner}
          </div>
        </div>'''

    def chapter(key, caps, inner, cls="", aria=None, extra="", sid=""):
        sid = f' id="{sid}"' if sid else ""
        return f'''    <section class="story story-{key}"{sid} data-story="{key}"{extra}>
      <div class="stage">
        <div class="wrap stage-grid">
          <div class="caps">
{caps}
          </div>
{phone(inner, cls, aria)}
        </div>
      </div>
    </section>'''

    def cap(html, a=None, b=None, cls=""):
        rng = f' data-from="{a}" data-to="{b}"' if a is not None else ""
        return f'            <div class="cap {cls}"{rng}>{html}</div>'

    def shot(name, alt, cls="", lazy=True):
        return (f'            <img class="{cls}" src="{r}assets/img/{name}?v={V}" width="786" height="1704" alt="{e(alt)}"'
                f'{" loading=\"lazy\"" if lazy else ""} decoding="async">')

    hero = (f'<span class="eyebrow"><i></i>{L["eyebrow"]}</span><h1>{L["h1"]}</h1>'
            f'<div class="ctas"><a class="btn btn-grad" href="{STORE}" rel="noopener">{APPLE}<span>{L["cta_store"]}</span></a>'
            f'<a class="btn btn-glass" href="#news">{L["cta_news"]}</a></div>')
    timer_caps = "\n".join([cap(hero, 0, ".1", "cap-hero"), cap(f"<h2>{h(0)}</h2>", ".1", ".68"),
                            cap(f"<h2>{h(1)}</h2>", ".68", "2", "cap-go")])
    tp = DEMO_ELAPSED / DEMO_TOTAL
    tx, ty = 170 + 168.5 * math.sin(2 * math.pi * tp), 170 - 168.5 * math.cos(2 * math.pi * tp)
    tdash = round(tp * 1000, 1)
    live = f'''            <img class="base" src="{r}assets/img/{img}-timer-base.webp?v={V}" width="786" height="1704" alt="" decoding="async">
            <div class="live" aria-hidden="true">
              <div class="t-glow"></div>
              <div class="t-orb"><span class="mesh"></span></div>
              <svg class="t-ring" viewBox="0 0 340 340">
                <defs>
                  <filter id="tGlow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>
                  <filter id="tSoft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1"/></filter>
                  <filter id="tDot" x="-400%" y="-400%" width="900%" height="900%"><feGaussianBlur stdDeviation="7"/></filter>
                </defs>
                <path class="arc arc-glow" d="M170 1.5 A168.5 168.5 0 1 1 169.99 1.5" pathLength="1000" stroke-dasharray="{tdash} 1000" filter="url(#tGlow)"/>
                <path class="arc" d="M170 1.5 A168.5 168.5 0 1 1 169.99 1.5" pathLength="1000" stroke-dasharray="{tdash} 1000" filter="url(#tSoft)"/>
                <g class="dot"><circle cx="{tx:.1f}" cy="{ty:.1f}" r="17" fill="#fff" opacity=".3" filter="url(#tDot)"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="9" fill="#fff" opacity=".55" filter="url(#tSoft)"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="8" fill="#fff"/></g>
              </svg>
              <span class="t-el">↑ <b data-el>{mmss(DEMO_ELAPSED)}</b></span>
              <span class="t-rem" data-rem>{mmss(DEMO_TOTAL - DEMO_ELAPSED)}</span>
              <span class="t-env">{SUN}<b>17:18</b>{CLOUD}<b>3°</b></span>
              <span class="t-cap">{e(pre)}<b data-n>{DEMO_TRACKS}</b>{e(post)}</span>
              <span class="t-last">{e(d["last"])}</span>
            </div>'''
    fx = f[3]
    fx_imgs = "\n".join(shot(n, fx["alt"] if i == 0 else "", "on" if i == 0 else "") for i, n in enumerate(
        f'{img}-fx-{k}.webp' for k in range(1, fx["frames"] + 1)))
    out = [
        chapter("timer", timer_caps, live, "timer-screen", d["aria"],
                f' data-total="{DEMO_TOTAL}" data-elapsed="{DEMO_ELAPSED}"').replace(
            '<div class="stage">', '<span class="anchor" id="features"></span>\n      <div class="stage">', 1),
        chapter("timetable", cap(f"<h2>{h(2)}</h2>"), shot(f"{img}-timetable.webp", f[2]["alt"])),
        chapter("fx", cap(f"<h2>{h(3)}</h2>"), fx_imgs, "fx-screen"),
        chapter("rec", cap(f"<h2>{h(4)}</h2>"), shot(f"{img}-rec.webp", f[4]["alt"])),
        chapter("history", cap(f"<h2>{h(5)}</h2>"), shot(f"{img}-history.webp", f[5]["alt"])),
    ]
    return "\n\n".join(out)


def shots(L):
    """Every screen image a page needs (main() checks they exist)."""
    img = L["img"]
    names = [f"{img}-timer-base.webp", f"{img}-timetable.webp", f"{img}-rec.webp", f"{img}-history.webp"]
    names += [f"{img}-fx-{k}.webp" for k in range(1, L["f"][3]["frames"] + 1)]
    return names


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
    mixers = "\n".join(f'          <li><b>{n}</b><span>{s}</span></li>' for n, s in L["mixers"])
    wordmark = f'<img class="wordmark" src="{r}assets/img/wordmark.svg" alt="maki" width="109" height="38">'

    return f"""<!doctype html>
<html lang="{L["html_lang"]}"{dir_attr}>
<head>
  <meta charset="utf-8">
  <script>document.documentElement.classList.add("js")</script>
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
{story(L, r)}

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
        for name in shots(L):
            if not os.path.exists(os.path.join(ROOT, "assets/img", name)):
                sys.exit(f"missing image: {name}")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(page(L))
        print("wrote", rel)


if __name__ == "__main__":
    main()
