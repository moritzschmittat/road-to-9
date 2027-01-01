// Road to 9 · nightly backup (Supabase Edge Function "backup").
// Returns ONE encrypted file with everything needed to rebuild Road to 9: every planner, every account
// (email and dates, no passwords exist), every invite link, the study groups and students' messages. A Google Apps Script in Moritz's Drive
// fetches it each night. The file is unreadable without BACKUP_KEY, which only Moritz holds.
//
// File format (.r9b): "R9B1" | 16-byte salt | 12-byte IV | AES-256-GCM ciphertext of gzip(JSON)
// Key = PBKDF2-SHA256(BACKUP_KEY, salt, 210000 iterations). tools/backup_decrypt.py opens it.
import { createClient } from "npm:@supabase/supabase-js@2.45.4";
import nodemailer from "npm:nodemailer@6.9.14";

const ITERATIONS = 210000;
const DAY = 864e5;
const KEEP_DAYS = 365;     // accounts unused for 12 months are deleted...
const WARN_DAYS = 14;      // ...after a warning email two weeks before
const MAX_DELETE = 20;     // safety: never more than this in one night; more means something is wrong, so nothing is deleted
const SITE = "https://roadto9.com/";
const APP = "https://roadto9.com/app/";
const NUDGE_AFTER = 2;     // days after finishing setup...
const NUDGE_WITHIN = 30;   // ...and not later than this: one "your first session is ready" email to anyone who hasn't studied yet
const MAX_NUDGE = 30;      // safety: at most this many a night
const NUDGE_FROM = "2026-12-20";   // only setups finished from this day on (the email started on 22 Dec 2026)

const SETUP_EMAIL = true;  // the "Finish setting up" email; text approved by Moritz on 1 Jan 2027. false switches it off

// Email goes out through Resend when RESEND_KEY is set (better delivery to school Outlook), else SiteGround as before.
function mailer() {
  const rk = Deno.env.get("RESEND_KEY");
  if (rk) return nodemailer.createTransport({ host: "smtp.resend.com", port: 465, secure: true, auth: { user: "resend", pass: rk } });
  const pass = Deno.env.get("SMTP_PASS");
  return pass ? nodemailer.createTransport({ host: Deno.env.get("SMTP_HOST") ?? "gukm1088.siteground.biz", port: 465, secure: true, auth: { user: "hello@roadto9.com", pass } }) : null;
}
// Sends the email, then a separate copy to hello@ so Moritz can see what went out, to whom and when (a Gmail filter files it).
// deno-lint-ignore no-explicit-any
async function sendWithCopy(mail: any, m: { from: string; to: string; subject: string; text: string; html?: string }, svc: any, userId: string) {
  await mail.sendMail(m);
  // the student's email history on the admin page: that it went out, when, its subject and text
  try { const { error } = await svc.from("mail_log").insert({ user_id: userId, dir: "out", kind: "auto", subject: m.subject, text: m.text }); if (error) throw error; } catch (e) { console.error("mail log failed", e); }
  const at = new Date().toLocaleString("en-GB", { timeZone: "Europe/London", dateStyle: "full", timeStyle: "short" });
  try {
    await mail.sendMail({ from: '"Road to 9 sent mail" <hello@roadto9.com>', to: "hello@roadto9.com", subject: `[Sent copy] ${m.subject}`,
      text: `Sent to: ${m.to}\nWhen: ${at} (UK)\n\n----------\n\n${m.text}` });
  } catch (e) { console.error("copy failed", e); }   // the student's email has gone; a missing copy changes nothing for them
}
const esc = (t: string) => t.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]!));

