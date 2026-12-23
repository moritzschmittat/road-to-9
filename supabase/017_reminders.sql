-- 017 · Optional study reminders (web notifications), 23 Dec 2026
-- Off until a student switches them on, on that device, and picks a time. One row per device: the address the browser's
-- maker (Apple, Google, Mozilla, Microsoft) gives out for notifications, its two public keys, and the time (UK).
-- Nobody can read the table from the browser; the app goes through the three functions below, which only touch
-- the caller's own rows. The edge function "remind" sends them; pg_cron calls it every half hour in the daytime.

create extension if not exists pg_net;

create table if not exists public.reminders (
  id         uuid primary key default gen_random_uuid(),
  user_id    uuid not null references auth.users (id) on delete cascade,
  endpoint   text not null unique,
  p256dh     text not null check (length(p256dh) between 80 and 100),
  auth       text not null check (length(auth) between 16 and 40),
  at_min     int  not null check (at_min between 420 and 1260 and at_min % 30 = 0),   -- 07:00 to 21:00, UK time
  sent_on    date,
  hello_at   timestamptz,
  created_at timestamptz not null default now(),
  -- only the browsers' own notification services, so the sender can never be pointed at another address
  constraint reminders_endpoint_ok check (length(endpoint) < 1000 and
    endpoint ~ '^https://(fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|([a-z0-9-]+\.)*push\.apple\.com|([a-z0-9-]+\.)+notify\.windows\.com)/')
);
create index if not exists reminders_user on public.reminders (user_id);
alter table public.reminders enable row level security;
revoke all on public.reminders from public, anon, authenticated;
grant select, update, delete on public.reminders to service_role;

-- the sender's own keys: made on the server, never leave it (the edge function makes the key pair on its first run)
create table if not exists public.remind_config (
  one         boolean primary key default true check (one),
  cron_token  text not null,
  vapid_public text,
  vapid_jwk   jsonb
);
alter table public.remind_config enable row level security;
revoke all on public.remind_config from public, anon, authenticated;
grant select, update on public.remind_config to service_role;
insert into public.remind_config (cron_token) values (encode(extensions.gen_random_bytes(32), 'hex')) on conflict do nothing;

create or replace function public.save_reminder(p_endpoint text, p_p256dh text, p_auth text, p_at int)
returns void language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  delete from public.reminders where endpoint = p_endpoint and user_id <> auth.uid();   -- same device, another account before
  insert into public.reminders (user_id, endpoint, p256dh, auth, at_min) values (auth.uid(), p_endpoint, p_p256dh, p_auth, p_at)
    on conflict (endpoint) do update set p256dh = excluded.p256dh, auth = excluded.auth, at_min = excluded.at_min;
  delete from public.reminders where user_id = auth.uid() and id not in
    (select id from public.reminders where user_id = auth.uid() order by created_at desc limit 5);   -- at most 5 devices
end $$;
create or replace function public.my_reminder(p_endpoint text)
returns int language sql stable security definer set search_path = '' as
$$ select at_min from public.reminders where endpoint = p_endpoint and user_id = auth.uid() $$;
create or replace function public.drop_reminder(p_endpoint text)
returns void language sql security definer set search_path = '' as
$$ delete from public.reminders where endpoint = p_endpoint and user_id = auth.uid() $$;
revoke all on function public.save_reminder(text, text, text, int), public.my_reminder(text), public.drop_reminder(text) from public, anon;
grant execute on function public.save_reminder(text, text, text, int), public.my_reminder(text), public.drop_reminder(text) to authenticated;

-- every half hour from 06:00 to 21:30 UTC (covers 07:00 to 21:00 UK time in summer and winter)
select cron.schedule('remind', '0,30 6-21 * * *', $$
  select net.http_post(url := 'https://aabzydfrevhufprmmjnq.supabase.co/functions/v1/remind',
    headers := jsonb_build_object('Content-Type', 'application/json', 'x-cron-token', (select cron_token from public.remind_config)),
    body := '{}'::jsonb, timeout_milliseconds := 30000) $$);
