"""Build the public website around the app: home, subjects, one page per subject, parents, 404,
robots.txt and sitemap.xml. Run by tools/build.py (or on its own: python3 tools/build_site.py).

Spec points are the exam boards' wording, so the public pages list topic names and counts only,
never the spec text itself (that stays inside the app).
"""
import datetime
import hashlib
import html
import json
import math
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://roadto9.com'
cur = json.loads((root / 'data' / 'curriculum.json').read_text(encoding='utf-8'))
TODAY = datetime.date.today().isoformat()
e = lambda s: html.escape(str(s), quote=True)

MARK = ('<svg viewBox="50 -55 730 730" aria-hidden="true"><g stroke-linejoin="round" stroke-width="14">'
        '<path d="M333,270 L410,163 L655,163 Q765,163 765,255 Q765,285 742,313 L527,525 Q497,555 460,555 L232,555 L310,470 L460,470 L640,270 Z" fill="#1f5a96" stroke="#1f5a96" transform="rotate(180 413 305)"/>'
        '<path d="M333,270 L410,163 L655,163 Q765,163 765,255 Q765,285 742,313 L527,525 Q497,555 460,555 L232,555 L310,470 L460,470 L640,270 Z" fill="#a8ea2c" stroke="#a8ea2c"/></g></svg>')

# Full qualification names, URL slugs and the official past-paper pages (same as the app).
QUAL = {
    'bio':     ('Edexcel International GCSE Biology', '4BI1', 'edexcel-igcse-biology', 'https://qualifications.pearson.com/en/qualifications/edexcel-international-gcses/international-gcse-biology-2017.coursematerials.html'),
    'chem':    ('Edexcel International GCSE Chemistry', '4CH1', 'edexcel-igcse-chemistry', 'https://qualifications.pearson.com/en/qualifications/edexcel-international-gcses/international-gcse-chemistry-2017.coursematerials.html'),
    'phys':    ('OCR GCSE Physics B (Twenty First Century Science)', 'J259', 'ocr-gcse-physics-b', 'https://www.ocr.org.uk/qualifications/past-paper-finder/'),
    'maths':   ('Edexcel International GCSE Mathematics A', '4MA1', 'edexcel-igcse-maths', 'https://qualifications.pearson.com/en/qualifications/edexcel-international-gcses/international-gcse-mathematics-a-2016.coursematerials.html'),
    'fm':      ('AQA Level 2 Certificate in Further Mathematics', '8365', 'aqa-level-2-further-maths', 'https://www.aqa.org.uk/subjects/mathematics/level-2/further-mathematics-8365/assessment-resources'),
    'cs':      ('Edexcel GCSE Computer Science', '1CP2', 'edexcel-gcse-computer-science', 'https://qualifications.pearson.com/en/qualifications/edexcel-gcses/computer-science-2020.coursematerials.html'),
    'geog':    ('AQA GCSE Geography', '8035', 'aqa-gcse-geography', 'https://www.aqa.org.uk/subjects/geography/gcse/geography-8035/assessment-resources'),
    'hist':    ('AQA GCSE History', '8145', 'aqa-gcse-history', 'https://www.aqa.org.uk/subjects/history/gcse/history-8145/assessment-resources'),
    'rs':      ('AQA GCSE Religious Studies A', '8062', 'aqa-gcse-religious-studies-a', 'https://www.aqa.org.uk/subjects/religious-studies/gcse/religious-studies-a-8062/assessment-resources'),
    'pe':      ('AQA GCSE Physical Education', '8582', 'aqa-gcse-physical-education', 'https://www.aqa.org.uk/subjects/physical-education/gcse/physical-education-8582/assessment-resources'),
    'englit':  ('Edexcel International GCSE English Literature', '4ET1', 'edexcel-igcse-english-literature', 'https://qualifications.pearson.com/en/qualifications/edexcel-international-gcses/international-gcse-english-literature-2016.coursematerials.html'),
    'englang': ('Edexcel International GCSE English Language B', '4EB1', 'edexcel-igcse-english-language-b', 'https://qualifications.pearson.com/en/qualifications/edexcel-international-gcses/international-gcse-english-language-b-2016.coursematerials.html'),
    'fre':     ('Edexcel International GCSE French', '4FR1', 'edexcel-igcse-french', 'https://qualifications.pearson.com/en/qualifications/edexcel-international-gcses/international-gcse-french-2017.coursematerials.html'),
    'ger':     ('Edexcel International GCSE German', '4GN1', 'edexcel-igcse-german', 'https://qualifications.pearson.com/en/qualifications/edexcel-international-gcses/international-gcse-german-2017.coursematerials.html'),
    'spa':     ('Edexcel International GCSE Spanish', '4SP1', 'edexcel-igcse-spanish', 'https://qualifications.pearson.com/en/qualifications/edexcel-international-gcses/international-gcse-spanish-2017.coursematerials.html'),
    'lat':     ('OCR GCSE Latin', 'J282', 'ocr-gcse-latin', 'https://www.ocr.org.uk/qualifications/past-paper-finder/'),
    'grk':     ('OCR GCSE Classical Greek', 'J292', 'ocr-gcse-classical-greek', 'https://www.ocr.org.uk/qualifications/past-paper-finder/'),
}
GROUPS = [('Sciences, maths and technology', ['bio', 'bio8461', 'chem', 'chem8462', 'phys', 'phys8463', 'maths', 'maths1ma1', 'fm', 'addm6993', 'cs', 'dt8552']),
          ('Humanities, music and PE', ['geog', 'hist', 'hist1hi0', 'rs', 'rsedqb', 'pe', 'mus1mu0']),
          ('English', ['englit', 'englit1et0', 'englang', 'englang1en0']),
          ('Languages', ['fre', 'fre8652', 'ger', 'spa', 'spa8692', 'lat', 'grk'])]
KIND_TAG = {'skill': 'Skill', 'words': 'Vocabulary', 'settext': 'Set text'}
SUBJ = {s['id']: s for s in cur}
for s_ in cur:   # subjects added from Dec 2026 carry their own website name, code and slug in curriculum.json
    if s_['id'] not in QUAL and s_.get('qual'):
        QUAL[s_['id']] = (*s_['qual'], s_['past'])
