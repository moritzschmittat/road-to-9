-- Road to 9 · database setup, part 11: how I'm feeling today (2 Dec 2026)
-- A student can pick one of six fixed feelings; it is shared with their study groups only if they switch on
-- "Show how I'm feeling". Fixed choices only, so it can't be used to send messages. It counts for the day it was picked.
alter table public.shares add column if not exists feeling text
  check (feeling is null or feeling in ('good','ok','motivated','tired','stressed','break'));
alter table public.shares add column if not exists feeling_day date;
