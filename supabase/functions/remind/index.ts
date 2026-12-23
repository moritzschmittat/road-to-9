// Road to 9 · study reminders (Supabase Edge Function "remind").
// GET                      the public key a browser needs to switch notifications on
// POST + x-cron-token      (pg_cron, every half hour) sends the reminders that are due
// POST + signed-in student one "Reminders are on" notification to the device they just switched on
// A reminder never says what the student studies: it can show on a locked screen.
import { createClient } from "npm:@supabase/supabase-js@2.45.4";

const enc = new TextEncoder();
const b64u = (b: Uint8Array) => btoa(String.fromCharCode(...b)).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const unb64u = (s: string) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
const cat = (...a: Uint8Array[]) => { const o = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let i = 0; for (const x of a) { o.set(x, i); i += x.length; } return o; };
const HOSTS = /^https:\/\/(fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|([a-z0-9-]+\.)*push\.apple\.com|([a-z0-9-]+\.)+notify\.windows\.com)\//;
const QUIET_DAYS = 14;   // no session for two weeks: the reminders stop by themselves until the student studies again

async function hkdf(salt: Uint8Array, ikm: Uint8Array, info: Uint8Array, len: number) {
  const k = await crypto.subtle.importKey("raw", ikm, "HKDF", false, ["deriveBits"]);
  return new Uint8Array(await crypto.subtle.deriveBits({ name: "HKDF", hash: "SHA-256", salt, info }, k, len * 8));
}
// The message, encrypted for one browser (RFC 8291, aes128gcm)
async function seal(text: string, p256dh: string, auth: string) {
  const ua = unb64u(p256dh);
  const uaKey = await crypto.subtle.importKey("raw", ua, { name: "ECDH", namedCurve: "P-256" }, false, []);
  const own = await crypto.subtle.generateKey({ name: "ECDH", namedCurve: "P-256" }, true, ["deriveBits"]) as CryptoKeyPair;
  const pub = new Uint8Array(await crypto.subtle.exportKey("raw", own.publicKey));
  const secret = new Uint8Array(await crypto.subtle.deriveBits({ name: "ECDH", public: uaKey }, own.privateKey, 256));
  const ikm = await hkdf(unb64u(auth), secret, cat(enc.encode("WebPush: info\0"), ua, pub), 32);
  const salt = crypto.getRandomValues(new Uint8Array(16));
  const key = await crypto.subtle.importKey("raw", await hkdf(salt, ikm, enc.encode("Content-Encoding: aes128gcm\0"), 16), "AES-GCM", false, ["encrypt"]);
  const iv = await hkdf(salt, ikm, enc.encode("Content-Encoding: nonce\0"), 12);
  const body = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, cat(enc.encode(text), new Uint8Array([2]))));
  return cat(salt, new Uint8Array([0, 0, 16, 0]), new Uint8Array([pub.length]), pub, body);
}
// Proof to the browser's notification service that this is Road to 9 (RFC 8292)
async function vapid(endpoint: string, pub: string, jwk: JsonWebKey) {
  const key = await crypto.subtle.importKey("jwk", jwk, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]);
  const part = (o: unknown) => b64u(enc.encode(JSON.stringify(o)));
  const head = part({ typ: "JWT", alg: "ES256" }) + "." + part({ aud: new URL(endpoint).origin, exp: Math.floor(Date.now() / 1000) + 6 * 3600, sub: "mailto:hello@roadto9.com" });
  const sig = new Uint8Array(await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, key, enc.encode(head)));
  return `vapid t=${head}.${b64u(sig)}, k=${pub}`;
}
// deno-lint-ignore no-explicit-any
async function push(svc: any, cfg: any, r: any, msg: { title: string; body: string }) {
  if (!HOSTS.test(r.endpoint)) return false;
  const res = await fetch(r.endpoint, { method: "POST", redirect: "error", signal: AbortSignal.timeout(8000),
    headers: { Authorization: await vapid(r.endpoint, cfg.vapid_public, cfg.vapid_jwk), "Content-Encoding": "aes128gcm", "Content-Type": "application/octet-stream", TTL: "7200", Urgency: "normal" },
    body: await seal(JSON.stringify(msg), r.p256dh, r.auth) });
  await res.body?.cancel();
  if (res.status === 404 || res.status === 410) await svc.from("reminders").delete().eq("id", r.id);   // switched off in the browser
  if (!res.ok) console.error("push refused", new URL(r.endpoint).host, res.status);
  return res.ok;
}