assert set(QUAL) == set(SUBJ), set(QUAL) ^ set(SUBJ)
assert sorted(sum((g[1] for g in GROUPS), [])) == sorted(SUBJ)

# Old addresses of the app (it used to live at /): sign-in links, invite links, home-screen icons.
FORWARD = ("<script>(function(){var q=location.search,h=location.hash;"
           "if(/[?&](join|delete|code|error|token_hash)=/.test(q)||/access_token|refresh_token|error_description|type=/.test(h)"
           "||/^#(study|stats|settings|groups|subjects|topics|next|home|plan)\\b/.test(h))location.replace('/app/'+q+h);})();</script>")
# Day or night. The homepage opens at night, whatever was picked before (Moritz, 30 Dec 2026); the other pages open with the choice saved in
# this browser. Whatever a visit starts with stays for the whole visit (this tab), so nothing flips from page to page (31 Dec 2026).
def theme(home):
    first = "null" if home else "localStorage.getItem('r9-theme')"
    return ("<script>try{var m=sessionStorage.getItem('r9-visit')||" + first + "||'night';sessionStorage.setItem('r9-visit',m);"
            "if(m==='day')document.documentElement.dataset.mode='day'}catch(e){}" + ("document.documentElement.classList.add('js')" if home else "") + "</script>")
THEME, THEME_HOME = theme(False), theme(True)
# The address changes with the content, so nobody sees new pages with an old style sheet from the browser's cache.
ver = lambda f: f'/{f}?v=' + hashlib.md5((root / f).read_bytes()).hexdigest()[:8]
HOME_CSS = f'<link rel="stylesheet" href="{ver("home.css")}">'
HOME_JS = ("<script>(function(){"
           "if(/^#(join|try)$/.test(location.hash))location.replace('/questions.html'+location.hash);"
           "var s=document.querySelectorAll('.scr');if(!('IntersectionObserver' in window)){s.forEach(function(x){x.classList.add('in')});return}"
           "var o=new IntersectionObserver(function(a){a.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');o.unobserve(x.target)}})},{threshold:.25});s.forEach(function(x){o.observe(x)})})();</script>")
# Signed in on this device? Then the button opens the planner instead of asking to sign in.
MODE = ("<script>(function(){var r=document.documentElement,bs=document.querySelectorAll('[data-mode-set]');"
        "function show(){var d=r.dataset.mode==='day';bs.forEach(function(b){b.setAttribute('aria-pressed',(b.dataset.modeSet==='day')===d)})}"
        "bs.forEach(function(b){b.onclick=function(){var d=b.dataset.modeSet==='day';if(d)r.dataset.mode='day';else delete r.dataset.mode;"
        "try{localStorage.setItem('r9-theme',d?'day':'night');sessionStorage.setItem('r9-visit',d?'day':'night')}catch(e){}show()}});show()})();</script>")
SIGNED = ("<script>try{if(Object.keys(localStorage).some(function(k){return /^sb-.*-auth-token$/.test(k)}))"
          "document.querySelectorAll('[data-signin]').forEach(function(a){a.textContent='Open my planner'})}catch(e){}</script>")
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;700&display=swap">')
NAV = [('/how.html', 'How it works'), ('/subjects/', 'Subjects'), ('/parents.html', 'Parents'), ('/demo/', 'Test drive')]


def shot(name, w, h, alt, lazy=True):
    """Screenshot of the app in Night and in Day; the site shows the one matching its own mode."""
    imgs = ''.join(f'<img class="for-{m}" src="/img/{name}-{m}.webp" width="{w}" height="{h}"{"" if (m == "night" and not lazy) else " loading=\"lazy\""} alt="{alt}">' for m in ('night', 'day'))
    return f'<div class="shot">{imgs}</div>'


def page(path, title, desc, body, *, active=None, jsonld=None, forward=False, index=True, home=False):
    url = SITE + path
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == active else ""}{" class=navtry" if h == "/demo/" else ""}>{t}</a>' for h, t in NAV)
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (jsonld or []))
    out = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{FORWARD if forward else ''}{THEME_HOME if home else THEME}
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'' if index else '<meta name="robots" content="noindex">'}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Road to 9">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/img/og.png?v=3">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#050c14">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="{ver("site.css")}">{HOME_CSS if home else ""}
{ld}
</head>
<body{" class=home" if home else ""}>
<header class="top"><div class="wrap">
  <a class="brand" href="/">{MARK}<span>Road to <b>9</b></span></a>
  <nav aria-label="Main">{nav}</nav>
  <div class="mode" role="group" aria-label="Day or night">
    <button type="button" data-mode-set="day" aria-label="Day" title="Day"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg></button>
    <button type="button" data-mode-set="night" aria-label="Night" title="Night"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 14.5A8.5 8.5 0 0 1 9.5 3.5a8.5 8.5 0 1 0 11 11z"/></svg></button>
  </div>
  <a class="btn small primary signin" href="/app/" data-signin>Sign in</a>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
  <span class="grow">© Schmittat Ltd · company no. 09452378</span>
  <a href="/how.html">How it works</a><a href="/features.html">Features</a><a href="/questions.html">Questions</a><a href="/subjects/">Subjects</a><a href="/parents.html">For parents</a><a href="/demo/">Test drive</a><a href="/whats-new.html">What’s new</a>
  <a href="/privacy.html">Privacy</a><a href="/terms.html">Terms</a><a href="mailto:hello@roadto9.com">hello@roadto9.com</a>
