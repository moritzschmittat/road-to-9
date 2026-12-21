-- 016 · Homepage figures as a small public table instead of functions (21 Dec 2026)
-- Replaces public_stats() and public_growth() (014, 015), which let anyone run a SECURITY DEFINER function over
-- everyone's planners. Now the nightly job writes one row per day with only the figures the homepage may show, the
-- privacy floors already applied, and the website just reads that table. Nothing per person is in it.
--   active      students with a session in the 14 days up to the day
--   subjects    subjects those students take
--   hours       hours studied together up to the day. Exact once 10+ students are studying (hours_exact);
--               before that rounded down to a multiple of 10, so day-to-day changes can't show what one student
--               did; and nothing until 3 students have ever studied.
--   week_hours  hours in the 7 days up to the day, only when 5+ students studied in them

create table if not exists public.site_stats (
  day         date primary key,
  active      int not null,
  subjects    int not null,
  hours       int,
  hours_exact boolean not null default false,
  week_hours  int
);
alter table public.site_stats enable row level security;
revoke all on public.site_stats from anon, authenticated;
grant select on public.site_stats to anon, authenticated;
drop policy if exists "anyone can read the homepage figures" on public.site_stats;
create policy "anyone can read the homepage figures" on public.site_stats for select to anon, authenticated using (true);

create or replace function public.site_snapshot(p_day date)
returns void
language sql
security definer
set search_path = ''
as $$
  with p as (
    select pr.user_id, pr.doc from public.progress pr
    where coalesce((pr.doc->'settings'->>'onboarded')::boolean, false)
      and not exists (select 1 from public.stats_exclude x where x.user_id = pr.user_id)
  ),
  l as (
    select p.user_id, e->>'d' as d, coalesce((e->>'mins')::numeric, 0) as m
    from p, jsonb_array_elements(coalesce(p.doc->'log', '[]'::jsonb)) e
    where e->>'t' in ('learn', 'review', 'paper') and e->>'d' <= to_char(p_day, 'YYYY-MM-DD')
  ),
  a as (select distinct user_id from l where d >= to_char(p_day - 13, 'YYYY-MM-DD')),
  w as (select * from l where d >= to_char(p_day - 6, 'YYYY-MM-DD')),
  n as (
    select (select count(*) from a) as active,
           (select count(distinct user_id) from l) as ever,
           (select coalesce(sum(m), 0) / 60 from l) as hrs,
           (select count(distinct user_id) from w) as week_n,
           (select coalesce(sum(m), 0) / 60 from w) as week_hrs
  )
  insert into public.site_stats (day, active, subjects, hours, hours_exact, week_hours)
  select p_day, n.active,
         (select count(distinct s) from p join a using (user_id),
            jsonb_array_elements_text(coalesce(p.doc->'settings'->'subjects', '[]'::jsonb)) s),
         case when n.active >= 10 then round(n.hrs)::int
              when n.ever >= 3 then (floor(n.hrs / 10) * 10)::int end,
         n.active >= 10,
         case when n.week_n >= 5 then round(n.week_hrs)::int end
  from n
  on conflict (day) do update set active = excluded.active, subjects = excluded.subjects, hours = excluded.hours,
    hours_exact = excluded.hours_exact, week_hours = excluded.week_hours;
$$;
revoke all on function public.site_snapshot(date) from public, anon, authenticated;

-- the nightly job now saves both tables
select cron.unschedule('stats-daily');
select cron.schedule('stats-daily', '10 0 * * *', $$select public.snapshot_stats(current_date - 1); select public.site_snapshot(current_date - 1)$$);

-- fill the days since 1 Dec 2026 (run once, 21 Dec 2026)
select public.site_snapshot(d::date) from generate_series('2026-12-01'::date, current_date - 1, interval '1 day') d;

-- the old functions go
drop function if exists public.public_stats();
drop function if exists public.public_growth();
