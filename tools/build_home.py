#!/usr/bin/env python3
"""Build the 16 language homepages (the app's languages) and sitemap.xml from tools/home_i18n.py.

Run from the repository root:  python3 tools/build_home.py
Writes index.html (Korean, root), <code>/index.html for every other language, and sitemap.xml.
"""
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from home_i18n import LANGS  # noqa: E402

SITE = "https://maki-site.onrender.com"
STORE = "https://apps.apple.com/app/id6826535242"
EMAIL = "admin@trailmagic.co.kr"
UPDATED = "2026-12-02"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

e = lambda s: html.escape(s, quote=True)  # plain text -> safe HTML / attribute

GLOBE = ('<svg class="globe" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.8">'
         '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.4 2.6 3.6 5.6 3.6 9s-1.2 6.4-3.6 9c-2.4-2.6-3.6-5.6-3.6-9S9.6 5.6 12 3z"/></g></svg>')
DOWNLOAD = ('<svg class="apple" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" d="M12 3v12m0 0-5-5m5 5 5-5M5 21h14" '
            'stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# Root-only: send first-time visitors to their language. Crawlers, in-site navigation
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


def docs_for(L):
    """Support and privacy pages exist in Korean and English only."""
    if L["code"] == "ko":
        return "/support/", "/privacy/"
    return "/en/support/", "/en/privacy/"


def lang_menu(L):
    items = []
    for o in LANGS:
        cur = ' aria-current="true"' if o["code"] == L["code"] else ""
        items.append(f'          <li><a href="{o["path"]}" hreflang="{o["hreflang"]}" lang="{o["html_lang"]}" data-set-lang="{o["code"]}"{cur}>{e(o["name"])}</a></li>')
    return (f'        <details class="lang-menu">\n'
            f'          <summary aria-label="{e(L["lang_label"])}: {e(L["name"])}">{GLOBE}<span>{e(L["short"])}</span></summary>\n'
            f'          <ul>\n' + "\n".join(items) + '\n          </ul>\n        </details>')


def footer_langs(L):
    links = []
    for o in LANGS:
        cur = ' aria-current="true"' if o["code"] == L["code"] else ""
        links.append(f'<a href="{o["path"]}" hreflang="{o["hreflang"]}" lang="{o["html_lang"]}" data-set-lang="{o["code"]}"{cur}>{e(o["name"])}</a>')
    return f'      <nav class="langs" aria-label="{e(L["lang_label"])}">\n        ' + "\n        ".join(links) + "\n      </nav>"


def feature(L, i):
    f = L["f"][i]
    code = L.get("img", L["code"])
    media = [("phone", "iphone-timer", 786, 1704), ("tablet", "ipad-timetable", 1700, 1116), ("phone", "iphone-flow", 786, 1704),
             ("tablet", "ipad-fx", 1700, 1116), ("tablet", "ipad-rec", 1700, 1116), ("phone", "iphone-guide", 786, 1704)][i]
    flip = " flip" if i % 2 else ""
    lis = "\n".join(f"              <li>{x}</li>" for x in f["li"])
    return f"""        <div class="feature{flip} reveal">
          <div>
            <span class="tag">{f["tag"]}</span>
            <h3>{f["h3"]}</h3>
            <p>{f["p"]}</p>
            <ul>
{lis}
            </ul>
          </div>
          <div class="media"><div class="{media[0]}"><img src="/assets/img/{code}-{media[1]}.webp" width="{media[2]}" height="{media[3]}" alt="{e(f["alt"])}" loading="lazy"></div></div>
        </div>"""


def page(L):
    code, path = L["code"], L["path"]
    img = L.get("img", code)
    url = SITE + path
    support, privacy = docs_for(L)
    og_img = "og-ko.png" if code == "ko" else "og-en.png"
    alternates = "\n".join(f'  <link rel="alternate" hreflang="{o["hreflang"]}" href="{SITE}{o["path"]}">' for o in LANGS)
    og_alts = "\n".join(f'  <meta property="og:locale:alternate" content="{o["og_locale"]}">' for o in LANGS if o is not L)
    ld = {
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "maki",
        "operatingSystem": "iOS, iPadOS", "applicationCategory": "MusicApplication",
        "description": L["ld_desc"], "inLanguage": L["html_lang"], "url": url, "downloadUrl": STORE,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": L["currency"]},
        "publisher": {"@type": "Organization", "name": "Trail Magic", "email": EMAIL},
    }
    ld_json = json.dumps(ld, ensure_ascii=False, indent=2).replace("\n", "\n  ")
    msgs = e(json.dumps(L["msgs"], ensure_ascii=False))
    mailto = f'mailto:{EMAIL}?subject={L["mail_subject"]}'
    facts = "\n".join(f"          <li><b>{b}</b><span>{s}</span></li>" for b, s in L["facts"])
    steps = "\n".join(f"              <li>{s}</li>" for s in L["steps"])
    features = "\n\n".join(feature(L, i) for i in range(6))
    dir_attr = f' dir="{L["dir"]}"' if L.get("dir") else ""
    redirect = REDIRECT % json.dumps({o["code"]: o["path"] for o in LANGS}) if code == "ko" else ""

    return f"""<!doctype html>
<html lang="{L["html_lang"]}"{dir_attr}>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{redirect}  <title>{e(L["title"])}</title>
  <meta name="description" content="{e(L["desc"])}">
  <link rel="canonical" href="{url}">
{alternates}
  <link rel="alternate" hreflang="x-default" href="{SITE}/en/">
  <meta name="theme-color" content="#080808">
  <meta name="apple-itunes-app" content="app-id=6826535242">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="maki / Trail Magic">
  <meta property="og:locale" content="{L["og_locale"]}">
{og_alts}
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{e(L["og_title"])}">
  <meta property="og:description" content="{e(L["og_desc"])}">
  <meta property="og:image" content="{SITE}/assets/img/{og_img}?v=2">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/svg+xml" href="/assets/img/app-icon.svg?v=2">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png?v=2">
  <link rel="icon" type="image/png" sizes="64x64" href="/assets/img/favicon-64.png?v=2">
  <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png?v=2">
  <link rel="stylesheet" href="/assets/site.css?v=4">
  <script type="application/ld+json">
  {ld_json}
  </script>
</head>
<body>
  <a class="skip" href="#main">{L["skip"]}</a>

  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="{path}" aria-label="{e(L["home_aria"])}">
        <img class="wordmark" src="/assets/img/logo-wordmark.svg" alt="maki" width="79" height="30"><small>BY TRAIL MAGIC</small>
      </a>
      <nav class="nav" aria-label="{e(L["nav_aria"])}">
        <a class="hide-sm" href="#features">{L["nav_features"]}</a>
        <a class="hide-sm" href="{support}">{L["nav_support"]}</a>
        <a class="hide-sm" href="{privacy}">{L["nav_privacy"]}</a>
{lang_menu(L)}
        <a class="get" href="{STORE}" rel="noopener">{L["get"]}</a>
      </nav>
    </div>
  </header>

  <main id="main">
    <section class="hero">
      <div class="wrap">
        <span class="eyebrow"><i></i>{L["eyebrow"]}</span>
        <h1>{L["h1"]}</h1>
        <p class="lead">{L["lead"]}</p>
        <div class="ctas">
          <a class="btn btn-primary" href="{STORE}" rel="noopener">
            {DOWNLOAD}
            {L["cta_store"]}
          </a>
          <a class="btn btn-ghost" href="#news">{L["cta_news"]}</a>
        </div>
        <p class="note">{L["note"]}</p>
        <div class="hero-phones">
          <div class="phone side"><img src="/assets/img/{img}-iphone-flow.webp" width="786" height="1704" alt="{e(L["alt_flow"])}" fetchpriority="low"></div>
          <div class="phone mid"><img src="/assets/img/{img}-iphone-timer.webp" width="786" height="1704" alt="{e(L["alt_timer"])}" fetchpriority="high"></div>
          <div class="phone side"><img src="/assets/img/{img}-iphone-fx.webp" width="786" height="1704" alt="{e(L["alt_fx"])}" fetchpriority="low"></div>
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

    <section class="section" id="features">
      <div class="wrap">
        <div class="section-head reveal">
          <span class="kicker">Features</span>
          <h2>{L["feat_h2"]}</h2>
          <p>{L["feat_p"]}</p>
        </div>

{features}
      </div>
    </section>

    <section class="section mixer" id="mixer">
      <div class="wrap">
        <div class="section-head reveal">
          <span class="kicker">Mixer</span>
          <h2>{L["mix_h2"]}</h2>
          <p>{L["mix_p"]}</p>
        </div>
        <div class="mixer-grid">
          <div class="card reveal">
            <h3>{L["mix_c1_h3"]}</h3>
            <p>{L["mix_c1_p"]}</p>
            <ul class="mixer-list">
              <li><b>Allen &amp; Heath Xone:96</b><span class="status on">{L["supported"]}</span></li>
              <li><span>{L["more"]}</span><span class="status soon">{L["soon"]}</span></li>
            </ul>
            <p class="fine">{L["request"].format(mailto=mailto)}</p>
          </div>
          <div class="card reveal">
            <h3>{L["mix_c2_h3"]}</h3>
            <ol class="steps">
{steps}
            </ol>
            <p class="fine">{L["mix_fine"]}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section band">
      <div class="wrap reveal">
        <img class="icon" src="/assets/img/app-icon-512.png?v=2" width="96" height="96" alt="{e(L["band_icon_alt"])}">
        <h2>{L["band_h2"]}</h2>
        <p>{L["band_p"]}</p>
        <div class="plans">
          <div class="card"><b>maki</b><p>{L["plan_free"]}</p></div>
          <div class="card pro"><b>maki Pro</b><p>{L["plan_pro"]}</p></div>
        </div>
        <a class="btn btn-primary" href="{STORE}" rel="noopener">{L["band_cta"]}</a>
      </div>
    </section>

    <section class="section news" id="news">
      <div class="wrap news-box">
        <div class="reveal">
          <span class="kicker">Newsletter</span>
          <h2>{L["news_h2"]}</h2>
          <p class="lead" style="color:var(--muted)">{L["news_lead"]}</p>
        </div>
        <form class="news-form reveal" data-subscribe data-lang="{code}" novalidate
          data-messages="{msgs}">
          <label class="hp" aria-hidden="true">{L["hp"]}<input type="text" name="website" tabindex="-1" autocomplete="off"></label>
          <div class="field">
            <label for="email-{code}" class="hp">{L["email_label"]}</label>
            <input id="email-{code}" type="email" name="email" inputmode="email" autocomplete="email" placeholder="{e(L["placeholder"])}" required maxlength="254">
            <button class="btn btn-primary" type="submit">{L["submit"]}</button>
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
        <div>
          <a class="brand" href="{path}"><img class="wordmark" src="/assets/img/logo-wordmark.svg" alt="maki" width="79" height="30"><small>BY TRAIL MAGIC</small></a>
        </div>
        <nav aria-label="{e(L["foot_aria"])}">
          <a href="{support}">{L["foot_support"]}</a>
          <a href="{privacy}">{L["foot_privacy"]}</a>
          <a href="{STORE}" rel="noopener">App Store</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </nav>
      </div>
{footer_langs(L)}
      <p class="legal">{L["legal"]}</p>
    </div>
  </footer>

  <script src="/assets/config.js"></script>
  <script src="/assets/site.js?v=4" defer></script>
</body>
</html>
"""


RETIRED = []  # codes whose old pages should redirect to /en/
RETIRED_PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="robots" content="noindex">
  <meta http-equiv="refresh" content="0; url=/en/">
  <link rel="canonical" href="https://maki-site.onrender.com/en/">
  <title>maki — DJ Timer, FX &amp; Recorder</title>
  <script>location.replace('/en/' + location.hash);</script>
</head>
<body><p><a href="/en/">maki — DJ Timer, FX &amp; Recorder</a></p></body>
</html>
"""


def sitemap():
    urls = [o["path"] for o in LANGS] + ["/support/", "/en/support/", "/privacy/", "/en/privacy/"]
    rows = "\n".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}\n</urlset>\n'


def main():
    for L in LANGS:
        rel = "index.html" if L["path"] == "/" else L["path"].strip("/") + "/index.html"
        out = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(page(L))
        for img in ("iphone-timer", "iphone-flow", "iphone-fx", "iphone-guide", "ipad-timetable", "ipad-fx", "ipad-rec"):
            pre = L.get("img", L["code"])
            if not os.path.exists(os.path.join(ROOT, "assets/img", f'{pre}-{img}.webp')):
                sys.exit(f'missing image: {pre}-{img}.webp')
        print("wrote", rel)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(sitemap())
    print("wrote sitemap.xml")
    # Retired pages (languages the app does not ship): keep the address working, send visitors to English.
    for code in RETIRED:
        out = os.path.join(ROOT, code, "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(RETIRED_PAGE)
        print("wrote", code + "/index.html (redirect to /en/)")


if __name__ == "__main__":
    main()