</div></footer>
{SIGNED}{MODE}{HOME_JS if home else ''}
</body>
</html>
'''
    assert '—' not in out, f'em dash in {path}'
    target = root / (path.lstrip('/') + ('index.html' if path.endswith('/') else ''))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(out, encoding='utf-8')
    return path


def topics(sid):
    """The app splits long topics into chunks ("Nutrition (1/4)"); the public pages show each topic once."""
    out = []
    skip = set() if SUBJ[sid].get('listall') else {i for g in SUBJ[sid].get('opts', []) if g.get('books') for b in g['c'] if not b.get('had') for i in b['ids']}   # nobody studies every option: the ones the app started with are the example, the page names the others
    for c in SUBJ[sid]['cards']:
        if c['id'] in skip:
            continue
        g = c.get('g') or c['n']
        if out and out[-1]['g'] == g and out[-1]['sec'] == c['sec']:
            out[-1]['pts'] += len(c['p'])
        else:
            out.append({'g': g, 'sec': c['sec'], 'k': c.get('k'), 'pts': len(c['p'])})
    return out


def counts(sid):
    ts = topics(sid)
    return len(ts), sum(t['pts'] for t in ts)


def subj_link(sid):
    name, code, slug, _ = QUAL[sid]
    n, p = counts(sid)
    return f'<a class="subj" href="/subjects/{slug}.html"><b>{e(SUBJ[sid]["name"])}</b><span>{e(SUBJ[sid]["board"])} · {n} topics</span></a>'


def subjects_grid():
    return ''.join(f'<div class="group"><p class="eyebrow">{g}</p><div class="subjects">{"".join(subj_link(s) for s in ids)}</div></div>' for g, ids in GROUPS)


ORG = {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'Road to 9', 'url': SITE + '/',
       'logo': SITE + '/icon-512.png', 'email': 'hello@roadto9.com',
       'parentOrganization': {'@type': 'Organization', 'name': 'Schmittat Ltd'}}

FAQ = [
    ('Is Road to 9 free?', 'Yes. It is free for students taking their GCSEs in summer 2027.'),
    ('Can I try it first?', 'Yes. Take a test drive at roadto9.com/demo: the planner of Sam, a made-up student, opens straight away, and three short tips take you through one session. There is nothing to sign up for and nothing you do is saved.'),
    ('How do I join?', 'Road to 9 is invite only for now. Every student has three invite links to pass on, so ask a friend who uses it. Or email hello@roadto9.com and tell us which school year and exam boards you are in.'),
    ('Which subjects and exam boards does it cover?', f'{len(SUBJ)} courses so far, across Edexcel (GCSE and International GCSE), AQA, OCR and Eduqas: sciences, maths, English, humanities, languages, PE, Latin and Classical Greek. If a subject comes with more than one board, you pick yours when you add it. The subjects page lists every board and course code. If yours is missing, tell us.'),
    ('Does it replace my notes, textbooks or lessons?', 'No. Road to 9 plans what to revise and when. You still revise from your own notes, textbooks, revision guides and past papers, or with a ready-made prompt for an AI you use.'),
    ('Does it work on my phone?', 'Yes. It runs in the browser on phones, tablets and laptops, so there is nothing to download from an app store. You can add it to your home screen like an app, it keeps working when you are offline, and your plan follows you between devices. If you like, it can send one reminder a day on study days; that is off until you switch it on.'),
    ('Does Road to 9 use AI?', 'No AI runs inside Road to 9, and it sends nothing to any AI company. Your plan is worked out from your own ratings with fixed rules. If you want to practise with an AI you already use, Practise with AI gives you a ready-made prompt to copy. It has your topics and how confident you feel, never your name. AI can make mistakes, and AI tools have their own age rules, so check theirs first.'),
    ('What if I miss a day?', 'Tap “Can’t study today” and the plan moves everything on. Nothing is lost, and there are no streaks to break. Changed your mind? Undo brings the day back.'),
    ('Can my parents see my plan?', 'No. There is no parent view and nobody else can read your planner. It is yours, which makes it easier to be honest about what you don’t know yet.'),
    ('Can other students message me?', 'No. There is no messaging and there are no public profiles. Study groups with friends are optional and show only your first name until you switch more on: that you are studying right now, how you are feeling today (from six fixed choices) and topics you can help with.'),
    ('Something isn’t working. What do I do?', 'Tap “Report a problem” at the bottom of the app and tell us what happened. It goes straight to us, and we reply by email.'),
    ('What happens to my data?', 'We keep your email, an optional first name and your planner. Nobody else can see your planner. No ads, no tracking, and you can download or delete everything in Settings.'),
    ('Does Road to 9 predict my grade?', 'No. All it measures is how confident you feel about each topic, which you rate yourself, and how much you study. You can set a target confidence for each subject, but there are no target grades, and very strong does not mean a 9. Your teachers are the people to ask about grades.'),
    ('Why "Road to 9"?', 'Grade 9 is the top GCSE grade. The name is an ambition, not a promise: no app can promise you a grade. The plan is built to get every topic as strong as it can be before the exam.'),
    ('Who makes Road to 9?', 'It started as a dad building a revision plan for his son\'s GCSEs. It worked well enough that his friends wanted it too, so it became Road to 9. It is run by Schmittat Ltd, a small UK company.'),
]


SUBJ_PICS = json.loads((root / 'tools' / 'subjectpics.json').read_text())   # img/subjects: top of each subject's page


def pic(name, alt, m=None, lazy=True, cls='', delay=0):
    """A whole box of the app, never cut (students tried to scroll cut ones, 31 Dec 2026). h-<name> for wide screens, m-<name> for
    phones, where a picture made for a laptop is too small to read. Sizes come from tools/homepics.json."""
    size = json.loads((root / 'tools' / 'homepics.json').read_text())
    w, h = size['h-' + name]; mw, mh = size['m-' + name] if m else (w, h)
    def one(mode):
        src = f'<source media="(max-width:640px)" srcset="/img/m-{name}-{mode}.webp" width="{2 * mw}" height="{2 * mh}">' if m else ''
        load = 'loading="lazy"' if lazy or mode == 'day' else 'fetchpriority="high"'
        return f'<picture>{src}<img class="for-{mode}" src="/img/h-{name}-{mode}.webp" width="{2 * w}" height="{2 * h}" {load} alt="{alt}"></picture>'
    v = hashlib.md5(b''.join(p.read_bytes() for p in sorted((root / 'img' / 'a').glob(f'?-{name}-*')))).hexdigest()[:8]
    play = f' data-anim="{name}" data-v="{v}"' + (' data-m="1"' if m else '') + (f' data-delay="{delay}"' if delay else '')   # anim.js
    return f'<div class="pic{" " + cls if cls else ""}"{play} style="--w:{w};--h:{h};--mw:{mw};--mh:{mh}">{one("night")}{one("day")}</div>'


def launch_card():
    """How many use it. launch.js fills it in the browser from the public table site_stats (migration 016), written each night with
    the privacy floors applied: hours rounded down to tens until 10 students are studying, the 7-day figure only once 5+ studied
    that week, the chart's hours only from days with 10+ studying."""
    cfg = json.loads((root / 'config.json').read_text())
    stat = lambda k, label, hide=False: f'<div data-k="{k}"{" hidden" if hide else ""}><dd>&nbsp;</dd><dt>{label}</dt></div>'
    return f'''<div class="launchcard pic" id="launch" data-url="{cfg['supabase_url']}" data-key="{cfg['supabase_key']}">
    <dl class="lstats" hidden>{stat('active', 'students studying')}{stat('hours', 'hours studied together')}{stat('subjects', 'subjects')}{stat('week_hours', 'hours in the last 7 days', True)}</dl>
    <figure class="lgrowth" hidden>
      <figcaption><span><span class="lcap">Students studying since 1 December</span> <span class="muted">· <span class="lsub">a session in the last 14 days, updated every night</span></span></span>
        <span class="ltabs" hidden><button type="button" data-tab="active" aria-pressed="true">Studying</button><button type="button" data-tab="hours" aria-pressed="false">Hours</button></span></figcaption>
      <div class="lchart"><div class="ltip" hidden></div></div>
      <table class="sr-only"><caption>Students studying per day since 1 December</caption><thead><tr><th scope="col">Day</th><th scope="col">Studying</th></tr></thead><tbody></tbody></table>
    </figure></div>'''


def curve():
    """Memory of a topic: each refresher makes it fade more slowly. Drawn in a 1000 x 400 box that stretches with the screen."""
    xs, low, top, hgt = [0, .045, .115, .22, .40, .70, 1.02], [.35, .42, .5, .58, .68, .80], 40, 320
    k = 1 - math.exp(-2.2); d = f'M0,{top}'; dots = ''
    for i in range(6):
        a, b = xs[i] * 1000, xs[i + 1] * 1000
        if i:
            d += f' L{a:.1f},{top}'; dots += f'M{a:.1f},{top}h0'
        for j in range(1, 13):
            d += f' L{a + (b - a) * j / 12:.1f},{top + (1 - low[i]) * (1 - math.exp(-2.2 * j / 12)) / k * hgt:.1f}'
    gone = f'M0,{top}' + ''.join(f' L{50 * j},{top + (1 - math.exp(-.45 * j)) * hgt:.1f}' for j in range(1, 21))
    return (f'<svg class="curve" viewBox="0 0 1000 400" preserveAspectRatio="none" role="img" aria-label="Without refreshers a topic fades within days. Each short refresher makes it fade more slowly.">'
            f'<path class="gone" d="{gone}"/><path class="kept" d="{d}"/><path class="dots" d="{dots}"/></svg>')


def home():
    """One thought per screen (Moritz, 30 Dec 2026): very few words, very large. Every picture whole, and the usage figures under the
    first screen (31 Dec 2026). Details live on How it works, Features and Questions."""
    site_ld = {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Road to 9', 'url': SITE + '/'}
    say = lambda a, b, tag='h2': f'<{tag}>{a} <br><span class="hl">{b}</span></{tag}>'
    body = f'''