// Is there something to remind about? Same rules as the app's dayInfo(): not on a day off or a skipped day, not once
// something is done today, and not for students who haven't studied for two weeks.
// deno-lint-ignore no-explicit-any
function due(doc: any, today: string) {
  const s = doc?.settings; if (!s?.onboarded) return false;
  const log = (doc.log ?? []).filter((l: { t: string }) => ["learn", "review", "quick", "paper"].includes(l.t));
  // deno-lint-ignore no-explicit-any
  if (log.some((l: any) => l.d === today)) return false;
  // deno-lint-ignore no-explicit-any
  const last = log.reduce((m: string, l: any) => l.d > m ? l.d : m, s.startedOn ?? "");
  if (!last || (Date.parse(today) - Date.parse(last)) / 864e5 > QUIET_DAYS) return false;
  let target = +(s.week?.[new Date(today + "T12:00:00Z").getUTCDay()] ?? 0);
  // deno-lint-ignore no-explicit-any
  const p = (s.periods ?? []).find((x: any) => today >= x.from && today <= x.to); if (p) target = +p.target;
  if (s.mocks?.from && today >= s.mocks.from && today <= s.mocks.to) target = +s.mocks.target;
  if (s.overrides?.[today] != null) target = +s.overrides[today];
  return target > 0;
}

function masterKey() {
  try { const k = Object.values(JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") ?? "{}")); if (k.length) return k[0] as string; } catch { /* fall back */ }
  return Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") ?? "";
}
function same(a: string, b: string) {
  const x = enc.encode(a), y = enc.encode(b); let d = x.length ^ y.length;
  for (let i = 0; i < Math.max(x.length, y.length); i++) d |= (x[i] ?? 0) ^ (y[i] ?? 0);
  return d === 0;
}
const CORS = { "Access-Control-Allow-Origin": "https://roadto9.com", "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info", "Access-Control-Allow-Methods": "GET, POST, OPTIONS" };
const json = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...CORS, "Content-Type": "application/json", "Cache-Control": "no-store" } });

// deno-lint-ignore no-explicit-any
async function config(svc: any) {
  const read = async () => (await svc.from("remind_config").select("*").single()).data;
  let c = await read();
  if (c && !c.vapid_public) {   // first run: make the key pair here, so it is never seen anywhere else
    const k = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]) as CryptoKeyPair;
    await svc.from("remind_config").update({ vapid_public: b64u(new Uint8Array(await crypto.subtle.exportKey("raw", k.publicKey))), vapid_jwk: await crypto.subtle.exportKey("jwk", k.privateKey) }).is("vapid_public", null);
    c = await read();
  }
  return c;
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: CORS });
  const svc = createClient(Deno.env.get("SUPABASE_URL")!, masterKey(), { auth: { persistSession: false, autoRefreshToken: false } });
  const cfg = await config(svc);
  if (!cfg?.vapid_public) return json({ error: "Reminders aren't set up." }, 503);
  if (req.method === "GET") return json({ key: cfg.vapid_public });
  if (req.method !== "POST") return json({ error: "Not allowed." }, 405);

  const token = req.headers.get("x-cron-token");
  if (token != null) {
    if (!same(token, cfg.cron_token)) return json({ error: "Not allowed." }, 403);
    const [today, hm] = new Date().toLocaleString("sv-SE", { timeZone: "Europe/London" }).split(" ");
    const slot = Math.floor((+hm.slice(0, 2) * 60 + +hm.slice(3, 5)) / 30) * 30;
    const { data: rows, error } = await svc.from("reminders").select("*").lte("at_min", slot).gt("at_min", slot - 60).or(`sent_on.is.null,sent_on.lt.${today}`);
    if (error) return json({ error: error.message }, 500);
    let sent = 0;
    if (rows.length) {
      const { data: docs } = await svc.from("progress").select("user_id, doc").in("user_id", [...new Set(rows.map((r: { user_id: string }) => r.user_id))]);
      const doc = new Map((docs ?? []).map((d: { user_id: string; doc: unknown }) => [d.user_id, d.doc]));
      for (const r of rows) {
        if (!due(doc.get(r.user_id), today)) continue;
        try {
          await svc.from("reminders").update({ sent_on: today }).eq("id", r.id);   // marked first: never twice in a day
          if (await push(svc, cfg, r, { title: "Your plan for today is ready", body: "Open Road to 9 when it suits you." })) sent++;
        } catch (e) { console.error("reminder failed", String(e)); }
      }
    }
    return json({ due: rows.length, sent });
  }

  const jwt = (req.headers.get("authorization") ?? "").replace(/^Bearer /i, "");
  const { data: who } = await svc.auth.getUser(jwt);
  if (!who?.user) return json({ error: "Please sign in again." }, 401);
  const { endpoint } = await req.json().catch(() => ({}));
  const { data: r } = await svc.from("reminders").select("*").eq("user_id", who.user.id).eq("endpoint", String(endpoint ?? "")).maybeSingle();
  if (!r) return json({ error: "Reminders aren't on for this device." }, 404);
  if (r.hello_at && Date.now() - Date.parse(r.hello_at) < 60000) return json({ ok: true });
  await svc.from("reminders").update({ hello_at: new Date().toISOString() }).eq("id", r.id);
  const at = `${String(Math.floor(r.at_min / 60)).padStart(2, "0")}:${String(r.at_min % 60).padStart(2, "0")}`;
  try { return json({ ok: await push(svc, cfg, r, { title: "Reminders are on", body: `One a day at ${at}, only if you haven't studied yet.` }) }); }
  catch (e) { console.error("hello failed", String(e)); return json({ ok: false }); }
});
