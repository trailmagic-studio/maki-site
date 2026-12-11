#!/usr/bin/env python3
"""Build the maki homepage (1.2: five tabs, real screen recordings) from tools/next_i18n.py + tools/next_i18n_12.py.

Run from the folder root:  python3 tools/build_next.py
Writes index.html (Korean, root) and <code>/index.html for every other language in LANGS.
All asset and language links are relative, so the same output works on Render and in a preview.
"""
import html
import json
import re
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from next_i18n import LANGS  # noqa: E402
from next_i18n_12 import apply  # noqa: E402
from mac_preview import home_link as mac_home_link, build as build_mac  # noqa: E402

for _L in LANGS:
    apply(_L)

SITE = "https://maki.trailmagic.co.kr"
STORE = "https://apps.apple.com/app/id6826535242"
EMAIL = "admin@trailmagic.co.kr"
# Google Search Console, URL-prefix property https://maki.trailmagic.co.kr/ (HTML tag method, 12-09)
GSC_TOKEN = "twocThF5F0uWgzTT3MFUM2d3ta84t_IOLV0FXuJeZZo"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "125"  # cache tail for next.css / next.js, the app screens and clips

with open(os.path.join(ROOT, "tools", "clip_steps_12.json"), encoding="utf-8") as _fh:
    CLIP_STEPS = json.load(_fh)  # "<img>-<chapter>": [[start, end], ...] seconds, one per step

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


# Scroll progress at which each step of a chapter begins (one per step in CLIP_STEPS).
STARTS = {"timer": [0, .5], "dig": [0, .25, .5, .75], "fx": [0, .2, .4, .6, .8], "rec": [0, .2, .4, .6, .78]}
# The FX page's categories and effects, as the mixer's tiles name them (FXMixerCategory, mixerTileName; 1.2).
FX_GROUPS = [
    ("DELAY", ["DELAY", "ECHO", "DUB ECHO", "SHIFT ECHO", "MULTI TAP", "DIGI ECHO"]),
    ("REVERB", ["REVERB", "SPACE"]),
    ("MOD", ["CHORUS", "FLANGER", "PHASER"]),
    ("FILTER", ["FILTER", "DRIVE", "CRUSH", "COMP"]),
    ("GLITCH", ["ROLL", "GRAIN", "FX-ONE"]),
]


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


def plain(html):
    """Headline markup to one plain line (for captions, labels and the phone's step marker)."""
    return e(re.sub(r"\s+", " ", re.sub(r"<br\s*/?>", " ", re.sub(r"<wbr>", "", re.sub(r"</?(em|i|b)>", "", html)))).strip())