<section class="scr side hero1"><div class="say">{say('We do the planning.', 'You do the learning.', 'h1')}<p>The GCSE revision planner <span style="display:block">By invitation only</span></p><a class="btn primary go" href="/demo/">Take a test drive</a></div>
  {pic('session', "A Road to 9 revision session: the topic, its spec points and the timer", m=True, lazy=False)}</section>
<section class="scr side use"><div class="say">{say('Just opened.', 'Already in&nbsp;use.')}<p>Invited students started in November&nbsp;2026.</p></div>
  {launch_card()}</section>
<section class="scr below"><div class="say">{say('Open it.', 'Your week is planned.')}</div>
  {pic('week', "The next four days in Road to 9: each day lists its sessions, with the time they add up to at the bottom", m=True)}</section>
<section class="scr side"><div class="say">{say('How well do you', 'know it?')}<p>One tap per topic. <br>The weakest come first.</p></div>
  {pic('rate', "Finish and rate in Road to 9: each spec point gets one of five colours, from very weak to very strong", m=True)}</section>
<section class="scr line"><div class="say">{say('It comes back just before', 'you’d forget it.')}</div>{curve()}</section>
<section class="scr side"><div class="say">{say('See how far', 'you’ve come.')}<p>Your confidence, <br>week after week.</p></div>
  {pic('stats', "Stats in Road to 9: Am I on track, with the answer yes, and confidence for each subject", m=True)}</section>
<section class="scr below"><div class="say">{say(f'{len(SUBJ)} subjects.', 'Every topic of the spec.')}<a class="more" href="/subjects/">Find yours</a></div>
  <div class="trio">{pic('topics-bio', "A Biology topic in Road to 9: how each rating went, when it comes back, a to-do, the journal and every spec point in the colour of how well the student knows it")}{pic('topics-maths', "A Maths topic in Road to 9", delay=350)}{pic('topics-hist', "A History topic in Road to 9", delay=700)}</div></section>
<section class="scr side"><div class="say">{say('No ads. No&nbsp;streaks.', 'No tracking.')}<p>Calm, private, and free for students taking their GCSEs in summer 2027.</p><a class="more" href="/parents.html">For parents and teachers</a></div>
  {pic('privacy', "Groups in Road to 9: showing when you study, how you feel and what you can help with are all off until you switch them on", m=True)}</section>
<section class="scr side last"><div class="say"><h2>Invite only.</h2><p>Ask a friend who uses it for one of their <a href="/questions.html#join">three invites</a>. Or see it for yourself first.</p><a class="btn primary go" href="/demo/">Take a test drive</a></div>
  {pic('phone', "Road to 9 on a phone: a topic and its running timer, everything around it dark", cls='handset')}</section>
