# Road to 9 — project spec

*We do the planning, you do the learning.*

A revision planner for GCSE students. It holds no teaching content. It decides what to study next,
for how long, and when to come back to a topic before it is forgotten. Started as a personal planner (Nov 2026); this repository is the standalone, invite-only version.

Owner and operator: Moritz Schmittat (adult). Users: students aged 14 to 18, invited individually.

---

## 1. Architecture

| Part | What it does |
|---|---|
| `index.html` | The whole app: one static page (HTML, CSS, plain JavaScript, no framework). The planning engine runs in the browser. |
| Supabase Auth | Sign-in by email link. Invite only; open sign-up is switched off. |
| Supabase table `progress` | One row per user: their whole planner state as JSON. Row-level security: each user can only read and write their own row. |
| Supabase Realtime | Pushes changes to the user's other open devices. Later: "who's studying" presence for study groups. |
| GitHub Pages | Serves the site from this repository at roadto9.com. Every push to `main` goes live within about a minute. |
| Domain | roadto9.com. roadto9.uk and roadto9.co.uk (bought 30 Dec 2026, SiteGround) should forward to it. roadtonine.com does not redirect: it shows a Bluehost page (checked 30 Dec 2026, registered 2012). DNS at the registrar points to GitHub Pages. |

No server code of our own. The only key in the page is Supabase's public **anon** key, which is
safe to publish because the database rules decide what it can do. The **service_role** key is never
used in this project and never committed.

The page also keeps a local copy of the state in the browser so it works offline; changes sync when
the connection is back. Every change carries a timestamp per item so two devices merge cleanly
(newest change per item wins).

## 2. The planning engine (unchanged from the original version)

Nothing is stored as a schedule. The plan is recalculated from the user's state on every action.

State per topic chunk: rating (5 levels), stage (unrated, not taught yet, off, to revise,
revise again, in refreshers), refresher step, next due date. Plus settings, session log, journal,
to-dos, rating history.

**Rules**

- Every topic gets one revise session first: 20 min if rated strong or very strong, else 45 min.
  Weakest topics first.
- After revising, rated:
  - very strong: 2 × 5 min refreshers, spread evenly until the subject's first exam
  - strong: 3 × 5 min refreshers, spread evenly until the exam
  - OK: refreshers of 10, 10, 5, 5, 5 min at +1 day, +3 days, +1 week, +2 weeks, +1 month
  - weak or very weak: revise again (30 min) next day
- At a refresher: green moves on; OK repeats the step (strong topics switch to the normal track);
  weak, or OK twice in a row, goes back to revise again.
- Refreshers due long after a mock or exam are pulled forward to just before it.
- Daily time comes from settings (minutes per weekday, holidays, days off, mock week, study leave).
- Overdue refreshers first, then revise sessions by subject balance (least recent time relative to
  what's left), exam closeness (boost in the 4 weeks before a subject's first exam), weakest first.
- Refreshers and revise sessions are interleaved; which comes first alternates.
- Past papers from 20 March.
- The week calendar is a forecast: it simulates the coming days assuming an OK rating each time.

**Two progress measures**

- Confidence: average over every spec point, not rated = 0%. Even (default since 30 Dec 2026, for everyone): very weak 0%, weak 25%, OK 50%,
  strong 75%, very strong 100%. Strict (Settings, "How confidence is counted", `S.settings.confScale`): 6.25%, 12.5%, 25%, 50%, 100%.
  Custom (30 Dec 2026, asked for by students; mockup page "Your own curve"): `S.settings.curve` = [very weak, weak, OK, strong], whole numbers 0 to 100, never falling
  (neighbours move along); very strong is always 100. Set by dragging dots, −/+ in steps of 5, arrow keys, or the Shape slider, which bends the curve from wherever red is.
  Past days: `S.hist` keeps the points per level per subject as `c_<id>` from 30 Dec 2026, so any curve is exact from then on; older days are rebuilt from the sessions (`pastVal`).
  It only changes percentages, never the plan. `S.hist` keeps both per day (strict under the id, even under `e_<id>`); older days are
  worked out from the sessions (`pastVal`). The "rate more strictly" hint next to a mock mark always uses strict.
- Learning done: time behind you ÷ total time, where a topic from scratch costs 140 min with this
  plan. Unrated and "off" topics are left out.

## 3. Privacy and safety (decided)

The guiding rule: **as safe and honest as we possibly can.**

- Invite only. The admin invites students from the admin page (no parental check: parental consent
  isn't required at 13+; every student confirms a parent or carer knows if they're under 18). Every student has 3 one-use invite links to share themselves (see 3e). No public sign-up,
  no user directory, no search.
- We store: email address (for sign-in), display name chosen by the user, and their planner data.
  Nothing else. No analytics, no ads, no tracking, no third-party scripts beyond the Supabase client.
- No parent view inside the app. It is the students' space.
- The privacy note says plainly: *"The site owner can access stored data for maintenance only and
  does not look at individual accounts."*
- "Delete my account" first emails a confirmation link (the server refuses unless the student signed in
  with an emailed link in the last 15 minutes), then deletes the account and every piece of data.
- Moritz's own account is in no figure on the admin page and has no card (1 Jan 2027): `stats_exclude` counts for the students (`excluded` in `list`) and the study time (migration 018).
- **Emails to students (Moritz, 1 Jan 2027):** at most 2 or 3 onboarding emails per student (today two: "Finish setting up" and "Your first session is ready", once each), then only replies
  to a ticket or an email. Sign-in links, invites and the warning before an unused account is deleted stay. Every email is signed "Team Road to 9". No archive of emails.
- The intro card on Groups (only shown without a group) closes for good with × (`settings.hide.groups`); what is and isn't shared stays explained behind the question mark at "What my groups see". Test: `gint.js`.
- **Tickets** on the admin page: what students send with "Report a problem" (bottom of the app, `bindProblem`) or the missing-subject box. Table `messages`, function `message`; open or done.
  Reply opens Gmail with address, subject, greeting and signature filled in; send it from hello@roadto9.com. Students' cards have no "Write an email". Tests: `adm.js`, `prob.js`.
- Study totals (today, last 7 days, ever; all students together, never per student) via `study_totals()`,
  shown on the admin page; may be used in marketing.
- Export and import buttons stay, so users always have their own copy.

## 3a. Terms and business (decided)

- We are not responsible for students' exam results. `terms.html` says so in plain English: a
  planning tool, not teaching or advice; no guarantee of any grade; check dates and specs with school
  and exam board; not affiliated with any exam board; liability excluded as far as the law allows.
- Free for GCSE 2027. Moritz reserves the right to introduce paid plans for GCSE 2028; users are told
  in advance and nobody is charged without actively choosing to pay.
- Invitation only, on purpose: exclusivity helps it spread through word of mouth.
- Operator and data controller: **Schmittat Ltd** (company no. 09452378, VAT GB 976 4772 61), so it is
  covered by the company's insurance and costs go through the company. Company details appear in the
  footer, terms and privacy note (UK trading disclosure rules).
- Pricing idea for GCSE 2028: a **one-off purchase**, about £10 + VAT (£12 shown to customers, as consumer
  prices must include VAT), covering one student until the end of their GCSE exams. No subscription.
  Bought by a parent. Terms to be signed off by a solicitor before any charging starts.

## 3b. Subjects for all of the UK (direction)

- Goal: all GCSE subjects in England, Wales and Northern Ireland, plus Scotland's National 5s.
  Different grading per nation (9–1; A*–G; A*–G with C*; National 5 A–D).
- Order: England (GCSE + IGCSE) first via a specification catalogue, "build your own topic list" for any
  spec, and ready-made topic lists by demand. Other nations later.
- Store topic headings in our own words and link to the official spec rather than copying spec text
  (exam board copyright), especially before charging.

## 3c. Onboarding (built)

After the first sign-in (accepting the invite), a new student goes through four steps before the app
opens; the menu is hidden until they finish, and progress is saved after every tap so they can stop
and carry on later, on any device:

1. **You**: what Road to 9 does in three lines; optional first name; a required tick: "I agree to the
   Terms of use and have read the Privacy note. If I'm under 18, a parent or carer knows I'm using Road
   to 9." The version and time are saved (`settings.terms`). Raising `TERMS_V` in the app asks everyone
   to agree again before they carry on. Also "Already have a progress
   file?" to import one and skip the rest (used to move the first student's data across).
