# maki website

Marketing, support and privacy pages for **maki** (DJ timer, FX & recorder for iPhone and iPad) by Trail Magic.

- Static site with no build step. Render publishes the repository root.
- Pages: `/` (Korean), `/en/`, `/ja/`, `/zh-hans/`, `/fr/`, `/es/`, `/ms/`, `/hi/`, `/vi/`, `/de/`, `/it/`, `/pt-br/`, plus `/support/`, `/en/support/`, `/privacy/`, `/en/privacy/` (support and privacy exist in Korean and English only)
- The 12 homepages are generated: edit the copy in `tools/home_i18n.py`, then run `python3 tools/build_home.py` (also rewrites `sitemap.xml`). Screens live in `assets/img/<lang>-iphone-*.webp` and `<lang>-ipad-*.webp`.
- `/` sends first-time visitors to their browser language (Chinese → `/zh-hans/`, any Portuguese → `/pt-br/`, anything unsupported → `/en/`). Crawlers, clicks inside the site and a language picked in the menu (stored in `localStorage` as `maki-lang`) are left alone.
- The newsletter form posts to Supabase (`assets/config.js`). Visitors can only add a sign-up; reading the list needs the Supabase dashboard.
- `supabase/newsletter.sql` creates the table and its security rules.