<script src="{ver("launch.js")}" defer></script><script src="{ver("anim.js")}" defer></script>
'''
    return page('/', 'Road to 9 · Free GCSE revision planner for 2027',
                'Road to 9 plans your GCSE revision: what to revise each day, weakest topics first, with short refreshers before you forget. Free for GCSE 2027.',
                body, jsonld=[ORG, site_ld], forward=True, home=True)


def features():
    body = f'''
<div class="wrap"><p class="crumbs"><a href="/">Home</a> › Features</p>
  <h1>Everything it does</h1>
  <p class="lead muted" style="max-width:680px;font-size:18px">Using spacing and self-testing, the two revision methods with the strongest evidence behind them, Road to 9 tells you what to revise each day, weakest topics first, and brings every topic back just before you’d forget it. <a href="/how.html">How it works, step by step</a>.</p></div>
<section><div class="wrap split">
  {shot('week', 1960, 1240, "The next four days in Road to 9: each day lists its revise sessions and short refreshers, with the time they add up to at the bottom")}
  <div>
    <h2>Open it, and your week is already planned</h2>
    <p>No more Sunday evenings colour-coding a timetable that falls apart by Wednesday. The plan works itself out again after every session, so a missed day or a hard topic just moves things along.</p>
    <ul class="ticks">
      <li>You set how long you can study each day, including holidays, days off and study leave.</li>
      <li>Can’t study today? One tap, and everything planned moves on.</li>
      <li>Want to get ahead? Tap any planned topic to see it and start it straight away, or add more to today.</li>
      <li>Tired of a topic? Tap Not now and leave it out for today, a few days or up to 2 weeks. It comes back by itself.</li>
      <li>Not been taught something yet? One tap keeps it out of the plan until you have.</li>
      <li>Press Start and everything around your session goes dark, so there’s only the topic. Pause or save, and the light comes back.</li>
      <li>Need a break? Today gets lighter, and the timer has a 5-minute break built in.</li>
      <li>A journal and a to-do for each topic, waiting for you next time.</li>
    </ul>
  </div>
</div></section>

<section><div class="wrap split flip">
  {shot('rate', 1980, 2506, "Rating a topic in Road to 9: each spec point gets one of five levels, with a to-do for the next refresher, a journal line and the minutes actually spent")}
  <div>
    <h2>Rate each topic, and the plan makes sure it sticks</h2>
    <ul class="ticks">
      <li>Five levels for every spec point, from very weak to very strong.</li>
      <li>Weak points come back sooner, strong ones can wait.</li>
      <li>Red and green look alike to you? Switch to colours from dark to light.</li>
      <li>Leave yourself a to-do for next time, and a line in your journal.</li>
      <li>Say how long it really took, even if it ran over.</li>
    </ul>
  </div>
</div></section>

<section><div class="wrap split">
  {shot('multi', 1800, 2854, "Choosing topics for a session on several topics in Road to 9: Chemistry topics listed by section with tick boxes and how confident the student feels, and a button to start with 10 topics")}
  <div>
    <h2>Several topics, one session</h2>
    <p>For the test you set yourself, a mixed worksheet, or the night you want to go over a whole chapter.</p>
    <ul class="ticks">
      <li>Tick the topics of a subject, or a whole section with one tap.</li>
      <li>30, 60 or 90 minutes, or no limit at all.</li>
      <li>Rate them all on one screen at the end, one tap each, or point by point where it was mixed.</li>
    </ul>
  </div>
</div></section>

<section><div class="wrap split flip">
  <div>
    <h2>Practise with the AI you already use</h2>
    <p>For any topic, Road to 9 writes the prompt. Copy it, paste it into ChatGPT, Claude, Gemini or any other AI, and start.</p>
    <ul class="ticks">
      <li>Three kinds: Explain to me, Quiz, or Exam questions with marks.</li>
      <li>Made from your exam board’s spec points, with more questions on what you feel weakest in.</li>
      <li>Different rules for each kind of subject: marks for working in maths, no made-up quotations in English Literature.</li>
      <li>At the end the AI rates you in the same five levels, ready for your plan.</li>
    </ul>
    <p class="muted small" style="margin-top:18px">Nothing is sent from Road to 9: you copy the text yourself, and it doesn’t have your name in it. AI can get things wrong, so check anything surprising. AI tools have their own age rules.</p>
  </div>
  {shot('ai', 1800, 1400, "Practise with AI in Road to 9: a choice of Explain to me, Quiz or Exam questions, a Copy prompt button, and the prompt for a Biology topic")}
</div></section>

<section><div class="wrap split">
  {shot('progress', 1200, 1282, "Progress over time in Road to 9: confidence and revision done so far, two practice paper results, and two dotted lines on to the exams: one at the student’s own pace, one with all the planned time")}
  <div>
    <h2>See how far you’ve come</h2>
    <ul class="ticks">
      <li>Am I on track? The hours you still need next to the hours you’ve planned, with a straight answer.</li>
      <li>Confidence: how strong your own ratings are, subject by subject.</li>
      <li>A target confidence for each subject: very strong, strong or OK. Your plan aims for that.</li>
      <li>Your mock, practice paper and exam results on the chart, next to your own confidence.</li>
      <li>A dotted line shows where your pace takes you by the last exam, next to where your plan would.</li>
      <li>A calendar of every day, and each topic’s history with your journal notes.</li>
    </ul>
  </div>
</div></section>

<section><div class="wrap split flip">
  <div>
    <h2>Ready for exam day</h2>
    <p>The closer a paper gets, the more the plan is about that paper. In the last 10 days, its subject gets most of your time and its own topics come first, refreshers and past papers included.</p>
    <ul class="ticks">
      <li>Mocks and exams pull refreshers forward, so nothing is cold on the day.</li>
      <li>Past papers join the plan in the spring. Enter your marks, and the topics that cost you marks come back sooner.</li>
      <li>The evening before every mock and exam: a checklist for the time and room, pens, calculator, water and sleep.</li>
      <li>Your exam dates and results day in your phone’s calendar, with a reminder the evening before.</li>
      <li>Results day ready: add your grades and keep them with your revision history.</li>
    </ul>
  </div>
  {shot('examday', 1800, 1572, "Road to 9 the evening before Biology Paper 1: a checklist with the first two items ticked, and the final run-in counting down to the next four papers")}
