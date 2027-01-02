# Road to 9 · to do

## Next (overnight job, planned)
- [ ] **All GCSE subjects, all boards.** About 40 subjects × AQA, Pearson Edexcel, OCR, WJEC Eduqas,
      Edexcel IGCSE (100+ specifications), in the same format as Casper's (`data/curriculum.json`:
      subject → topic chunks → spec points with the official spec number).
      - Wording: each spec point as a short plain-English summary in our own words, with its spec number
        and a link to the official PDF (exam board copyright; decided by default 13 Nov 2026, Moritz
        to confirm). Casper's 11 subjects keep their current wording for now.
      - Order: most-taken subjects first (Maths, English Language, English Literature, Combined Science,
        Biology, Chemistry, Physics, History, Geography, French, Spanish, German, Computer Science, RS),
        then the rest.
      - Subject picker in onboarding must handle many boards (group by subject, then board).

## Parked
- [x] Nightly Drive backup running since 14 Nov 2026 (3am, 30 days kept, "Road to 9 backups" folder).
      Restore test passed 15 Nov 2026 (users 3, planners 2, invites 59). Key rotated that day; it lives only in Supabase and Moritz's password manager.
      Students' messages in the backup from 15 Nov 2026. Full rebuild written up in RESTORE.md (tools/restore.py) and tested
      the same day into an empty database: all migrations from zero, every field matched the backup.
      Backup alarm live 15 Nov 2026: email to Moritz if the 3am backup fails or none has arrived by 9am.
      Checked 16 Dec 2026: the night's .r9b opened with BACKUP_KEY, --check OK, counts matched the live database
      (15 users, 13 planners, 117 invites, 1 group, 3 messages). Full rebuild into an empty project not repeated since 15 Nov
      (migrations 012 to 014 untested from zero).
- [x] SMTP_PASS set (14 Nov 2026): student messages now also arrive by email.
- [x] Accounts unused for 12 months: warning email 2 weeks before, then deleted (runs after the nightly backup; admins never; at most 20 a night). Done 15 Nov 2026.
- [x] Public counter: soft-launch card on the homepage since 16 Dec 2026 (students studying, hours studied together, subjects, growth chart). From 21 Dec 2026 read from the public table site_stats (migration 016); hours rounded down to tens until 10 students are studying, then exact, and the chart gets an Hours tab.
- [x] ICO data protection fee registered and paid for Schmittat Ltd, 15 Nov 2026.
- [ ] Processor terms (Supabase, GitHub, SiteGround, Google); solicitor review before charging.
- [x] Study groups and "Need help?" (14 Nov 2026).
- [x] Ten more specifications added 3 Dec 2026 for a new student: AQA GCSE Biology 8461, Chemistry 8462, Physics 8463, French 8652; Edexcel GCSE Maths 1MA1, English Language 1EN0, English Literature 1ET0 (Macbeth, Boys Don't Cry, Jekyll and Hyde, Conflict), History 1HI0 (options 10, P4, B3, 31); Eduqas RS Route B (with Judaism); OCR FSMQ Additional Maths 6993. Own-words summaries, sources in tools/subjects/. Other English texts and History options still to add when asked. Subject picker now groups boards under each subject.
- [x] RGS subjects added 15 Nov 2026: French, History, RS, Latin, Classical Greek. Latin/Greek: check which prose and verse options RGS takes.
- [x] Email log deleted from the database (1 Jan 2027, approved by Moritz). Left over: the switched-off server function `maillog`, which can be deleted in the Supabase dashboard.
- [x] DPIA addendum of 1 Jan 2027, signed by Moritz the same day: everything since 15 Nov (next DPIA line). Review date on the privacy page updated. Next review by 1 March 2027.
- [x] DPIA addendum (signed by Moritz 15 Nov 2026, "online now" kept for now) for study groups (names, studying status and very strong topics shared inside groups) and for "online now" on the admin page (presence table, last-seen time only, since 15 Nov 2026), error reports (client_errors, no user), mock marks and topics that cost marks (inside the planner).
- [x] 4 Dec 2026: target grades, practice paper log, results on the progress chart, calendar files, results day, final run-in, day-before checklist, break timer, lighter day on "need a break", Join in and shared exam countdown in groups ("Show my subjects", migration 012 applied).
- [ ] Snapshots (SPEC 3ad): live for Moritz's account only since 2 Jan 2027. To launch, once he has signed the DPIA addendum: `snapshots_open()` → `select true`, and on the same day the texts from the Claude Doc "snapshot wording and DPIA addendum" (privacy note with id="snapshot", Questions, parents page, What's new).
- [ ] `shares.subjects` is unused since 1 Jan 2027 (shared exams taken out): drop the column in a few weeks, and say at the next DPIA review that subjects are no longer shared.
- [x] (in the signed 1 Jan 2027 addendum) for "Show my subjects" and Join in (shared inside groups only, off by default); target grades and practice papers stay inside the planner;
      unfinished sessions kept online (open_sessions, migration 013); daily totals (stats_daily) and the public homepage figures (site_stats, totals only, privacy floors); Resend as email processor (21 Dec 2026); optional daily reminders through Apple/Google/Mozilla/Microsoft notification services (reminders, migration 017), copies of automatic emails kept in the hello@ mailbox (23 Dec 2026).
