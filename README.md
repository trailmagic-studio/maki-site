# maki website

Marketing, support and privacy pages for **maki** (DJ timer, FX & recorder for iPhone and iPad) by Trail Magic.

- Static site with no build step. Render publishes the repository root.
- Pages: one homepage per app language plus Malay — `/` (Korean), `/en/`, `/ja/`, `/zh-hans/`, `/zh-hant/`, `/fr/`, `/es/`, `/de/`, `/it/`, `/pt-br/`, `/nl/`, `/id/`, `/ms/`, `/vi/`, `/th/`, `/hi/`, `/ar/` (right-to-left) — plus `/support/`, `/en/support/`, `/privacy/`, `/en/privacy/` (Korean and English only). Malay (`/ms/`) is a store and site language only; the app itself has no Malay yet.
- The homepages are the 1.1 design (2026-12-03: Soft dark theme with the app's Aura light, wordmark without eyes, no price talk). They are generated: edit the copy in `tools/next_i18n.py`, then run `python3 tools/build_next.py` (writes `index.html` and the 16 language folders; styles and script in `assets/next.css` and `assets/next.js`, Jost font in `assets/fonts/` under the OFL). Screens are `assets/img/ko-*.webp` (Korean) and `assets/img/en-*.webp` (every other language); the FX card cycles `*-fx-1…6.webp`. Share images: `assets/img/og-v11-ko.png`, `og-v11-en.png`.
- `tools/build_home.py` and `tools/home_i18n.py` built the previous (1.0.5) homepage. Do not run `build_home.py`: it would overwrite the 1.1 pages. Its styles (`assets/site.css`, `assets/site.js`, `assets/img/logo-wordmark.svg`) are still used by the support and privacy pages.
- App Store copy for the 12 languages added on 2026-12-02 (11 app languages plus Malay) is in `tools/store/`.
- `/` sends first-time visitors to their browser language (Traditional Chinese — zh-TW, zh-HK, zh-Hant — → `/zh-hant/`, other Chinese → `/zh-hans/`, `in` → `/id/`, any Portuguese → `/pt-br/`, anything unsupported → `/en/`). Crawlers, clicks inside the site and a language picked in the menu (stored in `localStorage` as `maki-lang`) are left alone.
- The newsletter form posts to Supabase (`assets/config.js`). Visitors can only add a sign-up; reading the list needs the Supabase dashboard.
- `supabase/newsletter.sql` creates the table and its security rules.