</div></section>

<section><div class="wrap">
  <h2>Small things that help</h2>
  <div class="feats">
    <div class="card"><h3>Reminders, only if you want them</h3><p>Off until you switch them on. One a day at the time you pick, only on study days, and only if you haven’t studied yet.</p></div>
    <div class="card"><h3>An app on your home screen</h3><p>Add Road to 9 to your phone in a few taps, with no app store. It works offline too.</p></div>
    <div class="card"><h3>Carry on where you stopped</h3><p>Closed the tab or changed device in the middle of a session? It’s waiting, with the timer paused.</p></div>
    <div class="card"><h3>Study alongside friends</h3><p>Make a small group. See who’s studying now, join in with one tap, and see who’s good at a topic. You choose what to share.</p></div>
    <div class="card"><h3>See where your time goes</h3><p>Hours per subject, the month at a glance, and every day’s sessions with one tap.</p></div>
    <div class="card"><h3>Choose what you’re in the mood for</h3><p>Tap any topic in today’s plan to see it first, or add another by subject and how hard you want it. The plan adapts.</p></div>
  </div>
</div></section>
<section><div class="wrap narrow"><div class="cta" style="margin-top:0"><h2>Try it before you join</h2><p>Take a test drive: open the planner of Sam, a made-up student, finish a session and watch the plan change. When you’re ready, ask a friend for an invite or email <a href="mailto:hello@roadto9.com">hello@roadto9.com</a>.</p>
    <div class="btns" style="margin-top:20px"><a class="btn primary" href="/demo/">Take a test drive</a><a class="btn" href="/questions.html#join">How to get an invite</a></div></div></div></section>
'''
    return page('/features.html', 'Features · Road to 9 GCSE revision planner',
                'What Road to 9 does: a daily GCSE revision plan, five-colour ratings, sessions on several topics, AI prompts from your spec, progress, mocks and exam days.', body)


def questions():
    ids = {'Can I try it first?': 'try', 'How do I join?': 'join'}
    faq_html = ''.join(f'<details{f" id={ids[q]}" if q in ids else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
    # /questions.html#join (the test drive's "Get an invite") opens that answer
    faq_html += "<script>(function(){function f(){var d=location.hash&&document.getElementById(location.hash.slice(1));if(d&&d.tagName==='DETAILS'){d.open=true;d.scrollIntoView()}}f();addEventListener('hashchange',f)})();</script>"
    faq_ld = {'@context': 'https://schema.org', '@type': 'FAQPage',
              'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}
    body = f'''
<div class="wrap narrow prose"><p class="crumbs"><a href="/">Home</a> › Questions</p>
  <h1>Questions</h1>
  <div class="faq">{faq_html}</div>
  <div class="cta"><h2>Something else?</h2><p>Email <a href="mailto:hello@roadto9.com">hello@roadto9.com</a>. Or take a test drive and look around: there is nothing to sign up for.</p>
    <div class="btns" style="margin-top:20px"><a class="btn primary" href="/demo/">Take a test drive</a></div></div></div>
'''
    return page('/questions.html', 'Questions about Road to 9 · GCSE revision planner',
                'Is Road to 9 free, how do I join, which exam boards does it cover, what happens to my data, does it use AI? Short answers.', body, jsonld=[faq_ld])


def subjects_index():
    body = f'''
<div class="wrap">
  <p class="crumbs"><a href="/">Home</a> › Subjects</p>
  <h1>GCSE subjects and exam boards</h1>
  <p class="lead muted" style="max-width:680px;font-size:18px">Every subject in Road to 9 follows one exam board's specification. Open a subject to see all of its topics, with links to the official specification and past papers.</p>
  {subjects_grid()}
  <section class="split" style="padding:96px 0 0">
    <div>
      <h2>Pick the ones you take</h2>
      <ul class="ticks">
        <li>Tap a subject, pick your exam board, and it joins your list. Only those are planned.</li>
        <li>Change them any time; your ratings for a subject stay if you add it back.</li>
        <li>Topics your school doesn't teach can be switched off one by one.</li>
      </ul>
    </div>
    {shot('pick', 1620, 2076, "Choosing subjects in Road to 9's settings: the subjects taken as a list with their exam boards, and all the others as buttons below")}
  </section>
  <div class="cta"><h2>Your subject isn't here?</h2><p>We add boards that students ask for. Email <a href="mailto:hello@roadto9.com">hello@roadto9.com</a> with the board and course code.</p></div>
</div>
<div style="height:72px"></div>'''
    return page('/subjects/', 'GCSE and IGCSE subjects and exam boards · Road to 9',
                f'The {len(SUBJ)} GCSE and International GCSE subjects in Road to 9, from Edexcel, AQA, OCR and Eduqas, with every topic listed.',
                body, active='/subjects/')


def tag(c):
    return f'<span class="tag">{KIND_TAG[c["k"]]}</span>' if c.get('k') in KIND_TAG else ''


def subject_page(sid):
    s = SUBJ[sid]
    name, code, slug, pp = QUAL[sid]
    n, p = counts(sid)
    secs = []
    for t in topics(sid):
        if not secs or secs[-1][0] != t['sec']:
            secs.append((t['sec'], []))
        secs[-1][1].append(t)
    sec_html = ''.join(
        f'<div class="sec"><h2>{e(sec)}</h2><ol class="topics">' + ''.join(
            f'<li><span class="n">{e(t["g"])}{tag(t)}</span>'
            f'<span class="c">{t["pts"]} spec point{"s" if t["pts"] != 1 else ""}</span></li>' for t in cards) + '</ol></div>'
        for sec, cards in secs)
    groups = [g for g in s.get('opts', []) if g.get('books')]
    what = s.get('what', 'books')
    shown = [re.sub(r', c?\d{4}–c?\d{4}$', '', b['l']) for g in groups for b in g['c'] if b.get('had')]
    num = {1: 'pick one', 2: 'pick two', 4: 'pick four'}
    books = '' if not groups else ('<div class="sec"><h2>Pick your material</h2><p class="muted">Section B is about the material your school specialises in. In Road to 9 you pick yours, or more than one, '
        'and the Section B topics change to match. The list below shows the general version.</p><ul><li>' + '</li><li>'.join(e(b['l']) for g in groups for b in g['c']) + '</li></ul></div>') if what == 'materials' else (f'<div class="sec"><h2>Pick your {what}</h2><p class="muted">Schools choose different ones. In Road to 9 you pick yours, and only those go into your plan. '
        + ('The list below shows the topics of all of them.' if s.get('listall') else f'Each has its own topics; the list below shows {e(", ".join(shown[:-1]))} and {e(shown[-1])} as an example.') + '</p><ul>' + ''.join(
        f'<li><b>{e(g.get("h", g["g"]))}</b> ({e(g["w"])}, {num[g["n"]]}): ' + '; '.join(e(b['l'] + (f' ({b["by"]})' if what == 'options' and b.get('by') and g['n'] > 1 else '')) for b in g['c']) + '</li>' for g in groups) + '</ul></div>')
    title = f'{name} ({code}) revision checklist'
    crumbs_ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Subjects', 'item': SITE + '/subjects/'},
        {'@type': 'ListItem', 'position': 3, 'name': s['name'], 'item': f'{SITE}/subjects/{slug}.html'}]}
    body = f'''
