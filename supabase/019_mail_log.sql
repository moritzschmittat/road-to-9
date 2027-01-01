-- Email history per student for the admin page (1 Jan 2027): date, direction and subject, never the text of an email.
-- Filled by: a trigger for Supabase's own emails (invite, sign-in link), the backup function (automatic emails),
-- the maillog function (emails to and from hello@roadto9.com, from Moritz's Gmail). Deleted with the account.
create table if not exists public.mail_log (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users (id) on delete cascade,
  at timestamptz not null default now(),
  dir text not null check (dir in ('out', 'in')),
  kind text not null check (kind in ('invite', 'signin', 'auto', 'mail')),
  subject text check (length(subject) <= 300),
  ref text unique,      -- Gmail's id of the message: the same email never comes in twice
  thread text           -- Gmail's id of the conversation, to open it
);
create index if not exists mail_log_user on public.mail_log (user_id, at desc);
alter table public.mail_log enable row level security;
revoke all on public.mail_log from anon, authenticated, service_role;
grant select, insert on public.mail_log to service_role;

-- Supabase sets these times once its email has gone out. Whatever goes wrong here, signing in carries on.
create or replace function public.log_auth_mail() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if new.invited_at is not null and (tg_op = 'INSERT' or new.invited_at is distinct from old.invited_at) then
    insert into public.mail_log (user_id, at, dir, kind) values (new.id, new.invited_at, 'out', 'invite');
  elsif tg_op = 'UPDATE' and ((new.recovery_sent_at is not null and new.recovery_sent_at is distinct from old.recovery_sent_at)
     or (new.confirmation_sent_at is not null and new.confirmation_sent_at is distinct from old.confirmation_sent_at)) then
    insert into public.mail_log (user_id, dir, kind) values (new.id, 'out', 'signin');
  end if;
  return new;
exception when others then
  raise warning 'mail_log: %', sqlerrm;
  return new;
end $$;
revoke all on function public.log_auth_mail() from public, anon, authenticated;

create or replace trigger log_auth_mail after insert or update of invited_at, recovery_sent_at, confirmation_sent_at on auth.users
  for each row execute function public.log_auth_mail();

-- How many per student, and when they last wrote (emails and messages from the app): for the cards
create or replace function public.mail_counts()
returns table (user_id uuid, n bigint, last_in timestamptz)
language sql stable security definer set search_path = '' as $$
  select a.user_id, count(*), max(a.at) filter (where a.dir = 'in')
  from (select m.user_id, m.at, m.dir from public.mail_log m
        union all select g.user_id, g.created_at, 'in' from public.messages g where g.user_id is not null) a
  group by a.user_id
$$;
revoke all on function public.mail_counts() from public, anon, authenticated;
grant execute on function public.mail_counts() to service_role;

-- Which Google script may hand in emails: its id is kept the first time it calls, signed in as the admin. No key to copy.
create table if not exists public.mail_sync (
  one boolean primary key default true check (one),
  aud text, last_run timestamptz
);
insert into public.mail_sync (one) values (true) on conflict do nothing;
alter table public.mail_sync enable row level security;
revoke all on public.mail_sync from anon, authenticated, service_role;
grant select, update on public.mail_sync to service_role;