// Once, 2 days after finishing setup: if the student hasn't done a single session yet, one email saying the plan is ready.
// Never again after that, never to admins, nothing tracked (no pixels, no tracked links). Marked in app_metadata.first_nudge_at.
// deno-lint-ignore no-explicit-any
async function firstNudge(svc: any, users: any[], progress: any[]) {
  const mail = mailer(); if (!mail) return;
  const admins = (Deno.env.get("ADMIN_EMAILS") ?? "").toLowerCase().split(",").map((s) => s.trim()).filter(Boolean);
  const doc = new Map(progress.map((p: { user_id: string; doc: any }) => [p.user_id, p.doc]));
  const today = new Date().toLocaleDateString("en-CA", { timeZone: "Europe/London" });   // YYYY-MM-DD
  const age = (d: string) => Math.round((Date.parse(today) - Date.parse(d)) / DAY);
  let sent = 0;
  for (const u of users) {
    if (sent >= MAX_NUDGE) break;
    if (!u.email || admins.includes(u.email.toLowerCase()) || u.app_metadata?.first_nudge_at) continue;
    const d = doc.get(u.id); const st = d?.settings;
    if (!st?.onboarded || !st.startedOn) continue;
    if (st.startedOn < NUDGE_FROM) continue;
    const a = age(st.startedOn); if (a < NUDGE_AFTER || a > NUDGE_WITHIN) continue;
    if ((d.log ?? []).some((l: { t: string }) => ["learn", "review", "quick", "paper"].includes(l.t))) continue;   // already studying
    const name = String(st.name ?? "").trim().split(/\s+/)[0].slice(0, 30);
    try {
      await sendWithCopy(mail, {
        from: '"Road to 9" <hello@roadto9.com>', to: u.email,
        subject: "Your first Road to 9 session is ready",
        text: `Hi${name ? " " + name : ""},\n\nYou've set up Road to 9 and your plan is ready.\n\n` +
          `Open it and press Start: your first session is one topic, about 20 to 45 minutes. After that the plan works out what comes next.\n\n` +
          `Open my plan: ${APP}\n\nThis is the only email like this we'll send.\n` +
          `If it landed in junk, mark it as not junk, so your sign-in links reach you too.\n\nRoad to 9\nhello@roadto9.com`,
        html: `<div style="font-family:Arial,Helvetica,sans-serif;max-width:520px;margin:0 auto;padding:8px;color:#13202b;line-height:1.5">
  <h2 style="font-family:Georgia,'Times New Roman',serif;font-size:24px;margin:0 0 14px">Road to 9</h2>
  <p>Hi${name ? " " + esc(name) : ""},</p>
  <p>You've set up Road to 9 and your plan is ready.</p>
  <p>Open it and press Start: your first session is one topic, about 20 to 45 minutes. After that the plan works out what comes next.</p>
  <p style="margin:22px 0"><a href="${APP}" style="display:inline-block;background:#1f45d6;color:#ffffff;text-decoration:none;padding:12px 20px;border-radius:10px;font-weight:bold">Open my plan</a></p>
  <p style="font-size:13px;color:#566775">This is the only email like this we'll send. If it landed in junk, mark it as not junk, so your sign-in links reach you too.</p>
  <p style="font-size:12px;color:#566775;margin-top:22px">Road to 9 is run by Schmittat Ltd. Questions: hello@roadto9.com</p>
</div>`,
      }, svc, u.id);
      await svc.auth.admin.updateUserById(u.id, { app_metadata: { ...(u.app_metadata ?? {}), first_nudge_at: new Date().toISOString() } });
      sent++;
    } catch (e) { console.error("nudge: email failed", e); }
  }
  console.log(`nudge: sent ${sent}`);
}

