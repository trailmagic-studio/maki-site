# maki website

Marketing, support and privacy pages for **maki** (DJ timer, FX & recorder for iPhone and iPad) by Trail Magic.

- Static site with no build step. Render publishes the repository root.
- Pages: `/` (Korean), `/en/`, `/support/`, `/en/support/`, `/privacy/`, `/en/privacy/`
- The newsletter form posts to Supabase (`assets/config.js`). Visitors can only add a sign-up; reading the list needs the Supabase dashboard.
- `supabase/newsletter.sql` creates the table and its security rules.
