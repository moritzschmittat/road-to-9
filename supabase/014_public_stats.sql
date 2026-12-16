-- 014 · Totals for the soft-launch card on the homepage (16 Dec 2026; shows students studying in the last 14 days,
--       their subjects, and hours studied by everyone)
-- Returns totals only, never anything per person, and counts study up to yesterday, so the numbers
-- don't move while someone is studying. The 7-day figure is withheld until at least 5 students
-- studied in that week, so nobody can work out a friend's study time from it.
-- stats_exclude holds accounts left out of the count (admin and test accounts); filled by hand,
-- never in this file, so no email or id of anyone is in the repo.

create table if not exists public.stats_exclude (
  user_id uuid primary key references auth.users (id) on delete cascade
);
alter table public.stats_exclude enable row level security;
revoke all on public.stats_exclude from anon, authenticated;

create or replace function public.public_stats()
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  with p as (
    select pr.user_id, pr.doc
    from public.progress pr
    where coalesce((pr.doc->'settings'->>'onboarded')::boolean, false)
      and not exists (select 1 from public.stats_exclude x where x.user_id = pr.user_id)
  ),
  l as (
    select p.user_id, e->>'d' as d, coalesce((e->>'mins')::numeric, 0) as m
    from p, jsonb_array_elements(coalesce(p.doc->'log', '[]'::jsonb)) e
    where e->>'t' in ('learn', 'review', 'paper')
      and e->>'d' < to_char(current_date, 'YYYY-MM-DD')
  ),
  a as (   -- studying: at least one session in the last 14 days
    select distinct user_id from l where d >= to_char(current_date - 14, 'YYYY-MM-DD')
  ),
  w as (
    select * from l where d >= to_char(current_date - 7, 'YYYY-MM-DD')
  )
  select jsonb_build_object(
    'students', (select count(*) from p),
    'active',   (select count(*) from a),
    -- hours only once 3+ students have studied, so nobody can work out one person's total
    'hours',    case when (select count(distinct user_id) from l) >= 3
                     then (select round(coalesce(sum(m), 0) / 60) from l) end,
    'subjects', (select count(distinct s) from p join a using (user_id),
                   jsonb_array_elements_text(coalesce(p.doc->'settings'->'subjects', '[]'::jsonb)) s),
    'week_hours', case when (select count(distinct user_id) from w) >= 5
                       then (select round(coalesce(sum(m), 0) / 60) from w) end,
    'as_of',    to_char(current_date - 1, 'YYYY-MM-DD')
  );
$$;

revoke all on function public.public_stats() from public;
grant execute on function public.public_stats() to anon, authenticated;