- [ ] Full restore test into a temporary Supabase project (last done 15 Nov 2026; migrations 012 to 016 untested from zero). Needs Moritz's OK for the project (pennies).
- [x] Sign-in and invite emails through Resend since 21 Dec 2026 (Ireland region, DKIM/SPF on roadto9.com, checked: DKIM and SPF pass). Reason: school Outlook put SiteGround mail in junk.
- [x] Edge function secret RESEND_KEY set 22 Dec 2026 (Resend key "Road to 9 server", Sending access): the nightly emails (first-session email, inactivity warning) go through Resend. SiteGround (SMTP_PASS) is the fallback; the copy of student messages to hello@ still uses it.
- [x] Students who set up before 20 Dec and never studied got the one-off email on 28 Dec 2026.
- [x] "Finish setting up" email: approved and switched on, privacy page updated (1 Jan 2027).
- [ ] Offer the daily reminder once, after a student's first finished session (nobody has switched it on by 1 Jan 2027).
- [ ] Ask the school IT to allow roadto9.com (Moritz); students can also mark it Not junk / Safe sender.
- [ ] Moritz: switch on "Leaked password protection" in Supabase Authentication settings (clears the last security warning; the app uses email codes, not passwords).
- [ ] Teacher check of the new subject summaries (Moritz arranging): the 10 from November, Spanish 8692, D&T 8552, and Music 1MU0 (added 15 Dec 2026 for Freddie, set works checked against Pearson spec Issue 4).
- [ ] Groups across different exam boards: match by subject only (today: same specification, by topic).

## Website (live 16 Nov 2026)
- [x] Public site at roadto9.com (tools/build_site.py), app moved to /app; old links forward from / to /app/.
- [x] Google Search Console: roadto9.com verified (file google300b1ac831ebb8ae.html, keep it), sitemap submitted.
- [ ] Edge functions (admin, backup email) still link to roadto9.com/ and rely on the forward; point them at /app/ next time they are deployed. (invite done 21 Nov.)
- [ ] Check Search Console in a few weeks: which pages are indexed, which searches find the site.
- [x] Test drive at roadto9.com/demo (app/?demo): Sam, a made-up student, simulated by the real planner; nothing saved or sent. 16 Nov 2026.
- [x] Unlimited invites per account: app_metadata.unlimited_invites = true (server key only). On for Casper, 21 Nov 2026. Up to 5 unused links waiting at a time.

## Design audit (30 Dec 2026, all 20 points answered by Moritz the same evening)
Built 31 Dec 2026, see SPEC.md 3aa. Before it: branch `backup-before-audit-2026-12-30`, table `snapshot.progress_20261230`.
- [x] 1 Start with its length, blue, at the bottom of the card and always in view · 2 timer in the card, Study wider than Plan · 3 plan hidden during a session, Show plan
- [x] 4 first visit · 5 dark-to-light colours in Settings · 6 goal line · 7 why this topic · 8 what is missing next to Save · 9 end of the day · 10 back after a break
- [x] 11 darker month · 13 Settings in six sections · 14 Groups first · 16 subject page closed by default · 17 phone menu at the bottom · 18 keyboard and screen reader
- [x] 12 From the second subject the rating page starts with the topics; "What do they mean?" opens the explanation (31 Dec).
- [x] 15 "Am I on track?" for everyone (31 Dec), based on playing the plan through. The Time split pie went with the old card (git: before 31 Dec, learnPanel).
- [x] Wording: Mute → Not now, Whole project → Since you started, Learning done → Revision done, Set all → Rate all points, Add multi-topic → Add several, Start → Start, 45 min, Skip day → Can't study this day.
- [x] Wording where there was none: beside Save, after saving, after a break.
- [x] Visual consistency: button heights 3 (30, 36, 46), corners 4, shadows 3 kinds, named colours, forced CSS rules from 44 to about 30, one strong button per card.
- [ ] Watch two or three students use the app for ten minutes without help.
- [ ] Test with a real screen reader and a real iPhone. (All tests pass in WebKit, Safari's engine, since 31 Dec 2026.)
- [ ] After 14 Jan 2027: delete table snapshot.progress_20261230 and the backup branch.
- [x] Progress over time: dotted prediction line, version B (Moritz, 31 Dec). Base: share of planned time actually done in the last 4 weeks, played through to the last exam.