2. **Subjects**: tick the subjects you take (at least one).
3. **Rate topics**: one page per subject, showing every spec point. Each spec point can be rated on
   its own (red to green, as in Casper's planner); the topic's rating follows from its points. Every topic gets one of: very strong, strong, OK, weak,
   very weak (with a plain-English description of each), "not taught yet" or "not on my course".
   A whole section can be marked "not taught yet" at once. Unrated topics are allowed but flagged.
4. **Study time**: minutes on a school day and on a weekend day. Everything else is in Settings.

Then straight to Today with the first session ready.

## 3d. Admin page (built)

**Layout since 1 Jan 2027 (version A):** one row of numbers, then cards for **Active** students (opened Road to 9 today or in the 6 days before, from
`presence`), then quieter cards for **Passive** ones with the reason (last opened, setup not finished, invite not opened). Write an email and Remove are in
the "..." menu of a card; Remove asks first. Messages, errors and invite links are folded below. Same server function and the same data as before.
The homepage's "students studying" is another figure: a finished session in the last 14 days. Test: `adm.js` (made-up server).

`admin.html` at roadto9.com/admin.html. The admin signs in with an email link like a student. All admin
actions go through the Supabase Edge Function `admin` (`supabase/functions/admin`), which holds the
master key on Supabase's side and only acts for emails listed in the function secret `ADMIN_EMAILS`.
No password or key is in the page. Actions: invite, resend invite, remove (deletes account and planner data),
list. The list shows account details only: email, first name, invited (and by whom), last sign-in, last
saved, setup finished. Never ratings, sessions, journals or to-dos.

## 3e. Friend invites (built)

- Minimum age 13 (terms; "I'm 13 or over" on the invite page and in the first-sign-in tick).
- Every student has 3 one-use invite links (Settings → Invite friends), made the first time they open
  Settings. Admins can make more. Links look like `roadto9.com/?join=ABCDE-FGHJK` (50-bit random codes).
- The student passes a link on themselves. No pre-written message, no reward. Road to 9 never emails a
  friend on a student's say-so and never stores a friend's address before the friend gives it. Reason:
  ICO guidance on "refer a friend" email (PECR) — the organisation that sends or instigates the email
  needs the friend's consent and is advised not to ask for friends' details.
- The friend opens the link, sees the inviter's first name, types their own email, confirms 13+, and
  gets the invite email they asked for. The link is used up (reserved first, released if sending fails).
- Server function `invite` (actions: peek, claim, status, more) and the `invites` table (code, inviter,
  invitee, used_at). Students can't read the table directly; only the function can.
- The admin page shows who joined through whose link and how many links each student has used.
- Parental consent is not legally required at 13+ under the contract basis; every student still
  confirms a parent or carer knows (under 18). Admin invites have no parental check either. See the DPIA.

## 3f. Backups (built)

- Supabase Pro: one daily database backup, 7 days kept, restore in the dashboard only.
- Our own: every night at 3am a Google Apps Script in Moritz's Drive calls the `backup` function
  (secret header BACKUP_TOKEN) and saves `road-to-9-YYYY-MM-DD.r9b` in "Road to 9 backups"; 30 days kept.
- The file is AES-256-GCM encrypted (key from BACKUP_KEY via PBKDF2), so Google and anyone with Drive
  access see nothing. Contents: users (email, dates, metadata), every planner row, every invite.
- Open with `tools/backup_decrypt.py`. Keys live in Moritz's password manager and in Supabase secrets.

## 3g. Messages to Road to 9 (built)

- "Missing a subject or exam board?" box in onboarding (subjects step) and Settings → Your subjects.
- Server function `message` (signed-in students only, 5 a day) saves to the `messages` table and, if the
  secret SMTP_PASS is set, emails hello@roadto9.com via SiteGround with the student's address as reply-to.
- The admin page lists them as tickets with Reply, Done and Reopen.

## 3h. Soft-launch totals on the homepage (built 16 Dec 2026)

- Card under the hero: "Road to 9 opened to invited students in November 2026", then students signed up,
  "students studying" (a session in the last 14 days), "hours studied together" (everyone, all time) and the
  number of subjects those students take. Filled in the browser from `public_stats()` (migration 014), callable without signing in.
- Totals only. Study counted up to yesterday, so the numbers don't move while someone studies. "Hours in the last
  7 days" appears only once at least 5 students studied that week (friends never see each other's study time).
- Hours only once at least 3 students have studied (nobody can work out one person's total).
- Students = finished setup, minus accounts in `stats_exclude` (Moritz's admin account; add test accounts there
  by hand, never in the repo). No response or an error: only the sentence shows.

## 3i. Daily totals for a growth chart (built 16 Dec 2026)

- `stats_daily` (migration 015): one row per day with accounts, students (finished setup), studying (a session in the
  last 14 days), students who studied that day, hours that day, hours in total, subjects of the studying students.
  Totals only. The website reads it through `public_growth()`: students studying per day from 1 Dec 2026, drawn as a
  chart in the soft-launch card by `launch.js`, and hours studied in total only for days with 10+ students studying
  (an "Hours" tab appears once there are two such days). With fewer, a daily hours line would show how long one
  person studied.
- pg_cron job `stats-daily` saves yesterday at 00:10 UTC. 1 to 15 Dec 2026 were rebuilt from sign-up dates and the
  study log (`rebuilt = true`). Admin accounts in `stats_exclude` are left out.
- Not in the nightly backup; the history can't be rebuilt for accounts deleted later, so it's only as complete as
  the rows saved each night.

## 3s. Phone: home screen, code sign-in, reminders (23 Dec 2026)

- manifest display is standalone: iPhones only allow web notifications from a home screen app. That app has its own storage and
  email links open in Safari, so when it runs standalone the sign-in screen takes the emailed code or the pasted link (codeForm;
  also unwraps Outlook safe links). The Supabase "Magic link" template must contain {{ .Token }} (supabase/email/magic-link.html).
- End of setup (phones only) and Settings show how to add the icon (homeScreenSteps; Android's own install window when offered).
- Reminders: one a day at a chosen time (07:00 to 21:00 UK), per device, off by default, text never says what is studied; skipped on days off,
  skipped days and once something is done today; stop after two weeks without a session. Migration 017, function remind, app/sw.js.
  Live since 23 Dec 2026 (REMIND_READY).
- Automatic emails (not sign-in links) are also copied to hello@ as "[Sent copy] ..." (sendWithCopy in the backup function).

## 3z1. What's new, and the email for unfinished setups (1 Jan 2027)

- **What's new** (`src/pages/whats-new.html`): one text, two places. On the website at /whats-new.html; inside the app at #whats-new (`renderNew()`, put in by
  `tools/build.py`), with Back to where the student was, also during setup. The link at the bottom of the app stays inside when signed in. Test: `wn.js`. Only what students notice, in plain
  words, newest first; no small fixes, nothing about security. **Add a line whenever something worth mentioning goes live**, and use the names the app uses today.
- **"Finish setting up Road to 9"** (`setupDue()`, `setupMail()`, `setupNudge()` in the backup function): one email, 2 days after the student last used Road to 9
  and within 30 days of joining, if setup isn't finished. Mark: `app_metadata.setup_nudge_at`, set before sending. Two texts: subjects picked already, or not.
  Text approved by Moritz and switched on (`SETUP_EMAIL`) on 1 Jan 2027; first night 2 Jan. Listed on the privacy page, with the copy we keep.
- No other "keep going" emails: the privacy page lists every email we send, and most students are under 18. The one-off email of 28 December is removed from the code.
- **Homepage figures:** a tab left open overnight loads the page again once there are newer figures. The chart says "updated every night".

## 3r. One-off reminder, 28 Dec 2026

- lateNudge in the backup function: students who set up before 20 Dec 2026 and haven't studied get one personal email,
  signed Moritz, on the first nightly run from 28 Dec (last try 31 Dec). At most 6, else nothing is sent. Same mark as the
  automatic email (first_nudge_at), so nobody gets both. The function can be cleaned up after 31 Dec.

## 3q. Today rows: Do this now, Not today, Mute (22 Dec 2026)

- Each planned row in Today has three buttons. "Not today" is the old × (takes the session off today). "Mute" (one-topic
  sessions only) opens the 3 days / 1 week / 2 weeks choice under the row and mutes that topic without touching the open
  session; a topic added with Add more also gives its time back.

## 3p. One-tap rating wherever a topic is rated for the first time (22 Dec 2026)

- Setup and first looks already rate a whole topic with one tap. The subject board now does too: every topic that is
  not rated yet (or parked as not taught yet) shows a "Whole topic:" row with the five levels (chunkHTML, .bquick).
  One tap sets every spec point and the topic's rating, exactly like setup (S.pts + setRating).
- The row stays for the rest of that visit on topics rated with it (boardQuick), so a slip can be put right; it is gone
  when the student comes back. Rating single points on the board works as before.

## 3x. Tap to look, panels below, compact plan (29 Dec 2026)

- "Study something else" is gone (the same picker as Add more). Rows in Plan have no buttons: tapping one shows that topic in Study, started
  or not. The selected row carries one button, Mute: just
  today (off today's plan, `notToday`), 3 days, 1 week or 2 weeks;
  Can't study today sits beside Add topic (was Add more) and Add multi-topic. Study keeps Start, Finish and rate, Practise with AI (what you do with the topic; Plan is about when).
- A multi-topic session works the same way: Timer, Finish and rate, Practise with AI, plus Edit topics; its row in the plan has Remove (nothing saved,
  with Undo) instead of Mute, and tapping another topic pauses it; timer,
  rating and AI open below both cards.
- While rating, Plan is greyed out and can't be clicked (`inert`). Close without saving, beside Save, closes the rating: the session stays,
  paused, with the picks and notes so far, and Plan is usable again.
- After Save the next topic opens in Study by itself (no Saved box, no Next topic button). The finished row in Plan only gets
  its tick; tapping it says when it comes back. On phones a short note says it after Save. After the last one: Done for today.
- The list keeps its order while the student looks around (`frozen`, the rest of the day waits in `extraQ`, `selectPlan`). It's planned again
  when something really changes (muting, a different study time).
- A session that was started and then left is paused in the list (`held`: time, ratings, notes) and survives a reload.
- Add more: the topic joins the plan and is shown straight away, unless a session is running (then it waits its turn).
- Both cards are equally high; every panel (timer, rating, AI, mute, Add more) opens below them, full width. On phones a panel opens under the
  card it belongs to. The plan scrolls inside its card beyond 600px. Rows: kind left, subject right, topic below.

## 3w. Study side by side (29 Dec 2026)

- The cards are titled Study and Plan ("Next up: 45 min revision" is gone; the length is in the plan's Now row).
- From 1000px wide the open session (left, wider) and Plan (right) sit next to each other; below that they stack as before. When the
  day is done, Today takes the full width. This replaces "session full width, today below" (14 Nov). Topic pickers use fewer columns
  when their box is narrow (container queries).
- The mute message has Undo (10 s): brings back the topic, its place in today's list and minutes, and the open session with its timer.

## 3v. Website update (29 Dec 2026)

- Homepage: sections on Practise with AI and multi-topic sessions, a "Small things that help" grid (reminders, home screen, carrying on,
  friends, time spent, study something else), FAQ "Does Road to 9 use AI?". Parents page: "Where AI comes in". Subject pages: one line on
  the AI prompt. New pictures ai, multi, multirate; session, rate, refresher, phone and the step pictures retaken.

## 3u. Practise with AI (29 Dec 2026)

- A tab on every one-topic session and a button in a multi-topic session (it replaced Copy list). Copies a prompt; no AI runs in
  Road to 9 and nothing is sent. The prompt holds subject, board, topics, spec points and levels; no name, notes, marks or target.
- Kinds: Explain to me, Quiz, Exam questions. Suggested: exam for multi-topic, explain for new or weak topics, quiz for refreshers.
- Number of questions comes from the session's length and the kind of subject (`AI_MPQ`), shared out by confidence (very weak 3 : weak or
  not rated 2 : OK or better 1). No limit: about an hour at most.
- Question and marking rules per subject family (`AI_Q`, `AI_M`): no invented quotations in English Literature, no invented set text
  lines in Latin and Greek, own reading passages in languages, and so on.
- Higher tier is assumed for tiered subjects, like the rest of the planner; the prompt says what to do if the student takes Foundation.
- The ending asks for ratings in the five levels: per topic for several topics, per spec point for one, matching the rating screens,
  plus a journal line. The panel says AI can be wrong and that AI tools have their own age rules.

## 3t. Multi-topic session (29 Dec 2026)
- The topic picker (and Edit topics) is a box below Study and Plan like Add topic, not a page of its own (30 Dec 2026). The button that opened it closes it;
  opening any other box closes it too.

- A student's wish: test yourself on about 10 topics with ChatGPT and log it as one session. Button beside Add more under Today.
- One subject per session (Moritz). Topics are listed like the subject page in Stats: a card per section, tick boxes, current level.
  Topics marked "Not on my course" are left out. Changing the subject clears the ticks.
- "Already done" (logging a session afterwards) was removed on 30 Dec 2026 (Moritz). Sessions saved that way stay in the log. What follows about it is history.
- Start now (no limit, 30, 60 or 90 min; the clock counts up) or Already done (today or yesterday, minutes typed in; goes straight to
  rating, and a session that was open waits, paused, and comes back afterwards).
- A session already open: an amber warning in the picker (its topic and time) with "Continue with it", which goes back to it with the timer going (30 Dec 2026).
- During: the same section cards and colours as the picking screen, with a Done box at the end of each row (optional), Practise with AI, Edit topics.
- Rating: one tap per topic, applied to all its spec points; if the level is the one it had, the point ratings stay. "Didn't study this" (left of the levels)
  leaves a topic exactly as it was. Every topic needs a level or Didn't study this before it saves.
- Points, optional (30 Dec 2026, mockup A): once a topic has a level, "Rate its n points" under its name opens its spec points there. They start at the new level
  (or at their own ratings if the level hasn't changed). Changing one sets the topic's level from its points (deriveR); a tap on the topic's level sets them all again. Not for topics with one point.
  Once a point is changed, the points are the rating: the topic's own five levels go faint with none selected, and its name says "Rated point by point".
- Journal box on the rating screen: one note, kept with the session, shown under the topic next time, in the same boxes and order as in Finish and rate (journal, then to-do), and in the history of every topic
  covered (not on the ones marked Didn't study this).
  It is added below the topic's own latest note there, never instead of it; to-dos are not touched.
- Counts towards the day's goal with the real minutes. Ticked topics leave today's plan.
- A never-studied topic counts as learned and goes to refreshers; weak or very weak ones get their own revise session (`rateCard`).
- Stored as ONE log entry: `t:'review', multi:true` (plus `logged:true` for Already done), minutes split evenly in `cm`. The server's
  counts, nudges and reminders know type review, so nothing changed there.
- Groups see only the subject while it runs, not a topic.

## 3o. Done for today (22 Dec 2026)

- When nothing is left on today's list (goal reached, nothing queued), the Saved box's button reads "Done for today"
  instead of "Next topic" (moreToday()). It closes the session.
- With the goal reached and nothing open, Study shows no "Goal reached" card any more: only today's list, headed
  "Done for today", every row ticked, with Add more. The old card's options (quick refresher, refresh about 20 min,
  45 min, 1 hour) sit at the top of the Add more panel in that state. Day off, skipped and finished-early cards stay.

## 3n. Friends' names instead of Help; Add more (22 Dec 2026)

- The Help button and its box are gone. Friends in the student's groups who share a topic as very strong (opt-in
  "Subjects I can help with") show as "Good at this: names" at the top right of the session, under the subject (up to 3 names, then
  +n; per topic in a multi-topic refresher). Filled in place once groups load (matesHTML / fillMates), no re-render.
- "Add more" at the bottom of Today opens the same picker as Study something else. The picked topic is queued after
  the open session (extraQ) and today's time grows by its length (setTodayMins keeps the session and the queue);
  with nothing open it starts straight away. Queued rows have Do this now and × (× shrinks today's time back).
  planToday and restOfToday count the queue, so a queued topic is never planned twice. The queue lives in memory:
  after a reload the extra time stays and the planner fills it.

## 3m. Today list on Study (22 Dec 2026)

- Under the session card: "Today" with all of today's sessions. Done (from the log, by time) with a big green tick,
  the one open now (▶, accent border), then the rest of today's plan (todayRest, dashed) with Do this now (data-pick)
  and × (data-drop, takes it off today). Header: minutes done and minutes to go. Not on the Calendar tab.

## 3l. Emails after setup (22 Dec 2026)

- The last setup step (study time) ends with "One more thing: our emails": add hello@roadto9.com to safe senders,
  mark Not junk, with how-to for Outlook, Gmail and iPhone Mail; and it says the one email below is the only other one.
- The nightly backup function (after the backup and the 12-month tidy) sends ONE email, "Your first Road to 9 session
  is ready", to students who finished setup 2 to 30 days ago and haven't done a session; setups from 20 Dec 2026 on
  only (NUDGE_FROM); at most 30 a night; never admins; marked in app_metadata.first_nudge_at so it never repeats;
  no tracking. Arrives early morning (the backup runs about 4am UK).
- Both nightly emails (this one and the inactivity warning) go through Resend when the edge function secret
  RESEND_KEY is set, else SiteGround (SMTP_PASS) as before.

## 3k. Calendar tab, day view and muted topics (21 to 22 Dec 2026)

- Calendar tab (#calendar): the "Next x days" week card, moved from the bottom of Study. renderCal runs Study's render
  (so today's session and plan are worked out the same way) and keeps only the week card. "Do this now" and picking a
  box there go to Study. A box shows subject (bold), minutes and the colour on one line, the topic under it; no kind of session, no arrow.
  At the bottom of each day: its hours on the left (exactly what its boxes add up to, no label) and Skip day on the right.
  Day headers: the date, a holiday or exam sign at the right (name on hover). No "School day" or "Weekend"; only changes (Skipped, Changed to 2h) get a line.
  Tapping it opens the spec points, when a done topic comes back, and "Do this now" (30 Dec 2026).
- Stats keeps the month calendar with its four tiles. Tap a day: a row opens under its week with every session of
  that day (time, kind, subject, topics with the rating given, minutes, the note). A day ahead (up to 8 weeks) shows
  the plan as it stands. Tap again or × to close.
- Mute: its own button between Help and Study something else (single-topic sessions), mute it for 3 days, 1 week or 2 weeks
  (S.settings.mute[id] = the day it comes back). pickNext, quick refreshers and extra time skip muted topics.
  Muted topics leave the level columns of Study something else and sit in their own Muted column, left of Very weak,
  each with Unmute (the session and the picker stay open).

## 3j. Homepage figures as a public table (21 Dec 2026)

- `site_stats` (migration 016) replaces `public_stats()` and `public_growth()`, which let anyone run a SECURITY DEFINER
  function over everyone's planners (flagged by the Supabase security advisor). The nightly job writes one row per day
  with only what the homepage may show; anyone can read it, nothing per person is in it.
- Hours studied together: exact once 10+ students are studying; before that rounded down to a multiple of 10 and shown
  as "50+", so the day-to-day change can't show what one student studied the day before; nothing until 3 have studied.
- The card shows the latest row (yesterday); the chart reads the rows from 1 Dec 2026.

## 4. Study groups (built 14 Nov 2026)

- **Groups tab** between Study and Stats. Anyone can make a group (gets a code like `ABCD-EFGH`),
  join with a code, and leave with one click. Last one out deletes the group (database trigger), so
  there are no orphaned groups. Limits: 10 groups per student, 40 students per group.
- Members see each other's first name. Everything else is **off** by default:
  - **Studying now**: from Start until Finish and rate, members see subject and topic.
    Stored as `shares.studying` with an `until` time (session length + 30 min), so a closed tab
    expires on its own. No live push: the Groups page refreshes every minute.
  - **Subjects I can help with**, picked per subject (only subjects with a very strong topic are listed, plus any that are on): shares the topics rated **very strong** (dark green) in those
    subjects only.
- **Need help?** box on a session: group mates who marked the topic very strong and offer help with
  that subject. Matching is by topic id, so it works between students on the same specification.
- Never: messaging, notifications between users, league tables, rankings, hours, percentages, weak
  topics, journals, to-dos, emails or contact details.
- Tables `groups`, `group_members`, `shares` with row-level security (`supabase/007_groups.sql`);
  joining and making go through `create_group` / `join_group` functions.
- **Shared exams** ("My subjects", 4 Dec 2026) was taken out on 1 Jan 2027: Moritz doesn't need it. `shares.subjects` is always null now; the column stays for planners still open on an older version.
- **Join in** (4 Dec 2026): next to a friend who shows they're studying, if you take that subject. Starts the same topic
  (same specification), your own next topic in that subject (another board) or a past paper, timer running. Nothing is sent to the friend.

## 4a. Planner additions (built 4 Dec 2026)

- Target grades were removed on 2 January 2027, see 3ac.
- **Results** take mocks, practice papers and final exams. A past-paper session can save marks and grade as a practice paper;
  ticked topics drop to weak. Results with marks show on the progress chart as dots at the percentage, labelled with the grade.
- **Final run-in**: within 10 days of an exam paper, that subject's weight is multiplied by 3 + (10 − days)/2, its due refreshers
  come first, past-paper turns go to it, and if the paper's topics can be told apart (section names, a small map for Geography) those come first.
- **Day before a paper** (mock or exam): a checklist on Study (timetable, pens, calculator where allowed, water, phone, sleep). On the day: good luck.
- **Need a break** picked as today's feeling halves today's time (rounded to 15 min), with "Keep my full plan".
- **5-minute break** in the timer after 10 minutes: pauses the session clock, counts down, beeps.
- **Calendar file** (.ics): exam and mock dates plus results day (19 Aug 2027) with a 6 pm reminder the evening before.
  (A 7-day plan export was tried and removed on 5 Dec 2026: the plan moves after every rating, so the copy went stale.) Results day panel on Study from a week before.

## 5. Subjects

30 specifications are built in so far (Pearson Edexcel IGCSE and GCSE, AQA, OCR and Eduqas). Friends take different subjects and boards, so:

- Settings and onboarding have a subject picker; a subject with several boards lists them in one box, and ticking one board unticks the others.
- New boards are added as spec-point lists in `subjects/`, one file per specification.
- Later: let users import or edit their own spec lists.

## 6. Later ideas (parked)

- A-levels (target grade per subject, A*–E), starting 18 months early (phased study time,
  maintenance refreshers every 2–3 months, cap on refresher gaps), several mock weeks.
- Optional morning email via a scheduled Supabase function.

## 7. Phases

1. Standalone site: sign-in, private progress, sync, offline, Road to 9 branding, name and subjects
   in settings, privacy page, delete account. Move the first student's progress across.
2. Study groups and the who's-studying bar.
3. Who can help.

## Sessions in progress (13 Dec 2026)

A session that's started but not finished (topic, timer, notes, ratings so far) is kept on the device (`localStorage`, key `roadto9:<user id>:run`) as it changes and every 10 s while the timer runs, and online in `open_sessions` (`013_open_sessions.sql`, own row only, through `put_open_session` / `get_open_session`) at every change and about once a minute. Opening the app again brings it back with the timer paused, from whichever copy is newer; a session finished elsewhere clears it. A session picked up on a later day is saved for the day it was done. Closing the tab while the timer runs asks first. Signing out removes the device copy but keeps the online one.

## Rating at sign-up and first looks (14 Dec 2026)

- Sign-up rates whole topics only, one tap each (all spec points get that level). Point-by-point rating starts in the rating step after the first session on a topic (Casper's suggestion, 14 Dec). A topic whose points were already rated differently shows "Points rated one by one. A tap sets them all." Estimate: 5 s per topic (`RATE_SECS`).
- The rating step shows overall progress across all subjects (% of topics, time left), "Everything saves as you go", and a "done, nice work" line after each finished subject.
- Unrated topics are planned as **first looks** (20 min, `FIRST_LOOK`): the session opens with a one-tap rating of the whole topic (or Not taught yet / Not on my course), with its spec points shown to read, then carries on as a normal revise session. In the subject balance an unrated topic weighs 1.5 and sorts just after OK topics.
- Why: on 14 Dec, 7 of 9 students who finished setup had rated little or nothing, so their plans were empty; only the two who rated nearly everything were studying.

## 3aa. After the design audit (31 Dec 2026)
Where older sections say Mute, multi-topic session, Learning done, Skip day, Set all or a timer panel, this section counts.
- Study card: title and subject, section, why this topic (`whyHTML`), points, journal and to-do, then one row of buttons that stays in view (sticky).
  Start is the only strong button and names the length. While a session runs the row holds the clock, bar, Pause, break, AI and Finish and rate (`sessButtons`, `timerHTML`);
  on phones the second row of buttons appears at the end of the card. Past papers use the same card: Start, then Save session.
- A running, paused or being-rated session is alone on the page (`focusOn`). Paused, it has "Back to plan" (`planPeek`, off again on Resume). Settings › Personalisation › During a session keeps the plan in view (`S.settings.planRun`); rating is always alone. Study is full width in every state (31 Dec). Looking at a finished session keeps the clock and "Back to ...".
- Lights down (1 Jan 2027, his idea, version B of two): while the timer runs, and through the rating, everything around `.main` is dark (`dimOn`, `dimSet`, `#dimmer`, body classes
  `dim`, `dimz`, `dimlit`). Light again on Pause, a break, Save and any other page; also while the mouse or the keyboard is at the menu or the footer, and after a tap next to the
  session until the next tap in it. The plan stays lit with "Keep my plan in view". Not during the first tips, and not when a topic is rated without a timer. The header and the phone's
  menu darken themselves, so a long card scrolls under them. On by default; Settings › During a session switches it off (`S.settings.noDim`). Test: `dim.js`.
- Above both cards: Today, minutes done of the goal, topics left (`goalHTML`). Study to Plan is 2 to 1.
- Rating: "Rate all points" with the five names; points below in the same columns; `.savemsg` says what is missing, Save with something missing marks those rows
  (`data-notyet`). Stays in view, on phones without Close without saving, which comes after the last point. Escape closes it.
- First visit (`firstVisitHTML`): what was planned and one 10-minute task from a topic rated strong. End of the day (`dayDoneHTML`): time, what moved up, tomorrow.
  Back after 5 days or more (`backHTML`): plan starts from today, 10 minutes or a normal day. Days without study are grey "No study", never red.
- Rating colours: red to green, or dark to light (`S.settings.scale = 'dl'`). Only --lv…, --li…, --lvmix… change. Status colours (--good --bad --warn --note) are separate.
- Settings: six sections (`SETSECS`), all in the page because collect() reads every field; phones get a menu page and a way back.
- Groups: groups first, then "What my groups see" (`seeHTML`): one line per thing with its real content and a Show box, "Not shown" when off; what is never shared is behind the question mark. Moritz chose it from two mockups, 1 Jan 2027. Test: `see.js`. Subject page: sections stacked in columns, topics closed, Open all.
- Phones: one-row header, main menu fixed at the bottom (--navh). The menu stays when a text field has the focus: hiding it moved the page and the first tap on Save missed.
- Stats: "Am I on track?" (`trackHTML`, live for everyone since 31 Dec) replaced the Revision done card and its Time split pie. (Since 2 Jan 2027 worked out topic by topic, see 3ac.) It played the plan through to the last exam (`playOut`, from forecast(), past papers included): every topic revised in time = Yes, with spare hours = plan - still to do; otherwise how many topics fit and how many more minutes a day would fit the rest (15 to 60, else no number). More than half unrated = Too early to say. Runs after drawing, remembered in `trackMemo` until ratings or times change. Why not the rough sum of pace(): it ignored past papers (Sam: 90 spare hours instead of 28) and told students with nine subjects they were 90 hours short.
- Progress over time, Prediction (`tlPred`, `paceShare`, 31 Dec): only in "To exams"; switching it on goes there. Blue dotted = Revision done if the student keeps studying the same share of the planned time as in the last 4 weeks (weekly settings count, so "can't study" days lower the share); grey dotted = all the planned time; target 100% on the last exam. Both come from `playOut` (shared with "Am I on track?", kept in `planMemo`). Needs 14 days since the start and 3 study days in the last 4 weeks. No line for confidence and no grades: there is nothing to base them on.
- Accessibility: page names in the tab title and an h1, skip link, one live region for messages, focus stays on the same button after a redraw (`focusKey`, `FOCUS_NEXT`), no text below 4.5 to 1.
- Set-up, rating: the full explanation on the first subject; from the second one a progress line and the five colours on one line, with "What do they mean?" (`obWhat`). Exams in Settings: one subject per row.
- Look: corners --r-xs 4, --r-s 8, --btn-r and --r-box 12, --r 16, 999px; shadows --shadow, --shadow-top, --glow; button heights --bh-xs 30, --bh-s 36, --bh 46. No colours outside the named ones.
- Words: Not now · Set aside / Bring back · Add several · Several topics · Since you started · Revision done · Rate all points · Can't study today / this day · Past paper.

## 3ad. Snapshots (2 Jan 2027)
- A student can send us one copy of part of their planner: Settings → Account and data ("Help us improve Road to 9", a box lists what we get and what stays private), or ticked in Report a problem (never ticked beforehand). Both answers look the same, no reminders, no reward (Children's Code: no nudging).
- `snapDoc()` is the list of what goes. Not in it: name, email, journal, to-dos, feelings, results, routine questions, school, own names of holidays and papers, time of day. `share_snapshot()` (019_snapshots.sql) throws away every field that isn't on its list. One per student, a new one replaces the old one.
- Admin page: a card "Snapshot 7" like a student's, not counted in any number. Open = `/app/?snap=<id>`, the real app in the closed-off mode of the test drive, on the day it was shared (`FORCE_DAY`). The admin function never returns whose it is; with a ticket we know from the ticket.
- Gone when the student deletes it (an open tab notices within a minute), with the account, or on 31 August 2027 (cron `snapshots-end`). Left out of the nightly backup.
- `snapshots_open()` decides who sees the button: only the accounts in `stats_exclude` until the DPIA addendum is signed and the privacy note, Questions, parents page and What's new are changed (wording: Claude Doc "snapshot wording and DPIA addendum"). Then its body becomes `select true`, on the same day as the texts.

## 3ac. The goal: very strong, strong or OK (2 Jan 2027)
- Until now the plan always counted up to very strong in everything. In "Am I on track?", "Aim for" appears when the time doesn't fit, and stays while a lower goal is chosen. One goal for all subjects, `settings.aim` (1, 1.5, 2) and `settings.aimOn` (the day it was chosen). Default: very strong.
- It changes the real plan, not only the card: a topic that already reaches the goal isn't revised, only refreshed (at most 2); one just revised and OK gets 3 refreshers (2 under OK). Weak topics are always revised. Their refreshers come back later, so weak topics go first.
- Worked out in `aimed()`, inside `cs()`. Saved topics aren't touched when the goal changes, so going back to very strong gives the same plan as before; what was studied meanwhile is marked `was`, `lim`, `at`.
- Under a lower goal that fits, the card says when the next higher goal would fit too.
- "Hours and target by subject" (`byHTML()`): closed until tapped, remembered on the device (`r9-by`). One bar per subject, what fits and what doesn't; the order stays while targets are tried out. Under the header "Target confidence" each subject has its own choice, always there (`settings.aimBy = {sid: {a, on}}`; `aim(sid)`, `aimDay(sid)`, `aimAll()`). The switch above sets all subjects at once and clears `aimBy`. Time isn't planned per subject, so there is no "planned" per subject. The hours always add up to "still needed" (short ends of days are shared out).
- No target grades (Moritz, 2 Jan 2027: thin ice; confidence is what we can measure). Gone from Settings, Results, the subject pages, the plan and the test drive; saved ones are dropped when a planner loads (`normalise`). The subject balance is by weakness alone: topics that reach the target drop out of it, weak ones count in full whatever the target (weighting by distance from the target held back the weak topics of a subject with a lower one). Grades in Results stay: those are facts. Rule for every text: we measure confidence (the student's own rating) and study time, never grades; no target grades, no predicted grades, and very strong doesn't mean a 9. Said in Terms 3, How it works, Questions, For parents and the Confidence help (`TERMS_V` wasn't raised: it takes nothing away from students, so nobody is asked to agree again).
- Fixed with it: a topic whose refreshers were all done came back every day between a subject's first and last paper. It now stays done.

- **Hours needed are added up topic by topic** (2 Jan 2027; replaces playing the plan through for this card). Moritz's screenshot: Biology on OK instead of Strong raised the total. Cause: "needed" was what a whole play-through used, so freed time filled up with past papers and counted as needed, and it took seconds. Now `topicNeeds()` runs every topic alone through the plan's rules (a lower target never needs more than a higher one), plus past papers, plus 6% for short ends of days (`SPARE`); `trackFits()` checks it against the time before each subject's last exam. Same hours as the play-through where everything fits; 10 to 20 ms. Rules, tested: lowering a target only changes that subject's need, and never makes the total or the shortage bigger. `playOut()` is only left for the prediction lines.
- **What's missing is said in hours, never in topics** (Moritz: "topics fit is too abstract"): "Not yet: 72 hours short", per subject "71h · 12h short" or "enough time". The subjects add up to the number at the top. When time comes after the exams it's needed for, the shortage is bigger than the gap between the bars: "12 hours short before your exams" and a line that says why.
- **Past papers are limited while topics wait** (`PAPER_ROUNDS`, `papersLeft()`): each listed paper twice from `papersFrom`, and once more in the final run-in. Before, every third session was a paper, whatever still had to be revised. Free time still fills with extra papers.

## 3ab. Subjects tab (2 Jan 2027)
- Sixth tab, between Calendar and Stats. It is an extra: Stats and the page of a subject under it (all topics in columns, `#study-<sid>`, `renderBoard`) stay as they were, and every link that led there before still does (asked for by users, 2 Jan 2027).
- Addresses: `#subjects` overview, `#subjects-<sid>` subject, `#subjects-<sid>/<topic>` topic. `#topics` leads to the overview, `#topics-<sid>` to the page under Stats.
- Overview: one card per subject (confidence, the five colours, next topic, next exam, open to-dos), below it "To-do in all subjects".
- Subject page, one row at the top: the link back on the left, the subject's name in the middle, the exam board with Specification and Past papers on the right (phones: an arrow, the name, the board below). The name is the switcher: a tap slides open the list of subjects with their confidence (arrow keys, Escape, a tap elsewhere). Options or books are a centred line under the name. Then only the list on the left and the chosen topic on the right. No figures, results, filter or Open all: figures and results belong to Stats (Moritz, 2 Jan 2027). Below 860 px the list and the topic are two steps with a link back.
- Topic: button to study it now, the row of past ratings ending in the next date, To-do, Journal, Spec points, Not taught yet / Not on my course.
- Chosen options or books are a line under the subject's name with Change, no card. The box only shows while something is still to pick or being changed.
- One section of the list is open at a time, on arrival the one with the chosen topic; closed ones show their colour bar. One slides open while the other slides shut (280 ms, none with reduced motion), and the tapped heading stays where it is on the screen. On trial since 2 Jan 2027.
- Results (Stats, `resultsHTML()`): one grey box per subject with its target, newest first; grade large on the left (percent if there is no grade), marks and percent on the right, pencil to edit, then the note and "Lost marks on". Two columns from 1001 px.
- To-dos are still one text per topic in `S.todo[id]`; each line is one to-do. Ticked ones stay crossed out until the page changes, then they are gone.
- Website: the three topic films on the homepage and the picture on every subject page show the topic view (`animshots.js topics`, `siteshots2.js subjects/<sid>`).
- Six tabs: from 641 to 1439 px the menu uses small text and sits closer, so the messages on the left and the friends on the right keep their place.

## 3y. One look for every box (29 Dec 2026)
Four layers, always in this order. New parts of the app use these variables and nothing else (see the block "Four layers, everywhere" at the end of the styles).

| Layer | Variables | Look | Used for |
|---|---|---|---|
| Page | --bg | blue-grey / near black | only cards sit on it |
| Card | --surface, --line, --shadow, --r | white / navy, thin line, soft shadow | one theme, one heading |
| Box | --box, --r-box | light grey / lighter navy, no line | groups things in a card, never a box in a box |
| Item | --surface, --item, --r-item | like a card with a clear line | anything you fill in, pick or tap, and all plain buttons |

- A coloured line plus --accent-soft = chosen (or today in the calendar). Nothing else gets a coloured line, except the chart switches in Stats (the line's own colour).
- No dashed lines. Red to green only for confidence (Stats month: goal met / missed).
- Calendar: sessions are items in the day's box, with a confidence square at the top right instead of a stripe on the left.
- Settings and setup, subjects: the ones taken are rows with their exam boards, the others buttons below in groups (SP_GROUPS). Still checkboxes underneath
  (data-subj, data-obsubj). A subject with several boards asks which one right under the button that was tapped, one subject at a time, and only
  moves up once it's picked (spOpen, `.spask`, 1 Jan 2027); Cancel or a second tap closes the question. Remove keeps ratings and notes, with Undo in Settings.
- First look: the question is the heading, colours at full strength, The colour is the rating: no Start studying button, the normal buttons are there but greyed out until a colour is tapped. It can be changed until the session starts. Not taught yet and Not on my course are in the Mute panel, for every topic, with Undo.
- Add topic: Muted and Not rated are off until "Show muted" / "Show unrated" (right of the subjects, with their counts) is tapped; if nothing is rated yet, Not rated shows anyway. Subject counts leave hidden topics out.
  Columns are boxes like calendar days (--box, 12 px inside, colour as the header; items 10/12 px) (30 Dec 2026).
- App width 1400 px at most (was 1240; most students use a Surface Pro, 1368 to 1464 px wide in landscape). Subject page columns are at least 320 px, so four fit on every Surface. Its spec point rows are top aligned (30 Dec 2026).
- Subject page (Stats), header: name, board, Learning done, Time spent, Confidence. No target grade (it is set in Settings), no colour legend, no hint to add results; Learning done has a question mark ("Rate topics to see this") only while there is no figure (30 Dec 2026).
- Subject page (Stats): the line under a topic is the same calendar sign and date, in line with the spec point numbers. At its right a ⋯ menu: study now, history, Not taught yet, Not on my course (no buttons under the spec points any more). 18/20 px around the lines between topics (30 Dec 2026).
- Icons that stand for a name (holidays in Calendar and Stats, subjects in Add topic) carry data-tip, in the look of the subject names in Plan: their name shows at once on hover, two seconds on a tap (30 Dec 2026).
- Add topic cards: the subject's icon at the top right (name on hover, none when one subject is picked) and a calendar sign with the next date; the kind of session is only in the hover text (30 Dec 2026).
- Add topic, "All" (any number of columns at once): the column runs to the bottom of the card (at least 560 px) and scrolls between its header and "Show fewer" (30 Dec 2026). Check: r9test/colall.js.
- Add topic: a "Not rated" column (20 min first look, course order) in front of the five levels, only while there are unrated topics. A subject's count now always matches what is listed.
- The Plan card has no "done / to go" line: time done today is in Stats.
- Plan rows: topic on the left, 14 px bold like the subject names in the calendar (30 Dec 2026); the subject's icon on the right (name on hover and for screen readers) with the minutes under it. No finishing time and no kind (New topic, Refresher, Multi-topic session). A paused one says "12:34 of 30 min". Mute sits beside the minutes of the selected row. Its play sign is a button (`planStart`): the same as Start or Resume in Study; while running it is filled and opens the Timer; if the topic still needs its first colour it points to the colours. The rest of a row only switches what Study shows.
- Tapping a finished row (`seeDone`, `doneHTML`) shows that session in Study: kind, minutes, finishing time, confidence before → after (topic and spec points; per topic in a multi-topic session), journal, when it comes back. Only a look: the open session and a running timer carry on. Close, the open row, another row or leaving Study ends it.
- Calendar, multi-topic session: each topic has its own number (topicCode: one level above its spec points, or the range where a board numbers straight through), no minutes: only the total is known.

## 3z. One font, five sizes (29 Dec 2026)
App: --t-title 32 (26 on phones, the one main thing on a screen), --t-head 20 (every card, calendar days), --t-text 16 (read or tap; bold for names, topics, buttons),
--t-small 14 (times, sections, spec numbers, help), --t-tiny 12 (month calendar, chart labels, counters; nothing smaller). Manrope everywhere (Sora was dropped the same evening): 700 for title and head, 400/700
for the rest, day and night. No capitals, no monospace, no Newsreader. Website: the same sizes, plus 56 for a page's first line and 18 for reading text.
Phones: the month in Stats shows day and minutes only; the goal is in the day's detail. Holidays show as a sign for their season (tree, snowflake, flower, palm, leaf: holSeason, by name, else by month) and mocks or exam season as a paper, on every screen size (30 Dec 2026); the name is in the hover text and the day's detail. Check: r9test/fonts.js should report about 9 text styles for each.

### 3aa. Header and footer of a card (30 Dec 2026, option 1 "Soft tint")
- Every card with a title has a header on a very light tint (`--zone`: #f1f5f9 by day, #122234 at night), and its buttons sit in a footer on
  the same tint. The content between is on the plain card colour. No lines.
- Header = the title plus controls that belong to the whole card (days switch, legend, Add a result). Footer = only buttons for the whole card.
- A card's question mark sits at the far right of its header. Strict counting shows no tag in Stats; the question mark says which count is on.
- Cards without a title (the four tiles in Stats) stay plain. Set-up: the steps are the header, Back/Next the footer. Subject pages: each section's column has a header.
- New cards: put the title first (`h2`, or a `.row` with one) and give the button row `.pfoot`; the padding variables `--px --pt --pb` do the rest.
- Finish and rate: "Set all" is a row of the same five squares as each spec point, in the same column, with a thin line under it (names on hover and
  for screen readers). The test drive uses the same row. Opening lines in the boxes under Study are normal size and dark; only side notes are small and grey.

### 3ab. Spacing (30 Dec 2026)
Four distances, as variables: `--s-close` 8 px (a label and its field), `--s-row` 12 px (rows of one list), `--s-edge` 20 px (content to the edge of
a card, and between cards), `--s-sec` 28 px (between sections inside a card). In use everywhere in the app: 20 between cards and from a card's title to its content, 28 between sections, 12 between rows, 8 inside a pair. 1 to 5 px only inside one item.
Order there: ratings, journal, to-do, minutes.

### 3ax. A new page starts at the top (31 Dec 2026)
- **Fault (Moritz, phone):** "Look at tomorrow" landed about three days on. Pages are switched by the address's #, and the browser kept how far the last page was scrolled (Safari even moved it further). It was the same for every link and the bottom menu.
- **Now:** a link to another page starts it at the top; back returns to where that page was left. "Look at tomorrow" always opens the week with today in it, and on phones starts at tomorrow, right under the header (`data-gotomorrow`, `.wk-day[data-day]`).
- **Test drive:** the blue bar scrolls away at every width. On tablets and laptops it stayed and covered the menu.
- **Header on tablets:** the layer for messages (`.popnotes`) covered the menu from 761 to 900 px and the logo up to 1330 px even when empty, so nothing there could be tapped. Now only a message itself takes taps.
- **Test:** `nv.js` (also taps everything in the header at 12 widths).

### 3az. Done for today lists everything (1 Jan 2027)
- Moritz: every topic that moved up is listed, never "and N more"; the card grows with the list. "What you did" beside it shows everything too while the summary is open (no scrolling box). Test: `done.js`.

### 3ay. "Am I on track?" simpler (1 Jan 2027)
- Moritz: no small print under "You need" and "You've planned", no brackets; hours and names inside the bars, below and centred where they don't fit (`trackFit()`, after drawing and on resize); the two lines of text are bullet points (one point = plain text), without "Until then your weakest topics come first"; Change study times at the bottom right. Test: `trk.js`.

### 3aw. "Am I on track?": done + still needed, done + still planned (31 Dec 2026)
- **Rule (Moritz):** "take the time that's still planned vs the time that's still needed. Then add done to both, regardless of whether more or less than planned was studied in the past." Planned time that was skipped is never shown or mentioned here. (Two versions before this the same evening: with "gone by, not used", and without the past at all.)
- **Card:** "You need" = done + still needed. "You've planned" = done + still planned. Like a diagram: every section has a bracket and its name; the shorter bar is filled up with an outlined one: spare, left over or short. Hours are rounded first and then added, so each row adds up on screen.
- **Still needed, corrected:** ends of days too short for the next session (under 30 minutes, 15 to 25 hours in a typical plan) counted as planned but not as needed. So both bars could be equal while topics didn't fit, and "spare" was too high (Sam: 32, really 17). Now needed = planned time - free time + topics that didn't fit; free = extra past papers (`fill`) and days with nothing left to do (`playOut()`).
- **Nearly:** topics left out, and short by no more than 5% of the planned time. With hours left over: "Some of your time comes too late. N hours are left over at the end, but N topics have their exams before then." Equal: "Just short." Never "the hours add up".
- **The tile "Since you started"** has another total on purpose: done against everything planned from the first day, like today, week and month.
- **Last day:** `planEnd()` for both: the last exam of the subjects the student takes, planned time up to the day before.
- **Today in the tiles:** studying longer than planned, or on a day off, adds to the planned time of the week, month and all time at once.
- **Test:** `trk.js`.

### 3av. Checked in Safari's engine (31 Dec 2026)
- **What:** every test also run in WebKit 26.6 (Playwright), the engine behind Safari. One fault: the gap between the card and the plan wobbled by up to 15 px while they moved. Safari runs a `transform` apart from the page's layout, so it got ahead of the card's width.
- **Now:** the plan moves sideways with `left` (`.cplan` while it comes back in), so both parts belong to the same frame. Anything that has to stay beside the card while it changes width must move this way.
- **Not covered:** a real iPhone or Mac (touch, the address bar coming and going, saved to the home screen).
- **Test:** `wk.sh` (all tests in WebKit), `wk.sh step`.

### 3au. "Am I on track?" with two whole bars (31 Dec 2026)
- **Why:** "this isn't easy to understand". The one bar meant different things in each case. Moritz chose version A: two whole bars, the difference only as a note.
- **Card:** the answer (Yes, your plan has enough time / Yes, just about / Nearly: N topics don't fit yet / Not for everything yet / Too early to say); grey bar "You need", blue bar "You've planned", the longer one full width; then "N hours spare" or "N hours short" with what would close the gap and the button Change study times. Small print below: study leave, a guess for unrated topics, choices still to make. "Studied so far" is gone from here.
- **The hours** (until 2 Jan 2027, now see 3ac): both came from the same play-through (`playOut().need`): the minutes of every session it planned, plus session and refreshers for the topics that didn't fit. Before, "to do" was the rough sum of pace() plus all past papers, but the scheduler fills free time with past papers, so a student with one subject and plenty of time was told almost all of it was needed. Those are now marked (`fill:1` in pickNext) and don't count.
- **Nearly:** topics left out although the hours would be enough, because some exams come before their topics do.
- **Test:** `trk.js` checks that the bars, the numbers and the note agree.

### 3at. Summary in the plan (31 Dec 2026)
- **Row:** the last one in the plan, below the scrolling list so it is always in view, as soon as one session is done today; with today's minutes. Highlighted while the summary shows.
- **What it opens:** `dayDoneHTML()`, the page that shows by itself when the day's goal is reached. Before the goal it is called "Today so far": minutes, topics, the goal, what moved up, without tomorrow. It opens over an open or running session (`seenAt = SUM`), with the same way back as a finished session (`backFoot()`).
- **Test:** `sum.js`.

### 3as. Messages and friends in the header; Personalisation (31 Dec 2026, version A "quiet")
- **Messages (`popNote(title, text, icon, undo)`)** are only about what the student just did: saved, set aside, out of today's plan, not taught, not on the course, subject removed. Two lines of plain text between the logo and the menu: what it is about, and what happened (up to about 30 letters beside Undo). One at a time, 7 s, 10 s with Undo, a tap closes it, the pointer on it holds it.
- **Width:** from 1331 px beside the logo; 901 to 1330 px in the logo's place; 641 to 900 px and on phones across the header (on a phone the menu is at the bottom).
- **Friends (`fillWho()`)**: who is studying now, as circles beside Day and Night, with "Ana is studying" or "2 studying" from 1280 px. A tap opens a list with subject, topic, today's feeling and Join in. Below 1180 px a number on Groups. Nobody studying, not in a group, offline, or during set-up: nothing. It replaces the pop-ups "just started studying" and "feels ...". Same data and same audience as the Groups page; checked once a minute.
- **Settings:** "Confidence and colours" is now "Personalisation" and starts with "During a session" (Keep my plan in view), which was under Study times.
- **Test:** `pop2.js` (11 widths).

### 3ar. One card for every step of a session, and the way between them (31 Dec 2026, version A)
- **One layout:** the bar has the step on the left (Study, Finish and rate, Finished session) and the subject on the right. Below: headline, section (with "Good at this"), one note, the content, the footer. The same for one topic, a refresher, several topics, a past paper and a finished session. `stepBar()`, `cardHead()`, `rateQ()`.
- **Points:** one size (16 px), one place, a line above each, the weakest bold in every step. The code column is as wide as the topic's longest code (`--cn`). Rating adds a column of colours on the right (`--lvw`), or a row of them underneath on a narrow card. The exam question takes the place of the note.
- **Rating is the card itself** (`.session.spanel.rate`), no longer a box of its own. `popPanel` is only for Practise with AI.
- **Footer:** clock and bar from the start, the main button always last on the right (full width on a phone).
- **Movement (`cardFrom()`, `cardMove()`):** 0.52 s. Start: the card grows to the full width and pushes the plan off the page, with the gap between them constant; going back lets it in again. Rating: the colours come in from the right and push the text aside. Phone: the plan steps down and fades, the colours open underneath. Every step starts at the top of the page. With reduced motion switched on, or in a hidden tab, there is none. A redraw in the middle shows the end.
- **When the plan is hidden:** only from Start until the session is saved. After that the next topic stands beside the plan again, also when it's one that was started and paused earlier (`planPeek` in `openSession()`). A paused session keeps the page, with "Back to plan". With "Keep my plan in view" in Settings the plan never leaves, not for the rating either, and nothing moves; the plan works as usual then and stays in view while the longer rating card is scrolled. Test: `keep.js`.
- **Tests:** `step.js` (positions in all steps, gap in every frame, quick clicks, tips); the other tests run with reduced motion.
- **Pictures:** session, rate, phone (homepage) with `animshots.js` and `animpack.py`; rate, refresher, multirate with `siteshots2.js`.

### 3aq. Geography uses the picker, the old options box is gone (31 Dec 2026)
- **What:** AQA 8035: hot deserts or cold environments, two of three UK landscapes, one of food, water and energy. The topics are the same as before; `tools/subjects/s_geog.py` only sets the groups (`optv` 8). What isn't picked leaves the subject instead of being switched off, so it no longer shows up anywhere.
- **Existing planners:** complete picks carry over. The old box left a group in the plan until it had enough picks, so a group with too few keeps all its topics (`normalise()`), unless they were switched off by hand. The Study page then asks and names the groups with too few and too many (`askOpts()`).
- **Code:** `optsHTML()` and the switching-off branch of `setOpt()` are removed. Every subject with options uses `booksHTML()`.
- **Website:** the page lists the topics of every choice, as before, and now says which sections are a choice.

### 3ap. Latin and Classical Greek: five literature papers, pick two (31 Dec 2026)
- **What:** OCR J282 and J292 ask for the language paper plus any two of Prose Literature A and B, Verse Literature A and B, and Literature and Culture (06). The app had the four text papers; Literature and Culture is new (Latin: Myths and Beliefs, The Romans in Britain; Greek: Athenian Society, The Olympic Games). Source: `tools/subjects/s_classics.py`. Topics follow the specification and the Prescribed Sources Booklet; sources are named only.
- **Valid for 2027 and 2028** (OCR's fifth cycle). Greek has a new specification from summer 2028 that changes the language requirements: check the language topics then. New texts and topics for 2029.
- **Picker:** the box of 3ak and 3al with one group. It is still called 'Set texts' in the data because students' picks are saved under that name; `h` is the heading they see. Picks from the old box carry over. A planner that never picked had all four texts: they stay, the box says "4 picked, 2 too many", and untapping removes only that one (`over` in `setOpt()`).
- **Exam dates:** a choice can carry `paper: [name, date]`. `optPapers()` adds the exam of a picked paper, takes out one nobody picked once the group is complete, and keeps the student's own mock and exam dates in `settings.papersOut` in case it is picked again. Other papers are never touched.
- **Website:** both pages list the topics of all five papers (`listall`).
- **Open:** a Classics teacher should check the new topics.

### 3ao. Design and Technology: specialist material (31 Dec 2026)
- **What:** AQA 8552 asks for Section B in depth through at least one of six categories: papers and boards, timber, metals, polymers, textiles, electronic and mechanical systems. Source: `tools/subjects/s_dt8552mat.py`.
- **How:** five topics of Section B depend on the material. Until a student picks, the general ones stay in the plan (`base` on the group), so nothing is missing meanwhile and "Am I on track?" says nothing. After that the same five topics per material take their place. One pick is needed, more is fine (`more`).
- **Ratings:** the general topics and each material's topics match point for point. The first material picked takes over ratings, refresher dates, history and to-dos (`setOpt()`); a second one starts unrated. With none picked the general ones are back.
- **Open:** AQA lists no source for systems under 3.2.4; the topic says to learn the one the teacher chose. A D&T teacher should check the new topics.

### 3an. English Literature books, Edexcel GCSE 1ET0 (31 Dec 2026)
- **What:** all 6 Shakespeare plays, 12 post-1914 plays and novels, 7 19th-century novels and 4 poetry collections (15 poems each, named only). One pick per group. Source: `tools/subjects/s_lit1et0.py` (through `optlib.py`, with `seq` numbering and `what=None`, so the box says "books").
- Macbeth, Boys Don't Cry, Jekyll and Hyde and Conflict keep their topics and ids; `optv` 5. The unseen poetry topic belongs to everyone and has its own section now.
- **Open:** a teacher should check the new topics.

### 3am. Test drive: straight into the planner (31 Dec 2026)
- **Was:** six screens (meet Sam, how it starts, rate three topics, what happens next, the first days, six weeks later) before the planner. **Now:** `/app/?demo` opens Sam's planner at once, six weeks into revising, with three tips through one real session.
- **Tips** (`tipNow()`): 1 what Sam should study now; 2 finish and rate it, then "Now tap Save session"; 3 saved, when it comes back, the next session is ready. The step follows what the visitor does, so the app's own buttons work as well as Next; closing the rating goes back to tip 1; starting the timer has its own line. The text of tip 3 comes from the real rating and the real plan.
- The first example is always a single topic (today's first one, if the plan starts with a past paper or several topics). Links with a hash (`#study`, `#stats`) have no tips. "Start again" brings them back.
- How a new student starts is explained on How it works.

### 3al. Exam options: History and Religious Studies (31 Dec 2026)
- **What:** every option of AQA GCSE Religious Studies A 8062 (7 religions, Themes A to H), AQA GCSE History 8145 (16 options) and Edexcel GCSE History 1HI0 (17 options). Eduqas Religious Studies Route B has no choices. Sources: `tools/subjects/s_rs8062.py`, `s_hist8145.py`, `s_hist1hi0.py`, all through `optlib.py`, which refuses to drop a topic that already existed.
- **Picker:** the same box as the books (3ak). A group says how many to pick (`n`). Religions: two, a third pushes the oldest out, and Christianity and Catholic Christianity exclude each other. Themes: four, more is fine (some schools teach five); St Mark's Gospel is Themes G and H together and counts as two (`k:2`). `what:'options'` on the subject changes the wording. Where a group takes more than one, the box stays open until Done.
- **Existing planners:** `optv` per subject (English 1, RS 2, AQA History 3, Edexcel History 4) against `settings.booksV`. What was in the app before (`had`) is picked, unless every topic of it was switched off; then the Study page asks, also on a first visit.
- **Every year:** AQA changes the historic environment site of each British depth study. The four 2027 sites are topics called "Historic environment 2027: …"; Elizabethan England's is in the original topics.
- **Open:** a teacher should check the new topics.

### 3ak. English Literature books, Edexcel 4ET1 (31 Dec 2026)
- **What:** all 18 set texts of the specification (Issue 3, August 2025): 7 modern prose, 5 modern drama, 6 literary heritage. The student picks one per group. Topics come from `tools/subjects/s_lit4et1.py`, in our own words, no quotations. The three original books (Things Fall Apart, An Inspector Calls, Macbeth) keep their ids because students have rated them.
- **How:** `opts` groups with `books:1`; the pick is in `settings.opts.englit`. A book that isn't picked isn't part of the subject (`pickBooks()` filters `sb.cards`; `sb.all` and `CARD` keep everything), so plan, stats and projection never see it, and ratings survive a change of book.
- **Coursework:** "We do coursework instead of Paper 2" (`settings.coursework.englit`) takes both Paper 2 groups and the Paper 2 exam out, and puts them back with their dates.
- **Existing planners:** `normalise()` once (`settings.booksV`) picks the three original books, unless every topic of that book was switched off. Then the Study page asks, and "Am I on track?" says those books aren't counted yet.
- **Set-up:** the box is on the rating step; Next asks once for missing books, a second press goes on without them.
- **Website:** the subject page names every book and lists the topics of the original three as the example; the counts use one book per group.
- **Open:** a teacher should check the new topics. GCSE English Literature 1ET0: see 3an.

### 3aj. Study leave (31 Dec 2026)
- Settings › Study times: S.settings.leave = {from, to, target}, default 240 min, empty until the student fills it in. With no end date it runs to the last exam. Order for a day: mock week, study leave, holidays, normal week.
- It feeds everything that uses baseDayInfo(): the plan, "Am I on track?", the prediction, both calendars (house icon), the readable export. When time is short and no study leave is set, "Am I on track?" says it isn't counted yet. Tests: sl.js, slp.js.
- Website: whatever mode a visit starts with stays for the whole visit (sessionStorage r9-visit; the homepage still starts at night in a new visit). Test: dn.js.

### 3ai. Full menu on the homepage (31 Dec 2026)
- The homepage shows the same links as every other page (How it works, Subjects, Parents, Test drive), before only How it works. Up to 760 px wide they get their own row under the logo. Test: r9test/hn.js.

### 3ah. One still background on the website (31 Dec 2026)
- Every page has the same glow (green top right, blue bottom left). It stands still; only the content moves over it. body::before in site.css, a fixed layer because iPhones ignore background-attachment:fixed. The homepage's changing glows per screen are gone. Test: r9test/bg.js.

### 3ag. Terms of 31 Dec 2026: predictions are estimates
- Terms section 3 names "Am I on track?" and the prediction: estimates, can be wrong, not predicted grades, no liability as far as the law allows. The chart's "?" says so too.
- TERMS_V in app.html is the version everyone has agreed to. A new value asks each student once at the next visit (renderTermsGate says what is new); an open session keeps running underneath. Test: r9test/tg.js.

### 3af. Website width, several topics, focus ring (31 Dec 2026)
- Every website page has the homepage's margins (--pad in site.css); from 1100 px the text grows with the width.
- A several-topics session: one section fills the card, two share it, three or more make three columns.
- The focus ring only shows for people using the keyboard (refocus(), .quiet); the glow around fields is blue by day.

### 3ae. Homepage: every picture plays (31 Dec 2026, option A "plays once")
- Each picture is a short recording of the real app (2 to 6 s). It plays once when it can be seen, then the still picture stands there, with "Play again" underneath; "Pause" while it plays. No looping.
- Not video: tools/shots/animshots.js takes the states from the app, animpack.py packs the first picture and the patches that change into img/a/<name>.webp with a timeline in .json; anim.js plays them on a canvas over the still picture. Night, day, wide screen and phone each have their own.
- "Less motion", data saver, no JavaScript or a missing file: the whole still picture, nothing else.
- The usage card's figures count up and its line draws itself once (launch.js).

### 3ad. Homepage: whole pictures and usage figures (31 Dec 2026, replaces the cut-off pictures of 3ac)
- Students tried to scroll inside the cut pictures. Every picture on the website now shows a whole box of the app; nothing runs off an edge. A screen is at least as tall as the window and grows if the picture needs it.
- Pictures made for the homepage: img/h-* (wide screens) and img/m-* (phones, taken at phone width so the text stays readable); sizes in tools/homepics.json, read by pic() in build_site.py.
- Subject pages: the subject's heading and two whole sections, as many topics open as fit (img/subjects, sizes in tools/subjectpics.json). Features: the whole topic list. Parents: a phone screen that fits.
- Style sheets and launch.js carry a version in their address (?v=), so a changed page never meets an old style sheet from the browser's cache.
- The usage figures are back as the second screen (launch_card(), launch.js, public table site_stats, same privacy floors). If the database doesn't answer, only the words show.

### 3ac. Homepage (30 Dec 2026, option 1 "Cut off")
- One thought per screen, very large type, almost no text, pictures running off the edge like the link preview (img/og.png). Styles only for it: home.css. No student numbers.
- Each screen has a picture; the topic columns are img/topics (siteshots2.js topics), the last screen shows the app on a phone.
- Always opens at night, whatever was picked before (THEME_HOME); the switch holds for the open tab. Other pages keep the saved choice.
- What used to be there: /features.html (all feature sections) and /questions.html (FAQ, #join and #try; old /#join links forward there).
- Words, then the picture, arrive on scroll; nothing moves with reduced motion or without JavaScript. Check: r9test/home.js (7 sizes, no TALL, WIDE or OVER).