def story(L, r):
    """The app shown big, as it runs (1.2, 2026-12-08). Each chapter is a tall section with a sticky stage: captions and
    a phone. Inside the phone a short screen recording of the real app plays one step at a time as you scroll
    (next.js: data-steps = [start, end, loop, progress at which the step begins]). Under the video sit stills of the
    end of every step: they show without script, with reduced motion, or until the video can play."""
    v, img = L["v12"], L["img"]
    tabs, lines = v["tabs"], v["lines"]
    f = L["f"]

    def phone(inner, cls="", aria=None):
        role = f' role="img" aria-label="{e(aria)}"' if aria else ""
        return f'''        <div class="device" dir="ltr">
          <div class="screen {cls}"{role}>
{inner}
          </div>
        </div>'''

    def chapter(key, caps, inner, cls="", aria=None, extra="", before="", mini=""):
        # .pin holds the phone (and on phones a one-line step marker): layout-neutral on wide screens,
        # the part that stays on screen on phones, where the caption is read first and scrolls away.
        mini_html = f"          {mini}\n" if mini else ""
        return f'''    <section class="story story-{key}" data-story="{key}"{extra}>
{before}      <div class="stage">
        <div class="wrap stage-grid">
          <div class="caps">
{caps}
          </div>
          <div class="pin">
{mini_html}{phone(inner, cls, aria)}
          </div>
        </div>
      </div>
    </section>'''

    def cap(html, a=None, b=None, cls=""):
        rng = f' data-from="{a}" data-to="{b}"' if a is not None else ""
        return f'            <div class="cap {cls}"{rng}>{html}</div>'

    def label(tab):
        return f'<span class="tab-label">{e(tab)}</span>'

    def lede(text):
        return f'<p class="lede">{e(text)}</p>' if text else ""

    def clip(key, starts, loops=()):
        """Video of one chapter + a still for the end of each step. starts: scroll progress where each step begins."""
        steps = CLIP_STEPS[f"{img}-{key}"]
        data = [[a, b, 1 if i in loops else 0, starts[i]] for i, (a, b) in enumerate(steps)]
        lazy_attr = ' loading="lazy"'
        stills = "\n".join(
            f'            <img class="still{" on" if i == 0 else ""}" src="{r}assets/img/{img}-{key}-{i}.webp?v={V}" width="786" height="1708" alt=""'
            f'{lazy_attr if (i or key != "timer") else ""} decoding="async">' for i in range(len(steps)))
        video = (f'            <video class="clip" muted playsinline preload="none" disablepictureinpicture aria-hidden="true" '
                 f'poster="{r}assets/img/{img}-{key}-p.webp?v={V}" data-src="{r}assets/clips/{img}-{key}.mp4?v={V}"></video>')
        return stills + "\n" + video, f" data-steps='{json.dumps(data)}'"

    x = L["v13"]
    t_in, t_ex = clip("timer", STARTS["timer"], loops=(0,))
    timer_caps = "\n".join([cap(label(tabs["timer"]) + f"<h2>{x['timer_h']}</h2>" + lede(x["bpm_line"]), 0, STARTS["timer"][1]),
                            cap(label(tabs["timer"]) + f"<h2>{v['next']}</h2>" + lede(x["line_timer"]), STARTS["timer"][1], "2")])
    def rail(items, cls):
        """The steps of a chapter as a list; next.js lights the one playing (data-step)."""
        on_attr = ' class="on"'
        lis = "".join(f'<li data-step="{i}"{on_attr if i == 0 else ""}>{x}</li>' for i, x in enumerate(items))
        return f'<ol class="rail {cls}">{lis}</ol>'

    d_in, d_ex = clip("dig", STARTS["dig"])
    s_in, s_ex = clip("schedule", [0, .45])
    x_in, x_ex = clip("fx", STARTS["fx"])
    c_in, c_ex = clip("rec", STARTS["rec"])
    fx_rail = rail([f'<b>{cat}</b><span>{" · ".join(names)}</span>' for cat, names in FX_GROUPS], "rail-fx")
    rec_rail = rail([e(w) for w in v["rec_steps"]], "rail-row")
    mini_timer = rail([plain(x["timer_h"]), plain(v["next"])], "rail-mini rail-note")
    mini_fx = rail([cat for cat, _ in FX_GROUPS], "rail-mini rail-row rail-cats")
    mini_rec = rail([e(w) for w in v["rec_steps"]], "rail-mini rail-row")
    out = [
        chapter("timer", timer_caps, t_in, "clip-screen", f"maki {tabs['timer']}: " + html.unescape(plain(x['timer_h'])), t_ex, mini=mini_timer),
        chapter("dig", cap(label(tabs["dig"]) + f"<h2>{v['dig']}</h2>" + lede(lines["dig"])),
                d_in, "clip-screen", f"maki {tabs['dig']}: {lines['dig']}", d_ex),
        chapter("schedule", cap(label(tabs["schedule"]) + f"<h2>{v['schedule']}</h2>" + lede(lines["schedule"])),
                s_in, "clip-screen", f"maki {tabs['schedule']}: {lines['schedule']}", s_ex),
        chapter("fx", cap(label(f"{tabs['mixer']} · FX") + f"<h2>{f[3]['h3']}</h2>" + fx_rail),
                x_in, "clip-screen", f"maki {tabs['mixer']} · FX: " + ", ".join(c for c, _ in FX_GROUPS), x_ex, mini=mini_fx),
        chapter("rec", cap(label(f"{tabs['mixer']} · {tabs['sets']}") + f"<h2>{v['sets']}</h2>" + rec_rail),
                c_in, "clip-screen", f"maki {tabs['mixer']} · {tabs['sets']}: " + " → ".join(v["rec_steps"]), c_ex, mini=mini_rec),
    ]
    return "\n\n".join(out)


def shots(L):
    """Every screen image and clip a page needs (main() checks they exist)."""
    img = L["img"]
    names = []
    for key in ("timer", "dig", "schedule", "fx", "rec"):
        names.append(f"clips/{img}-{key}.mp4")
        names += [f"img/{img}-{key}-{k}.webp" for k in ["p"] + list(range(len(CLIP_STEPS[f"{img}-{key}"])))]
    names += [f"img/{img}-{n}.webp" for n in HERO_SHOTS] + [f"img/{img}-{n}.webp" for _, n in HL_SHOTS]
    names += [f"img/{img}-watch-{i}.webp" for i in (1, 2, 3)]
    return names