// Once, when setup was started but not finished: 2 days after the student last used Road to 9, and within 30 days of joining.
// Never twice (app_metadata.setup_nudge_at, set before sending), never to admins, nothing tracked. SETUP_EMAIL switches it on.
// deno-lint-ignore no-explicit-any
export function setupDue(users: any[], progress: any[], seen: Map<string, string>, admins: string[], now: number) {
  const row = new Map(progress.map((p) => [p.user_id, p]));
  return users.filter((u) => {
    if (!u.email || !u.email_confirmed_at || admins.includes(u.email.toLowerCase()) || u.app_metadata?.setup_nudge_at) return false;
    const p = row.get(u.id); if (p?.doc?.settings?.onboarded) return false;
    const last = Math.max(...[u.email_confirmed_at, u.last_sign_in_at, p?.updated_at, seen.get(u.id)].filter(Boolean).map((d) => Date.parse(d as string)));
    return (now - last) / DAY >= NUDGE_AFTER && (now - Date.parse(u.email_confirmed_at)) / DAY <= NUDGE_WITHIN;
  }).map((u) => { const st = row.get(u.id)?.doc?.settings; return { u, name: String(st?.name ?? "").trim().split(/\s+/)[0].slice(0, 30), begun: (st?.subjects ?? []).length > 0 }; });
}
export function setupMail(name: string, begun: boolean) {
  const p1 = begun ? "You started setting up Road to 9 but didn't get to the end. Everything you entered is saved, so you can carry on where you stopped."
    : "You joined Road to 9 but haven't set it up yet. It starts with your subjects, then you say how confident you feel about each topic.";
  const p2 = "You don't have to rate every topic. Leave out any you're not sure about, and Road to 9 will ask you when they come up.";
  const p3 = "If something didn't work or didn't make sense, reply to this email and tell us.";
  const p4 = "We won't remind you about this again.", b = begun ? "Carry on with setup" : "Set up my plan";
  return { subject: "Finish setting up Road to 9",
    text: `Hi${name ? " " + name : ""},\n\n${p1}\n\n${p2}\n\n${b}: ${APP}\n\n${p3}\n\n${p4}\n\nRoad to 9\nhello@roadto9.com`,
    html: `<div style="font-family:Arial,Helvetica,sans-serif;max-width:520px;margin:0 auto;padding:8px;color:#13202b;line-height:1.5">
  <p>Hi${name ? " " + esc(name) : ""},</p><p>${p1}</p><p>${p2}</p>
  <p style="margin:22px 0"><a href="${APP}" style="display:inline-block;background:#1f45d6;color:#ffffff;text-decoration:none;padding:12px 20px;border-radius:10px;font-weight:bold">${b}</a></p>
  <p>${p3}</p><p>${p4}</p>
  <p style="font-size:12px;color:#566775;margin-top:22px">Road to 9 is run by Schmittat Ltd. Questions: hello@roadto9.com</p>
</div>` };
}
// deno-lint-ignore no-explicit-any
async function setupNudge(svc: any, users: any[], progress: any[]) {
  if (!SETUP_EMAIL) return;
  const mail = mailer(); if (!mail) return;
  const admins = (Deno.env.get("ADMIN_EMAILS") ?? "").toLowerCase().split(",").map((s) => s.trim()).filter(Boolean);
  const { data: pres, error: pe } = await svc.from("presence").select("user_id, seen_at"); if (pe) { console.error("setup email: no presence, nothing sent"); return; }
  const due = setupDue(users, progress, new Map((pres ?? []).map((p: { user_id: string; seen_at: string }) => [p.user_id, p.seen_at])), admins, Date.now());
  let sent = 0;
  for (const { u, name, begun } of due.slice(0, MAX_NUDGE)) {
    try {
      const { error } = await svc.auth.admin.updateUserById(u.id, { app_metadata: { ...(u.app_metadata ?? {}), setup_nudge_at: new Date().toISOString() } });
      if (error) throw error;
      await sendWithCopy(mail, { from: '"Road to 9" <hello@roadto9.com>', to: u.email, ...setupMail(name, begun) }, svc, u.id);
      sent++;
    } catch (e) { console.error("setup email: failed", e); }
  }
  console.log(`setup email: sent ${sent}`);
}

