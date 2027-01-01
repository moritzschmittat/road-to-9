-- The admin page shows whole conversations (1 Jan 2027, Moritz): the text of emails too. Never for a sign-in link or an invite: their links let someone in.
alter table public.mail_log add column if not exists text text check (length(text) <= 20000);
alter table public.mail_log add constraint mail_log_no_link_text check (text is null or kind in ('auto', 'mail'));
grant update on public.mail_log to service_role;   -- the same email handed in again brings its text up to date
