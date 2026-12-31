"""Exam options the student picks (AQA and Edexcel History, AQA Religious Studies): adds the missing ones to data/curriculum.json.
A choice is (label, description, prefix of the topics it already has) or (label, description, code, [(section, [(topic, [points])])]).
Topics that already exist keep their ids, because students have rated them; new ids are <subject>-<code>.<number>.
Summaries in our own words from the official specifications; codes are ours where the board doesn't number its points."""
import json, pathlib
F = pathlib.Path(__file__).resolve().parents[2] / 'data' / 'curriculum.json'

def build(sid, optv, groups, rest, rename=None, note=None, what='options', seq=False, sec=None):
    """groups: (name, where, n, extra, choices); rest: prefixes of the topics everyone has, which come last.
    seq: points numbered straight through (RAJ1, RAJ2, ...) and a topic is called after its first one, as in the English subjects.
    sec: new section names for existing topics. A topic is (name, points) or (name, points, kind)."""
    d = json.loads(F.read_text(encoding='utf-8')); s = next(x for x in d if x['id'] == sid)
    old = {c['id']: c for c in s['cards']}
    made, cards, opts, new = set(), [], [], 0
    for name, where, n, extra, choices in groups:
        g = {'g': name, 'w': where, 'n': n, 'books': 1, **extra, 'c': []}
        for ch in choices:
            more = {}
            if isinstance(ch[-1], dict): more, ch = ch[-1], ch[:-1]
            if len(ch) == 3:                                   # already in the app
                pre = (ch[2],) if isinstance(ch[2], str) else tuple(ch[2])
                cs = [c for i, c in old.items() if i.startswith(tuple(f'{sid}-{p}' for p in pre))]; more['had'] = 1
            else:
                cs, k, m = [], 0, 0
                for name2, topics in ch[3]:
                    for t, pts, *kind in topics:
                        k += 1; tid = f'{ch[2]}{m + 1}' if seq else f'{ch[2]}.{k}'
                        ps = [{'c': f'{ch[2]}{m + j}' if seq else f'{tid}.{j}', 't': p} for j, p in enumerate(pts, 1)]; m += len(pts)
                        cs.append({'id': f'{sid}-{tid}', 'g': t, 'n': t, 'sec': name2, 'k': kind[0] if kind else 'text' if seq else 'content', 'p': ps})
                new += len(cs)
            assert cs, (sid, ch[0])
            g['c'].append({'l': ch[0], 'by': ch[1], 'ids': [c['id'] for c in cs], **more}); cards += cs
        opts.append(g)
    cards += [c for i, c in old.items() if i.startswith(tuple(f'{sid}-{p}' for p in rest))]
    for i, (name, pts) in (rename or {}).items():
        c = next(c for c in cards if c['id'] == f'{sid}-{i}'); c['g'] = c['n'] = name
        if pts: assert len(pts) == len(c['p']), i; c['p'] = [{'c': p['c'], 't': t} for p, t in zip(c['p'], pts)]
    for i, x in (sec or {}).items(): next(c for c in cards if c['id'] == f'{sid}-{i}')['sec'] = x
    ids = [c['id'] for c in cards]
    assert len(ids) == len(set(ids)), 'double id'
    lost = [i for i in old if i not in ids]; assert not lost, lost    # no topic a student may have rated ever disappears
    for c in cards:
        assert c['n'] and c['p'] and all(p['t'] and '—' not in p['t'] for p in c['p']), c['id']
    s['cards'], s['opts'], s['optv'] = cards, opts, optv
    if what: s['what'] = what
    if note is not None: s.pop('note', None)
    F.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(sid, len(cards), 'topics,', new, 'from this file;', [(g['g'], [(c['l'], len(c['ids'])) for c in g['c']]) for g in opts])