<div class="wrap narrow">
  <p class="crumbs"><a href="/">Home</a> › <a href="/subjects/">Subjects</a> › {e(s["name"])}</p>
  <h1>{e(name)} ({code})</h1>
  <p class="lead muted" style="font-size:18px;margin:0">Every topic of the course, grouped the way the specification is. Use it as a checklist, or let Road to 9 turn it into a daily plan.</p>
  {f'<p class="muted" style="margin:10px 0 0">{e(s["note"].rstrip("."))}.</p>' if s.get('note') else ''}<ul class="facts"><li><b>{len(secs)}</b>sections</li><li><b>{n}</b>topics</li><li><b>{p}</b>spec points</li></ul>
  <div class="links"><a class="btn small" href="{e(s["spec"])}" rel="noopener">Official specification</a><a class="btn small" href="{e(pp)}" rel="noopener">Past papers and mark schemes</a></div>
  {books}{sec_html}
  <div class="sec"><h2>How to revise {e(s["name"])} with this list</h2>
    <ol>
      <li>Rate each topic honestly, from very weak to very strong (one tap each; the spec points come after the first session on a topic).</li>
      <li>Revise the weakest topics first, one topic per session.</li>
      <li>Come back to each topic a day later, then a few days later, then a week or two later. Try to recall it before you look.</li>
      <li>From the spring, do full past papers and go back to the topics that cost you marks.</li>
    </ol>
    <p class="muted">Not studying some of these topics? Schools choose different options in some subjects. In Road to 9 you switch those topics off and they leave your plan.</p>
  </div>
  <div class="sec"><h2>{e(s["name"])} in Road to 9</h2>
    <p class="muted">The same topics on one page. Tap one to see how your past ratings went, when it comes back, your to-dos, your journal and every spec point coloured by how well you know it. For any topic you can copy a ready-made prompt that turns the AI you use into a tutor, a quiz or an examiner for this course.</p>
    {shot('subjects/' + sid, *SUBJ_PICS[sid], f'{s["name"]} in Road to 9: the list of topics with their colours, and one topic open with its past ratings, to-do, journal and spec points')}
    <p class="small muted">With made-up ratings from the test drive.</p>
  </div>
  <div class="cta"><h2>Let Road to 9 plan it for you</h2><p>Rate the spec points once, and every day you get a short list of sessions for {e(s["name"])} and your other subjects, weakest first, with refreshers before you forget.</p>
    <div class="btns"><a class="btn primary" href="/demo/">Take a test drive</a><a class="btn" href="/how.html">How it works</a></div></div>
</div>
<div style="height:72px"></div>'''
    return page(f'/subjects/{slug}.html', f'{title} · Road to 9',
                f'All {n} topics and {p} spec points of {name} ({code}), as a revision checklist, with links to the official specification and past papers.',
                body, active='/subjects/', jsonld=[crumbs_ld])


def parents():
    body = '''