PLAY = ('<svg class="ico-play" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M8 5.6v12.8c0 .8.9 1.3 1.6.9l10-6.4c.6-.4.6-1.3 0-1.7l-10-6.4C8.9 4.3 8 4.8 8 5.6z"/></svg>'
        '<svg class="ico-pause" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 5h3.2v14H7zM13.8 5H17v14h-3.2z"/></svg>')

# Stills used outside the chapters (12-09): the hero's three screens and one per highlight card.
HERO_SHOTS = ("dig-0", "timer-0", "fx-1")
HL_SHOTS = (("timer", "timer-1"), ("dig", "dig-2"), ("schedule", "schedule-0"), ("fx", "fx-0"), ("rec", "rec-0"),
            ("stage", "stage"), ("watch", "watch-2"))


def split_h1(h1):
    """The 1.2 headline is 'lead<br>lead.<br><em>tagline</em>': the tagline becomes the hero's big line, the lead its subhead."""
    lead, _, tag = h1.partition("<em>")
    lead = re.sub(r"(<br>|<wbr>)+$", "", lead.strip())
    return re.sub(r"<br\s*/?>", " ", lead).replace("<wbr>", ""), tag.replace("</em>", "").replace("<br>", " ")


def hero(L, r):
    """Apple-style hero (12-09): the product on black, its name and one big line, and a buy pill."""
    img, p, x = L["img"], L["v12"]["plans"], L["v13"]
    mac_href, mac_label = mac_home_link(L["code"], r)
    lead, tag = split_h1(L["h1"])
    shots = "\n".join(
        f'        <div class="hero-ph hero-ph-{pos}"><img src="{r}assets/img/{img}-{name}.webp?v={V}" width="786" height="1708" alt="" decoding="async"></div>'
        for pos, name in zip("lcr", HERO_SHOTS))
    return f"""    <section class="hero" aria-labelledby="hero-title">
      <div class="hero-media" aria-hidden="true">
{shots}
      </div>
      <div class="wrap hero-foot">
        <div class="hero-copy">
          <h1 id="hero-title"><span class="hero-name">maki</span><span class="hero-tag">{tag}</span></h1>
          <p class="hero-sub">{lead}</p>
          <p class="mac-home-cta"><a href="{mac_href}">{e(mac_label)} <span aria-hidden="true">↗</span></a></p>
        </div>
        <div class="buy">
          <span class="buy-note">{e(p["free_word"])} · maki Pro {e(x["trial"])}</span>
          <a class="btn-blue" href="{STORE}" rel="noopener">{L["get"]}</a>
        </div>
      </div>
    </section>"""


def highlights(L, r):
    """A carousel of one card per tab (Apple's highlights row): a short line on top, the app screen rising from below."""
    v, x, img = L["v12"], L["v13"], L["img"]
    tabs = v["tabs"]
    caps = {"timer": x["timer_h"], "dig": v["dig"], "schedule": v["schedule"], "fx": L["f"][3]["h3"], "rec": v["sets"],
            "stage": x["stage_h"], "watch": x["watch_h"]}
    names = {"timer": tabs["timer"], "dig": tabs["dig"], "schedule": tabs["schedule"], "fx": "FX", "rec": tabs["sets"],
             "stage": "iPad · iPhone Duo", "watch": "Apple Watch"}
    sizes = {"stage": (1600, 1200, " hl-shot-pad"), "watch": (615, 753, " hl-shot-watch")}
    cards, dots = [], []
    n = len(HL_SHOTS)
    for i, (key, shot) in enumerate(HL_SHOTS):
        cards.append(
            f'          <li class="hl-card hl-{key}" id="hl-{i}" aria-label="{i + 1} / {n}: {e(names[key])}">\n'
            f'            <p class="hl-cap">{plain(caps[key])}</p>\n'
            f'            <img class="hl-shot{sizes.get(key, (0, 0, ""))[2]}" src="{r}assets/img/{img}-{shot}.webp?v={V}" '
            f'width="{sizes.get(key, (786,))[0]}" height="{sizes.get(key, (0, 1708))[1]}" alt="" loading="lazy" decoding="async">\n'
            f'          </li>')
        cur = ' aria-current="true"' if i == 0 else ""
        dots.append(f'<button type="button" class="hl-dot{" on" if i == 0 else ""}" aria-label="{e(names[key])}" aria-controls="hl-{i}"{cur}></button>')
    return f"""    <section class="hl" id="features" aria-labelledby="hl-title">
      <div class="wrap"><h2 class="hl-title" id="hl-title">{e(x["hl_title"])}</h2></div>
      <div class="hl-track" data-hl>
        <ul class="hl-list">
{chr(10).join(cards)}
        </ul>
      </div>
      <div class="hl-ctrl">
        <div class="hl-dots">{"".join(dots)}</div>
        <button type="button" class="hl-play" aria-label="{e(x["pause"])}" data-play="{e(x["play"])}" data-pause="{e(x["pause"])}">{PLAY}</button>
      </div>
    </section>"""



