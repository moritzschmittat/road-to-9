-- Road to 9 · database setup, part 19: snapshots (2 Jan 2027)
-- A student can send us one copy of part of their planner (Settings → Account and data, or with Report a problem). One per student; a new one
-- replaces the old one. The admin function shows it under a number and never returns user_id. No name, email, journal, to-dos, feelings or results:
-- the app leaves them out, and share_snapshot() throws away every field that isn't on the list. Deleted by the student, with the account, or on
-- 31 August 2027 (cron). Not part of the nightly backup.
create table if not exists public.snapshots (
  id         uuid primary key default gen_random_uuid(),
  no         int generated always as identity,
  user_id    uuid not null unique references auth.users (id) on delete cascade,
  ticket     bigint references public.messages (id) on delete set null,
  doc        jsonb not null check (octet_length(doc::text) < 2000000),
  created_at timestamptz not null default now()
);
create index if not exists snapshots_ticket on public.snapshots (ticket);
alter table public.snapshots enable row level security;
revoke all on public.snapshots from public, anon, authenticated;
grant select, delete on public.snapshots to service_role;

-- Who can share. Until the DPIA addendum is signed: only the accounts in stats_exclude (Moritz). To launch: replace the body with  select true
create or replace function public.snapshots_open() returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.stats_exclude x where x.user_id = auth.uid()) $$;
revoke all on function public.snapshots_open() from public, anon, authenticated;

create or replace function public.my_snapshot() returns json language sql stable security definer set search_path = '' as $$
  select json_build_object('on', auth.uid() is not null and public.snapshots_open() and now() < '2027-08-31',
                           'at', (select s.created_at from public.snapshots s where s.user_id = auth.uid())) $$;

create or replace function public.share_snapshot(p_doc jsonb, p_ticket bigint default null) returns timestamptz language plpgsql security definer set search_path = '' as $$
declare me uuid := auth.uid(); d jsonb; st jsonb; made timestamptz;
begin
  if me is null then raise exception 'not signed in'; end if;
  if not public.snapshots_open() or now() >= '2027-08-31' then raise exception 'not open'; end if;
  if p_doc is null or jsonb_typeof(p_doc) <> 'object' or coalesce(jsonb_typeof(p_doc->'settings'), '') <> 'object' or octet_length(p_doc::text) > 2000000 then raise exception 'bad snapshot'; end if;
  if p_ticket is not null and not exists (select 1 from public.messages m where m.id = p_ticket and m.user_id = me) then raise exception 'not your ticket'; end if;
  select jsonb_object_agg(k, v) into st from jsonb_each(p_doc->'settings') as e(k, v) where k in ('unit','week','weekendStart','wkDays','papersFrom','mocks','leave','periods','overrides',
    'subjects','opts','booksV','exams','papers','aim','aimOn','aimBy','confScale','curve','mute','dropped','onboarded','startedOn');
  select jsonb_object_agg(k, v) into d from jsonb_each(p_doc) as e(k, v) where k in ('v','cards','pts','rh','log');
  delete from public.snapshots where user_id = me;
  insert into public.snapshots (user_id, ticket, doc) values (me, p_ticket, coalesce(d, '{}'::jsonb) || jsonb_build_object('settings', coalesce(st, '{}'::jsonb))) returning created_at into made;
  return made;
end $$;

create or replace function public.drop_snapshot() returns void language sql security definer set search_path = '' as $$
  delete from public.snapshots where user_id = auth.uid() $$;

revoke all on function public.my_snapshot(), public.share_snapshot(jsonb, bigint), public.drop_snapshot() from public, anon;
grant execute on function public.my_snapshot(), public.share_snapshot(jsonb, bigint), public.drop_snapshot() to authenticated;

select cron.schedule('snapshots-end', '5 0 * * *', $$delete from public.snapshots where now() >= '2027-08-31'$$);
