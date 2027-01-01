# Road to 9

*We do the planning, you do the learning.*

A GCSE revision planner: it tells you what to study next, for how long, and brings topics back
just before you'd forget them. Invite only. See `SPEC.md` for every decision and `SETUP.md` for
the one-off setup.

## Files

| Path | What it is |
|---|---|
| `src/app.html` | The app's source (HTML, CSS, JavaScript in one file). Edit this. |
| `app/index.html` | The built app at roadto9.com/app/. Don't edit by hand. |
| `src/pages/` | Text of How it works, What's new, Privacy and Terms. Edit these. What's new is also shown inside the app. |
| `tools/build_site.py` | The other website pages: homepage, Features, Questions, For parents, and one page per subject. |
| `tools/build.py` | Builds all of it: the app and every website page. |
| `data/curriculum.json` | Spec points for each subject, grouped into topics. No personal data. |
| `config.json` | Public Supabase settings (project URL + publishable key). |
| `img/`, `img/a/` | Website pictures and homepage animations, recorded from the real app with `tools/shots/` (see SPEC.md). |
| `admin.html` | Admin page: numbers, active and passive students, their emails, invites, messages, errors. |
| `supabase/0…sql` | The database, in order. Each change is a new file. |
| `supabase/functions/` | Server functions: `admin` (admin page), `backup` (nightly backup and the automatic emails), `invite` (invite links), `maillog` (emails to and from hello@), `message` (messages from the app), `remind` (the daily reminder). |
| `supabase/email/` | The sign-in and invite emails, pasted into Supabase. |
| `backup/apps-script.gs` | Google script: nightly encrypted backup into Drive, kept 30 days. Open one with `tools/backup_decrypt.py`; rebuild from one with RESTORE.md. |
| `backup/emails-script.gs` | Google script of its own: reads hello@roadto9.com mail in Gmail every hour for the admin page. |

## Making a change

```
python3 tools/build.py
git add -A && git commit -m "…" && git push
```

GitHub Pages publishes `main` within about a minute.

## Safety rules for this repository

- Never commit the Supabase **service_role** / **secret** key. `tools/build.py` refuses to build with one.
- Never commit anyone's progress or export files.