def extras(L, r):
    """iPad / iPhone Duo stage timetable and Apple Watch taps (12-09 20:20), Apple-style: a centred head, then the device."""
    x, img = L["v13"], L["img"]
    no_em = lambda h: h.replace("<em>", "").replace("</em>", "")
    watches = "\n".join(
        f'          <li><figure class="watch"><img src="{r}assets/img/{img}-watch-{i}.webp?v={V}" width="615" height="753" '
        f'alt="" loading="lazy" decoding="async"></figure></li>' for i in (1, 2, 3))
    return f"""    <section class="section feature" id="stage" aria-labelledby="stage-title">
      <div class="wrap feature-head reveal">
        <p class="sec-eyebrow">iPad · iPhone Duo</p>
        <h2 class="feature-title" id="stage-title">{no_em(x["stage_h"])}</h2>
        <p class="feature-lede">{e(x["stage_lede"])}</p>
        <p class="pro-tag"><span>maki Pro</span>{e(x["stage_name"])}</p>
      </div>
      <figure class="tablet reveal" dir="ltr">
        <img src="{r}assets/img/{img}-stage.webp?v={V}" width="1600" height="1200" alt="maki {e(L["v12"]["tabs"]["schedule"])} · {e(x["stage_name"])}: {html.unescape(plain(x["stage_h"]))}" loading="lazy" decoding="async">
      </figure>
    </section>

    <section class="section feature" id="watch" aria-labelledby="watch-title">
      <div class="wrap feature-head reveal">
        <p class="sec-eyebrow">Apple Watch</p>
        <h2 class="feature-title" id="watch-title">{no_em(x["watch_h"])}</h2>
        <p class="feature-lede">{e(x["watch_lede"])}</p>
        <p class="pro-tag"><span>maki Pro</span>{e(x["watch_name"])}</p>
      </div>
      <ul class="watch-row reveal" dir="ltr" aria-label="Apple Watch">
{watches}
      </ul>
    </section>"""


def contact_section(L):
    """Last words on the page (12-09): where to send bugs and ideas."""
    x = L["v13"]
    link = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    return f"""    <section class="section contact" id="contact">
      <div class="wrap reveal">
        <h2>{e(x["contact_h"])}</h2>
        <p>{e(x["contact_line"]).replace("{email}", link)}</p>
      </div>
    </section>"""


def plans_section(L):
    """Free and maki Pro, side by side, at the end of the page (12-08)."""
    p = L["v12"]["plans"]
    def items(rows):
        return "\n".join(f'            <li><b>{e(h)}</b><span>{e(t)}</span></li>' for h, t in rows)
    return f"""    <section class="section plans" id="plans">
      <div class="wrap reveal">
        <h2 class="section-title">{p["h2"].replace("<em>", "").replace("</em>", "")}</h2>
        <div class="plan-grid">
          <div class="plan">
            <h3>{e(p["free_word"])}</h3>
            <ul class="plan-list">
{items(p["free"])}
            </ul>
          </div>
          <div class="plan plan-pro">
            <h3>maki Pro</h3>
            <p class="plan-terms">{e(p["terms"])}</p>
            <ul class="plan-list">
{items(p["paid"])}
            </ul>
          </div>
        </div>
        <p class="plan-note">{e(p["lifetime"])}</p>
        <p class="plan-cta"><a class="btn-blue btn-lg" href="{STORE}" rel="noopener">{L["cta_store"]}</a></p>
      </div>
    </section>"""


