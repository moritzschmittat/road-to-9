// Road to 9 · email history (Google Apps Script, runs as Moritz). A project of its own, so the nightly backup never depends on it.
// Every hour it reads the emails to and from hello@roadto9.com in Gmail and hands in date, addresses, subject and text.
// The server keeps only those with a student who has an account. It can read Gmail, nothing else: it can't send or delete.
// Setup, once: run start and allow access. backup/emails-script.json is its appsscript.json.
const LOG_URL = 'https://aabzydfrevhufprmmjnq.supabase.co/functions/v1/maillog';
const PUBLIC_KEY = 'sb_publishable_U0bYmsiwR1jI5bGwYPbVUA_JmyayzZS'; // public key, safe to keep here
const US = 'hello@roadto9.com';

function start() {
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  sync_('after:2026/11/01');
  ScriptApp.newTrigger('hourly').timeBased().everyHours(1).create();
}
function hourly() { sync_('newer_than:3d'); }

// The plain text of an email (or its HTML without the tags), and the names of attached files
function text_(payload) {
  const plain = [], html = [], files = [];
  const read = p => { const d = p.body && p.body.data; return d ? Utilities.newBlob(typeof d === 'string' ? Utilities.base64DecodeWebSafe(d) : d).getDataAsString('UTF-8') : ''; };
  (function walk(p) {
    if (p.filename) files.push(p.filename);
    else if (p.mimeType === 'text/plain') plain.push(read(p));
    else if (p.mimeType === 'text/html') html.push(read(p));
    (p.parts || []).forEach(walk);
  })(payload);
  const t = plain.join('\n').trim() || html.join('\n').replace(/<(style|script|head)[\s\S]*?<\/\1>/gi, '').replace(/<br\s*\/?>|<\/(p|div|li|tr|h\d)>/gi, '\n').replace(/<[^>]+>/g, '')
    .replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&').replace(/\n{3,}/g, '\n\n').trim();
  return (t.slice(0, 19000) + (files.length ? '\n\nAttached: ' + files.join(', ') : '')).slice(0, 20000);
}

function sync_(when) {
  const items = []; let page;
  do {
    const r = Gmail.Users.Messages.list('me', { q: `{from:${US} to:${US}} -subject:"[Sent copy]" ${when}`, maxResults: 200, pageToken: page });
    (r.messages || []).forEach(m => {
      const x = Gmail.Users.Messages.get('me', m.id, { format: 'full' });
      if ((x.labelIds || []).indexOf('DRAFT') >= 0) return;
      const h = n => ((x.payload.headers || []).filter(y => y.name.toLowerCase() === n)[0] || {}).value || '';
      items.push({ id: x.id, thread: x.threadId, at: +x.internalDate, from: h('from'), to: h('to') + ',' + h('cc'), subject: h('subject'), text: text_(x.payload) });
    });
    page = r.nextPageToken;
  } while (page);
  for (let i = 0; i < Math.max(items.length, 1); i += 200) {
    const res = UrlFetchApp.fetch(LOG_URL, { method: 'post', contentType: 'application/json', muteHttpExceptions: true,
      headers: { 'x-google-identity': ScriptApp.getIdentityToken(), apikey: PUBLIC_KEY }, payload: JSON.stringify({ items: items.slice(i, i + 200) }) });
    if (res.getResponseCode() !== 200) throw new Error('Email history: ' + res.getResponseCode() + ' ' + res.getContentText().slice(0, 200));
    console.log(res.getContentText());
  }
}