// After the nightly backup: warn, then delete, accounts nobody has used for 12 months.
// "Used" = the latest of: account created, last sign-in, last save of the planner, last time the app was open.
// Admin accounts are never touched. Deleting the login deletes the planner too (on delete cascade).
// The backup taken just before still holds them for 30 days, in case of a mistake.
// deno-lint-ignore no-explicit-any
async function tidy(svc: any, users: any[], progress: any[]) {
  const admins = (Deno.env.get("ADMIN_EMAILS") ?? "").toLowerCase().split(",").map((s) => s.trim()).filter(Boolean);
  const { data: pres } = await svc.from("presence").select("user_id, seen_at");
  const seen = new Map((pres ?? []).map((p: { user_id: string; seen_at: string }) => [p.user_id, p.seen_at]));
  const saved = new Map(progress.map((p: { user_id: string; updated_at: string }) => [p.user_id, p.updated_at]));
  const now = Date.now();
  const toWarn: typeof users = [], toDelete: typeof users = [];
  for (const u of users) {
    if (!u.email || admins.includes(u.email.toLowerCase())) continue;
    const last = Math.max(...[u.created_at, u.last_sign_in_at, saved.get(u.id), seen.get(u.id)].filter(Boolean).map((d) => Date.parse(d as string)));
    if (!Number.isFinite(last)) continue;
    const idle = (now - last) / DAY;
    const warned = u.app_metadata?.inactive_warned_at ? Date.parse(u.app_metadata.inactive_warned_at) : 0;
    const warnedSinceLastUse = warned > last;
    if (idle >= KEEP_DAYS && warnedSinceLastUse && (now - warned) / DAY >= WARN_DAYS) toDelete.push(u);
    else if (idle >= KEEP_DAYS - WARN_DAYS && !warnedSinceLastUse) toWarn.push(u);
  }
  if (toDelete.length > MAX_DELETE) { console.error(`tidy: ${toDelete.length} accounts due for deletion, more than ${MAX_DELETE}; nothing deleted`); return; }

  const mail = mailer();
  for (const u of toWarn) {
    if (!mail) break;   // no warning can go out, so nobody gets nearer to deletion
    const on = new Date(now + WARN_DAYS * DAY).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "Europe/London" });
    try {
      await sendWithCopy(mail, {
        from: '"Road to 9" <hello@roadto9.com>', to: u.email,
        subject: "Your Road to 9 account will be deleted on " + on,
        text: `Hello,\n\nYou haven't used Road to 9 for almost a year, so we'll delete your account and your planner on ${on}.\n\n` +
          `Want to keep it? Just sign in at ${APP} before then.\nWant a copy first? Sign in, then Settings → Download my data.\n\n` +
          `If you do nothing, everything is deleted for good.\n\nRoad to 9\nhello@roadto9.com`,
      }, svc, u.id);
      await svc.auth.admin.updateUserById(u.id, { app_metadata: { ...(u.app_metadata ?? {}), inactive_warned_at: new Date().toISOString() } });
    } catch (e) { console.error("tidy: warning email failed", e); }
  }
  for (const u of toDelete) {
    const { error } = await svc.auth.admin.deleteUser(u.id);
    if (error) console.error("tidy: delete failed", error.message);
  }
  console.log(`tidy: warned ${mail ? toWarn.length : 0}, deleted ${toDelete.length}`);
}

