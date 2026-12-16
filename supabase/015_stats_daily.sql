-- 015 · One row of totals per day, to chart how Road to 9 grows (16 Dec 2026)
-- Totals only, never anything per person. Not readable by the app or the website; only Schmittat Ltd
-- (service role / SQL editor) sees it. A job saves yesterday's row each night at 00:10 UTC.
-- 1 to 15 Dec 2026 were rebuilt from sign-up dates and the dated study log (rebuilt = true):
-- those can't include accounts deleted before then, and "students" there uses today's setup status.

create table if not exists public.stats_daily (
  day         date primary key,
  signups     int not null,      -- accounts that existed by the end of the day
  students    int not null,      -- of those, ones that finished setup
  active      int not null,      -- students with a session in the 14 days up to and including the day
  studied_day int not null,      -- students with a session on the day
  hours_day   numeric not null,  -- hours studied on the day
  hours_total numeric not null,  -- hours studied up to and including the day
  subjects    int not null,      -- subjects taken by the active students
  rebuilt     boolean not null default false,
  made_at     timestamptz not null default now()
);
alter table public.stats_daily enable row level security;
revoke all on public.stats_daily from anon, authenticated;

create or replace function public.snapshot_stats(p_day date, p_rebuilt boolean default false)
returns void
language sql
security definer
set search_path = ''
as $$
  with u as (
    select au.id from auth.users au
    where au.created_at < (p_day + 1)::timestamptz
      and not exists (select 1 from public.stats_exclude x where x.user_id = au.id)
  ),
  p as (
    select pr.user_id, pr.doc from public.progress pr join u on u.id = pr.user_id
    where coalesce((pr.doc->'settings'->>'onboarded')::boolean, false)
  ),
  l as (
    select p.user_id, e->>'d' as d, coalesce((e->>'mins')::numeric, 0) as m
    from p, jsonb_array_elements(coalesce(p.doc->'log', '[]'::jsonb)) e
    where e->>'t' in ('learn', 'review', 'paper') and e->>'d' <= to_char(p_day, 'YYYY-MM-DD')
  ),
  a as (select distinct user_id from l where d >= to_char(p_day - 13, 'YYYY-MM-DD'))
  insert into public.stats_daily (day, signups, students, active, studied_day, hours_day, hours_total, subjects, rebuilt, made_at)
  values (
    p_day,
    (select count(*) from u),
    (select count(*) from p),
    (select count(*) from a),
    (select count(distinct user_id) from l where d = to_char(p_day, 'YYYY-MM-DD')),
    (select round(coalesce(sum(m), 0) / 60, 1) from l where d = to_char(p_day, 'YYYY-MM-DD')),
    (select round(coalesce(sum(m), 0) / 60, 1) from l),
    (select count(distinct s) from p join a using (user_id),
       jsonb_array_elements_text(coalesce(p.doc->'settings'->'subjects', '[]'::jsonb)) s),
    p_rebuilt, now()
  )
  on conflict (day) do update set
    signups = excluded.signups, students = excluded.students, active = excluded.active,
    studied_day = excluded.studied_day, hours_day = excluded.hours_day, hours_total = excluded.hours_total,
    subjects = excluded.subjects, rebuilt = excluded.rebuilt, made_at = excluded.made_at;
$$;
revoke all on function public.snapshot_stats(date, boolean) from public, anon, authenticated;

-- nightly at 00:10 UTC: save yesterday
create extension if not exists pg_cron;
select cron.schedule('stats-daily', '10 0 * * *', $$select public.snapshot_stats(current_date - 1)$$);

-- rebuild the days from 1 Dec 2026 (run once, 16 Dec 2026)
select public.snapshot_stats(d::date, true)
from generate_series('2026-12-01'::date, current_date - 1, interval '1 day') d;

-- For the growth chart in the homepage soft-launch card: students studying per day from 1 Dec 2026, and hours
-- studied in total only on days when at least 10 students were studying (with fewer, a daily hours line would show
-- how long one person studied). Counts and totals only.
create or replace function public.public_growth()
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'd', to_char(day, 'YYYY-MM-DD'),
           'active', active,
           'hours', case when active >= 10 then round(hours_total) end
         ) order by day), '[]'::jsonb)
  from public.stats_daily
  where day >= '2026-12-01' and day < current_date;
$$;
revoke all on function public.public_growth() from public;
grant execute on function public.public_growth() to anon, authenticated;
