-- The admin page's study time leaves out the accounts in stats_exclude too, like the website's figures do (1 Jan 2027).
-- Otherwise the same as in 005. create or replace keeps the grants: only the service role can call it.
create or replace function public.study_totals()
returns table (today_min bigint, week_min bigint, ever_min bigint, students bigint)
language sql stable security definer set search_path = ''
as $$
  with s as (
    select (e->>'d')::date as d, coalesce((e->>'mins')::int, 0) as m, p.user_id
    from public.progress p,
         jsonb_array_elements(case when jsonb_typeof(p.doc->'log') = 'array' then p.doc->'log' else '[]'::jsonb end) e
    where e ? 'at' and e->>'d' ~ '^\d{4}-\d{2}-\d{2}$' and coalesce(e->>'mins', '0') ~ '^\d{1,4}$'
      and not exists (select 1 from public.stats_exclude x where x.user_id = p.user_id)
  ), today as (select (now() at time zone 'Europe/London')::date as t)
  select coalesce(sum(m) filter (where d = today.t), 0),
         coalesce(sum(m) filter (where d > today.t - 7 and d <= today.t), 0),
         coalesce(sum(m), 0),
         count(distinct user_id)
  from s, today group by today.t
  union all select 0, 0, 0, 0 where not exists (select 1 from s)
$$;
-- the admin function reads the list, so the same accounts are left out of the student counts and cards
grant select on public.stats_exclude to service_role;
