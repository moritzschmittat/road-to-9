"""AQA GCSE Geography 8035: the optional sections with the picker (hot deserts or cold environments, two UK landscapes, one resource).
All topics were in the app before; this only sets the groups. Run in this folder, then python3 tools/build.py."""
import json, pathlib
F = pathlib.Path(__file__).resolve().parents[2] / 'data' / 'curriculum.json'
WHERE = {'Living world': 'Paper 1, Section B', 'Physical landscapes in the UK': 'Paper 1, Section C', 'Resource management': 'Paper 2, Section C'}
d = json.loads(F.read_text(encoding='utf-8')); s = next(x for x in d if x['id'] == 'geog'); have = {c['id'] for c in s['cards']}
assert [g['g'] for g in s['opts']] == list(WHERE)
for g in s['opts']:   # the names stay: students' picks are saved under them
    g['w'], g['books'] = WHERE[g['g']], 1
    for c in g['c']:
        c['had'] = 1; assert set(c['ids']) <= have
s['optv'], s['what'], s['listall'] = 8, 'options', 1
F.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('geog', len(have), 'topics,', sum(len(c['ids']) for g in s['opts'] for c in g['c']), 'of them in options')