function masterKey() {
  try {
    const keys = Object.values(JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") ?? "{}"));
    if (keys.length) return keys[0] as string;
  } catch { /* fall back */ }
  return Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") ?? "";
}

// Compare without leaking timing.
function same(a: string, b: string) {
  const x = new TextEncoder().encode(a), y = new TextEncoder().encode(b);
  let d = x.length ^ y.length;
  for (let i = 0; i < Math.max(x.length, y.length); i++) d |= (x[i] ?? 0) ^ (y[i] ?? 0);
  return d === 0;
}

async function gzip(bytes: Uint8Array) {
  const stream = new Blob([bytes]).stream().pipeThrough(new CompressionStream("gzip"));
  return new Uint8Array(await new Response(stream).arrayBuffer());
}

Deno.serve(async (req) => {
  const token = Deno.env.get("BACKUP_TOKEN") ?? "";
  const pass = Deno.env.get("BACKUP_KEY") ?? "";
  if (token.length < 24 || pass.length < 24) return new Response("Backup secrets not set.", { status: 503 });
  if (req.method !== "POST" || !same(req.headers.get("x-backup-token") ?? "", token)) {
    return new Response("Not allowed.", { status: 403 });
  }

  const svc = createClient(Deno.env.get("SUPABASE_URL")!, masterKey(), { auth: { persistSession: false, autoRefreshToken: false } });

  const users = [];
  const raw = [];   // full records, for the inactive-account check after the backup
  for (let page = 1; ; page++) {
    const { data, error } = await svc.auth.admin.listUsers({ page, perPage: 1000 });
    if (error) return new Response("Users: " + error.message, { status: 500 });
    raw.push(...data.users);
    users.push(...data.users.map((u) => ({
      id: u.id, email: u.email, created_at: u.created_at, invited_at: u.invited_at ?? null,
      email_confirmed_at: u.email_confirmed_at ?? null, last_sign_in_at: u.last_sign_in_at ?? null,
      user_metadata: u.user_metadata ?? {},
    })));
    if (data.users.length < 1000) break;
  }
  const { data: progress, error: e1 } = await svc.from("progress").select("user_id, doc, updated_at");
  if (e1) return new Response("Progress: " + e1.message, { status: 500 });
  const { data: invites, error: e2 } = await svc.from("invites").select("*");
  if (e2) return new Response("Invites: " + e2.message, { status: 500 });
  const { data: groups, error: e3 } = await svc.from("groups").select("*");
  if (e3) return new Response("Groups: " + e3.message, { status: 500 });
  const { data: group_members, error: e4 } = await svc.from("group_members").select("*");
  if (e4) return new Response("Group members: " + e4.message, { status: 500 });
  const { data: messages, error: e5 } = await svc.from("messages").select("*");
  if (e5) return new Response("Messages: " + e5.message, { status: 500 });

  const plain = new TextEncoder().encode(JSON.stringify({
    app: "road-to-9", format: 1, made_at: new Date().toISOString(),
    counts: { users: users.length, progress: progress?.length ?? 0, invites: invites?.length ?? 0, groups: groups?.length ?? 0, messages: messages?.length ?? 0 },
    users, progress, invites, groups, group_members, messages,
  }));

  const salt = crypto.getRandomValues(new Uint8Array(16));
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const base = await crypto.subtle.importKey("raw", new TextEncoder().encode(pass), "PBKDF2", false, ["deriveKey"]);
  const key = await crypto.subtle.deriveKey({ name: "PBKDF2", hash: "SHA-256", salt, iterations: ITERATIONS },
    base, { name: "AES-GCM", length: 256 }, false, ["encrypt"]);
  const sealed = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, await gzip(plain)));

  const out = new Uint8Array(4 + 16 + 12 + sealed.length);
  out.set(new TextEncoder().encode("R9B1"), 0); out.set(salt, 4); out.set(iv, 20); out.set(sealed, 32);
  // The backup is safely made; now the 12-month clean-up (never stops the backup from being returned).
  try { await tidy(svc, raw, progress ?? []); } catch (e) { console.error("tidy failed", e); }
  try { await firstNudge(svc, raw, progress ?? []); } catch (e) { console.error("nudge failed", e); }
  try { await setupNudge(svc, raw, progress ?? []); } catch (e) { console.error("setup email failed", e); }
  return new Response(out, { headers: { "Content-Type": "application/octet-stream", "Cache-Control": "no-store" } });
});
