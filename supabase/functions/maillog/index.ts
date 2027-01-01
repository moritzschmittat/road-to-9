// Road to 9 · email history (Supabase Edge Function "maillog").
// A Google Apps Script in Moritz's account (backup/emails-script.gs) hands in the emails to and from hello@roadto9.com every hour:
// date, direction, addresses, subject and text. Only emails with a student who has an account are kept.
// Who is calling: Google's signed identity token of the admin's own account, from one script only (mail_sync.aud). No shared key.
import { createClient } from "npm:@supabase/supabase-js@2.45.4";

function masterKey() {
  try { const k = Object.values(JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") ?? "{}")); if (k.length) return k[0] as string; } catch { /* fall back */ }
  return Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") ?? "";
}
const json = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } });
const US = "hello@roadto9.com";
const MAX = 500;

type Item = { id?: unknown; thread?: unknown; at?: unknown; from?: unknown; to?: unknown; subject?: unknown; text?: unknown };
// One row per student an email went to or came from
export function rowsFor(items: Item[], userOf: Map<string, string>) {
  const addr = (v: unknown) => String(v ?? "").toLowerCase().match(/[^\s<>",;:]+@[^\s<>",;:]+/g) ?? [];
  const rows = [];
  for (const i of items) {
    const id = String(i.id ?? ""), at = Number(i.at), from = addr(i.from), to = addr(i.to), subject = String(i.subject ?? "").replace(/\s+/g, " ").trim().slice(0, 300);
    if (!/^[\w-]{6,40}$/.test(id) || !Number.isFinite(at) || at <= 0 || subject.startsWith("[Sent copy]")) continue;   // those are logged when they're sent
    const thread = /^[\w-]{6,40}$/.test(String(i.thread ?? "")) ? String(i.thread) : null;
    const text = String(i.text ?? "").replace(/\r\n?/g, "\n").replace(/\u0000/g, "").trim().slice(0, 20000) || null;
    const out = from.includes(US), who = new Set((out ? to : to.includes(US) ? from : []).map((a) => userOf.get(a)).filter(Boolean) as string[]);
    for (const user_id of who) rows.push({ user_id, at: new Date(at).toISOString(), dir: out ? "out" : "in", kind: "mail", subject: subject || null, ref: who.size > 1 ? `${id}:${user_id}` : id, thread, text });
  }
  return rows;
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST." }, 405);
  const token = (req.headers.get("x-google-identity") ?? "").trim();
  if (!token || token.length > 4000) return json({ error: "Not allowed." }, 403);
  const g = await fetch("https://oauth2.googleapis.com/tokeninfo", { method: "POST", body: new URLSearchParams({ id_token: token }), signal: AbortSignal.timeout(8000) }).then((r) => r.ok ? r.json() : null).catch(() => null);
  const admins = (Deno.env.get("ADMIN_EMAILS") ?? "").toLowerCase().split(",").map((s) => s.trim()).filter(Boolean);
  if (!g || !["https://accounts.google.com", "accounts.google.com"].includes(g.iss) || String(g.email_verified) !== "true" || !g.aud ||
      !(Number(g.exp) * 1000 > Date.now()) || !admins.includes(String(g.email ?? "").toLowerCase())) return json({ error: "Not allowed." }, 403);

  const svc = createClient(Deno.env.get("SUPABASE_URL")!, masterKey(), { auth: { persistSession: false, autoRefreshToken: false } });
  const { data: cfg, error: ce } = await svc.from("mail_sync").select("aud").single();
  if (ce) return json({ error: ce.message }, 500);
  if (cfg.aud && cfg.aud !== g.aud) return json({ error: "Not allowed." }, 403);

  let body: { items?: Item[] };
  try { body = await req.json(); } catch { return json({ error: "Bad request." }, 400); }
  const items = Array.isArray(body.items) ? body.items : [];
  if (items.length > MAX) return json({ error: `At most ${MAX} at a time.` }, 400);

  const userOf = new Map<string, string>();
  for (let page = 1; ; page++) {
    const { data, error } = await svc.auth.admin.listUsers({ page, perPage: 1000 });
    if (error) return json({ error: error.message }, 500);
    for (const u of data.users) if (u.email && !admins.includes(u.email.toLowerCase())) userOf.set(u.email.toLowerCase(), u.id);
    if (data.users.length < 1000) break;
  }
  const rows = rowsFor(items, userOf);
  if (rows.length) {
    const { error } = await svc.from("mail_log").upsert(rows, { onConflict: "ref" });
    if (error) return json({ error: error.message }, 500);
  }
  await svc.from("mail_sync").update({ aud: g.aud, last_run: new Date().toISOString() }).eq("one", true);
  return json({ ok: true, read: items.length, students: rows.length });
});
