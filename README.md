# maki website

Marketing, support and privacy pages for **maki** (DJ timer, FX & recorder for iPhone and iPad) by Trail Magic.

- Static site with no build step. Render publishes the repository root.
- Pages: one homepage per app language plus Malay — `/` (Korean), `/en/`, `/ja/`, `/zh-hans/`, `/zh-hant/`, `/fr/`, `/es/`, `/de/`, `/it/`, `/pt-br/`, `/nl/`, `/id/`, `/ms/`, `/vi/`, `/th/`, `/hi/`, `/ar/` (right-to-left) — plus `/support/`, `/en/support/`, `/privacy/`, `/en/privacy/` (Korean and English only). Malay (`/ms/`) is a store and site language only; the app itself has no Malay yet.
- The homepages are generated: edit the copy in `tools/home_i18n.py`, then run `python3 tools/build_home.py` (also rewrites `sitemap.xml`). Screens live in `assets/img/<lang>-iphone-*.webp` and `<lang>-ipad-*.webp`; zh-hant, nl, id, ms, th and ar use the English screens until localized ones exist (`ms-*.webp` are Malay screens from Figma, ready for when the app gets Malay: drop `img="en"` from the ms entry).
- App Store copy for the 12 languages added on 2026-12-02 (11 app languages plus Malay) is in `tools/store/`.
- `/` sends first-time visitors to their browser language (Traditional Chinese — zh-TW, zh-HK, zh-Hant — → `/zh-hant/`, other Chinese → `/zh-hans/`, `in` → `/id/`, any Portuguese → `/pt-br/`, anything unsupported → `/en/`). Crawlers, clicks inside the site and a language picked in the menu (stored in `localStorage` as `maki-lang`) are left alone.
- The newsletter form posts to Supabase (`assets/config.js`). Visitors can only add a sign-up; reading the list needs the Supabase dashboard.
- `supabase/newsletter.sql` creates the table and its security rules.