def page(L):
    code = L["code"]
    r = rel_root(L)
    mac_href, mac_label = mac_home_link(code, r)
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
    nav = "\n".join(f'          <a class="ln-link hide-sm" href="{h}">{t}</a>' for h, t in L["nav"])
    mixers = "\n".join(f'          <li><b>{n}</b><span>{s}</span></li>' for n, s in L["mixers"])
    no_em = lambda h: h.replace("<em>", "").replace("</em>", "")
    og = "ko" if code == "ko" else "en"

    return f"""<!doctype html>
<html lang="{L["html_lang"]}"{dir_attr}>
<head>
  <meta charset="utf-8">
  <script>document.documentElement.classList.add("js")</script>
{redirect}  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{e(L["title"])}</title>
  <meta name="description" content="{e(L["desc"])}">
  <meta name="google-site-verification" content="{GSC_TOKEN}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
{alternates}
  <link rel="alternate" hreflang="x-default" href="{SITE}/en/">
  <meta name="theme-color" content="#000000">
  <meta name="color-scheme" content="dark">
  <meta name="apple-itunes-app" content="app-id=6826535242">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="maki / Trail Magic">
  <meta property="og:locale" content="{L["og_locale"]}">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{e(L["og_title"])}">
  <meta property="og:description" content="{e(L["og_desc"])}">
  <meta property="og:image" content="{SITE}/assets/img/og-v12-{og}.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(L["og_title"])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{SITE}/assets/img/og-v12-{og}.png">
  <link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
  <link rel="icon" type="image/png" sizes="64x64" href="{r}assets/img/favicon-64.png">
  <link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
  <link rel="stylesheet" href="{r}assets/next.css?v={V}">
  <script type="application/ld+json">
  {ld_json}
  </script>
</head>
<body>
  <a class="skip" href="#main">{L["skip"]}</a>

  <header class="site-header ln">
    <div class="ln-bar">
      <a class="ln-name" href="{rel_link(L, L) or './'}" aria-label="{e(L["home_aria"])}">maki</a>
      <nav class="ln-menu" aria-label="{e(L["nav_aria"])}">
{nav}
{lang_menu(L)}
        <a class="ln-buy" href="{STORE}" rel="noopener">{L["get"]}</a>
      </nav>
    </div>
  </header>

  <main id="main">
{hero(L, r)}

{highlights(L, r)}

{story(L, r)}

{extras(L, r)}

    <section class="section mixer" id="mixer">
      <div class="wrap reveal">
        <p class="sec-eyebrow">{e(L["v12"]["tabs"]["mixer"])}</p>
        <h2 class="section-title">{no_em(L["mix_h2"])}</h2>
        <ul class="mixer-list">
{mixers}
        </ul>
      </div>
    </section>

    <section class="section news" id="news">
      <div class="wrap news-box reveal">
        <h2 class="section-title">{no_em(L["news_h2"])}</h2>
        <form class="news-form" data-subscribe data-lang="{code}" novalidate data-messages="{msgs}">
          <label class="hp" aria-hidden="true">{L["hp"]}<input type="text" name="website" tabindex="-1" autocomplete="off"></label>
          <div class="field">
            <label for="email-{code}" class="hp">{L["email_label"]}</label>
            <input id="email-{code}" type="email" name="email" inputmode="email" autocomplete="email" placeholder="{e(L["placeholder"])}" required maxlength="254">
            <button class="btn-blue" type="submit">{L["submit"]}</button>
          </div>
          <label class="consent">
            <input type="checkbox" name="consent" required>
            <span>{L["consent"].format(privacy=privacy)}</span>
          </label>
          <p class="form-msg" data-msg role="status" aria-live="polite"></p>
        </form>
      </div>
    </section>

{plans_section(L)}

{contact_section(L)}
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <p class="legal">{L["legal"]}</p>
      <div class="foot-row">
        <p class="foot-copy">maki · {L["slogan"]}</p>
        <nav aria-label="{e(L["foot_aria"])}">
          <a href="{support}">{L["foot_support"]}</a>
          <a href="{privacy}">{L["foot_privacy"]}</a>
          <a href="{STORE}" rel="noopener">App Store</a>
          <a href="{mac_href}">{e(mac_label)}</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </nav>
      </div>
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
            if not os.path.exists(os.path.join(ROOT, "assets", name)):
                sys.exit(f"missing image: {name}")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(page(L))
        print("wrote", rel)
    build_mac()


if __name__ == "__main__":
    main()

