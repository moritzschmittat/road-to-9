-- Road to 9 · database setup, part 13: the session in progress (13 Dec 2026)
-- While a student studies, the app keeps the unfinished session (topic, timer, notes, ratings so far) here as well as on
-- the device, about once a minute, so it survives a closed tab, cleared browser data or a switch to another device.
-- One row per account, overwritten each time; emptied (run = null) when the session is finished. Only the student's own
-- account can read or write it, through the two functions below. Deleted with the account.
create table if not exists public.open_sessions (
  user_id uuid primary key references auth.users (id) on delete cascade,
  run jsonb check (run is null or octet_length(run::text) <= 20000),
  at timestamptz not null default now()
);
alter table public.open_sessions enable row level security;
revoke all on public.open_sessions from anon, authenticated;

-- save (or clear, with null) the open session; an older copy never overwrites a newer one
create or replace function public.put_open_session(p_run jsonb, p_at timestamptz)
returns void language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then return; end if;
  if p_run is not null and octet_length(p_run::text) > 20000 then return; end if;
  insert into public.open_sessions (user_id, run, at) values (auth.uid(), p_run, least(p_at, now() + interval '5 minutes'))
  on conflict (user_id) do update set run = excluded.run, at = excluded.at
  where public.open_sessions.at <= excluded.at;
end;
$$;
create or replace function public.get_open_session()
returns table (run jsonb, at timestamptz) language sql security definer set search_path = '' stable as $$
  select o.run, o.at from public.open_sessions o where o.user_id = auth.uid();
$$;
revoke all on function public.put_open_session(jsonb, timestamptz) from public, anon;
revoke all on function public.get_open_session() from public, anon;
grant execute on function public.put_open_session(jsonb, timestamptz) to authenticated;
grant execute on function public.get_open_session() to authenticated;
