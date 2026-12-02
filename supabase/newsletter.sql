-- maki website newsletter sign-ups
-- Visitors (anon role) may only INSERT a new row. Nobody can read, change or delete rows through the public API.

create table if not exists public.maki_newsletter (
  id bigint generated always as identity primary key,
  email text not null,
  lang text not null default 'ko',
  consent boolean not null default false,
  source text,
  created_at timestamptz not null default now(),
  constraint maki_newsletter_email_format check (char_length(email) <= 254 and email ~* '^[^@\s]+@[^@\s]+\.[^@\s]{2,}$'),
  constraint maki_newsletter_lang check (lang in ('ko', 'en', 'ja', 'zh-hans', 'zh-hant', 'fr', 'es', 'de', 'it', 'pt-br', 'nl', 'id', 'ms', 'vi', 'th', 'hi', 'ar')),
  constraint maki_newsletter_consent check (consent = true),
  constraint maki_newsletter_source_len check (source is null or char_length(source) <= 120)
);

create unique index if not exists maki_newsletter_email_unique on public.maki_newsletter (lower(email));

alter table public.maki_newsletter enable row level security;

revoke all on table public.maki_newsletter from anon, authenticated;
grant insert (email, lang, consent, source) on table public.maki_newsletter to anon;

drop policy if exists "anon can sign up" on public.maki_newsletter;
create policy "anon can sign up"
  on public.maki_newsletter
  for insert
  to anon
  with check (consent = true);

-- 2026-12-02: the site has a page for each of the app's 16 languages plus Malay (ms). To update an existing table:
-- alter table public.maki_newsletter drop constraint maki_newsletter_lang;
-- alter table public.maki_newsletter add constraint maki_newsletter_lang
--   check (lang in ('ko', 'en', 'ja', 'zh-hans', 'zh-hant', 'fr', 'es', 'de', 'it', 'pt-br', 'nl', 'id', 'ms', 'vi', 'th', 'hi', 'ar'));