<div class="wrap narrow prose">
  <p class="crumbs"><a href="/">Home</a> › For parents and teachers</p>
  <h1>For parents and teachers</h1>
  <p class="lead">Planning revision across nine or ten GCSE subjects is a lot for a teenager. Road to 9 takes the specification of each of their courses, asks them to rate what they know, and turns that into a calm daily plan: what to revise today, and when to come back to it.</p>
  <p>It is the student’s own space. There is no parent login or dashboard: the plan works best when students rate themselves honestly, without feeling watched.</p>

  <h2>What it does</h2>
  <ul class="ticks">
    <li>The student rates every topic of their subjects with one tap, from very weak to very strong, and its spec points after the first session on it.</li>
    <li>Each day it suggests a short list of revision sessions, weakest topics first, within the time the student says they have.</li>
    <li>Topics come back as short refreshers at growing gaps, the way memory research recommends, and past papers join in the spring.</li>
    <li>It measures confidence, never grades: students rate how well they know each topic. There are no target grades and no predicted grades, and a high confidence is not a promise of a high grade.</li>
    <li>Students can choose how confident they want to be in each subject, and the plan aims for that. They can also record mock, practice paper and exam results.</li>
    <li>In the last 10 days before each exam paper, its topics come first, and the evening before there is a short checklist.</li>
    <li>Students can cover several topics of a subject in one session, for example for a test they set themselves.</li>
    <li>If the student switches it on, one reminder a day at a time they choose, only on study days and only if they haven't studied yet.</li>
  </ul>
  ''' + shot('week', 1960, 1240, "The next four days in Road to 9: each day lists its revise sessions and short refreshers, with the time they add up to at the bottom") + '''

  <h2>What it doesn't do</h2>
  <ul class="ticks no">
    <li>No ads, and no selling or sharing of data.</li>
    <li>No messaging, comments or public profiles, so strangers can't make contact through it.</li>
    <li>No streaks, points or league tables, and no comparing students with each other.</li>
    <li>No tracking cookies or analytics.</li>
  </ul>

  <h2>Where AI comes in</h2>
  <p>No AI runs inside Road to 9, and we send nothing to any AI company. The plan is worked out from the student's own ratings with fixed rules.</p>
  <p>Many students already revise with tools like ChatGPT, Claude or Gemini. Practise with AI helps them do it well: it gives them a prompt to copy, made from their exam board's spec points, that asks the AI to explain a topic, quiz them or set exam-style questions one at a time and wait for their answer. The prompt has the topics and how confident the student feels, never their name. We tell students that AI can mark wrongly or make things up, and that AI tools have their own age rules, some of which need a parent's permission under 18. It is optional, and the plan works just as well without it.</p>

  <h2>What we keep</h2>
  <p>An email address for sign-in links, an optional first name, and the planner itself: subjects, ratings, sessions, notes, exam dates, targets, and mock, practice paper and exam results. Nobody else can read a student's planner. We can see account details, like when someone last signed in, and any problem a student reports to us, but never what is in their planner. Students can download or delete everything in Settings at any time, and accounts unused for 12 months are deleted after a warning email. The <a href="/privacy.html">privacy note</a> has the details, including <a href="/privacy.html#safety">how we checked the risks</a>.</p>

  ''' + shot('data', 1620, 410, "Road to 9's Settings: buttons to download a readable copy of everything Road to 9 keeps, or a data file") + '''

  <h2>Age and consent</h2>
  <p>Road to 9 is for students aged 13 and over. When they join, students under 18 confirm that a parent or carer knows they are using it. There is no parent view: the plan belongs to the student, which helps them be honest about what they don't know yet.</p>

  <h2>Study groups</h2>
  <p>Students can make a small study group with friends using a code they share in person. Inside a group they can choose to show that they are studying right now (the subject and topic, never for how long), how they are feeling today, picked from six fixed choices such as tired or motivated, and which topics they could help with. A friend who sees someone studying a subject they take can press Join in to start the same topic on their own screen. While the app is open, the header shows which friends are studying right now. All of this is off until they switch it on, and there is still no messaging or free text. Target grades and results are never shared.</p>

  ''' + shot('groupstatus', 1520, 1034, "A study group in Road to 9: Ana is studying Biology and feeling motivated, with a Join in button, Maya is tired, and Leo shares nothing right now").replace('class="shot"', 'class="shot narrow"') + '''

  ''' + shot('privacy', 2160, 922, "Road to 9's Groups page: showing when you're studying, how you're feeling and what you can help with are all switched off until you turn them on") + '''

  <h2>See it for yourself</h2>
  <p>Take a <a href="/demo/">test drive</a>: open the planner of Sam, a made-up student, right in your browser. Nothing to sign up for, and nothing you do is saved.</p>
  ''' + shot('h-phone', 780, 1560, "Road to 9 on a phone: a topic with its spec point and the running timer, everything around it dark").replace('class="shot"', 'class="shot phone"') + '''

  <h2>Who we are</h2>
  <p>Road to 9 started as a dad building a revision plan for his son's GCSEs. It worked well enough that his son's friends wanted it too. It is run by Schmittat Ltd (company no. 09452378), registered with the Information Commissioner's Office. It is free for students taking GCSEs in 2027. Questions or worries: <a href="mailto:hello@roadto9.com">hello@roadto9.com</a>.</p>
</div>'''
    return page('/parents.html', 'For parents and teachers · Road to 9 GCSE revision planner',
                'What Road to 9 does for GCSE students, what data it keeps, and how it keeps students safe: no ads, no messaging, no tracking.',
                body, active='/parents.html')


HAND = [('how', 'How Road to 9 works · GCSE revision planning', 'How Road to 9 plans GCSE revision: rate every spec point, revise each topic once, then short refreshers at growing gaps before you forget. The science behind it.', '/how.html'),
        ('whats-new', 'What’s new · Road to 9 GCSE revision planner', 'What has changed in Road to 9, the GCSE revision planner: new features and improvements for students, newest first.', None),
        ('terms', 'Terms of use · Road to 9', 'The terms of use for Road to 9, the GCSE revision planner run by Schmittat Ltd.', None),
        ('privacy', 'Privacy · Road to 9', 'What Road to 9 keeps about students, why, who can see it and how to delete it. Written for teenagers.', None)]


def hand(name, title, desc, active):
    content = (root / 'src' / 'pages' / f'{name}.html').read_text(encoding='utf-8')
    content = content.split('-->', 1)[1] if content.startswith('<!--') else content
    cta = ('<div class="cta"><h2>See it for yourself</h2><p>Take a test drive: open the planner of Sam, a made-up student, right in your browser. '
           'Nothing to sign up for, and nothing you do is saved.</p><div class="btns"><a class="btn primary" href="/demo/">Take a test drive</a></div></div>')
    return page(f'/{name}.html', title, desc, f'<div class="wrap narrow prose">\n{content}{cta}</div>', active=active)


def demo_redirect():
    d = root / 'demo'; d.mkdir(exist_ok=True)
    (d / 'index.html').write_text('<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
        '<title>Road to 9 · Test drive</title><meta http-equiv="refresh" content="0;url=/app/?demo">'
        '<script>location.replace("/app/?demo")</script></head><body><a href="/app/?demo">Open the test drive</a></body></html>\n', encoding='utf-8')


def not_found():
    body = '''
<div class="wrap narrow prose" style="padding-top:72px">
  <h1>That page isn't here</h1>
  <p class="lead">It may have moved. Your planner is at <a href="/app/">roadto9.com/app</a>.</p>
  <div class="btns"><a class="btn primary" href="/">Road to 9 home</a><a class="btn" href="/subjects/">Subjects</a></div>
</div>'''
    return page('/404.html', 'Page not found · Road to 9', 'This page could not be found.', body, index=False)


pages = [home(), features(), questions(), subjects_index(), *[subject_page(s) for _, ids in GROUPS for s in ids], parents(), *[hand(*h) for h in HAND]]
not_found()
demo_redirect()
urls = ''.join(f'<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod></url>' for p in pages)
(root / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding='utf-8')
(root / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /admin.html\n\nSitemap: {SITE}/sitemap.xml\n', encoding='utf-8')
print('site:', len(pages), 'pages in the sitemap')
