"""English Literature, Edexcel International GCSE 4ET1: a choice of books (specification Issue 3, August 2025).
Adds the other set texts to the subject in data/curriculum.json and writes its book groups (`opts` with `books`).
Summaries in our own words; no quotations. Run in this folder: python3 s_lit4et1.py, then python3 tools/build.py.
Topics that already exist (Things Fall Apart, An Inspector Calls, Macbeth, poetry) are left exactly as they are: students have rated them."""
import json, pathlib
F = pathlib.Path(__file__).resolve().parents[2] / 'data' / 'curriculum.json'
P, D, H = 'Paper 1 Section C: {} (closed book)', 'Paper 2 Section A: {} (open book)', 'Paper 2 Section B: {} (open book)'
QUOTES = ('Key quotes (closed book)', ['Learn 20 short quotes across characters and themes, with what each shows'])
ESSAY_P = ('Essay practice (40 marks)', ['Timed plan and essay; balance AO1 response with AO4 context'], 'skill')
ESSAY_D = ('Essay practice (30 marks)', ['Whole-text essay, no extract: plan fast, use the text to find evidence'], 'skill')
ESSAY_H = ('Essay practice (30 marks)', ['Whole-text essay: AO1, AO2 and AO4 roughly equal'], 'skill')

# code, title, author, topics as (name, [points]) or (name, [points], kind)
PROSE = [
 ('OMM', 'Of Mice and Men', 'John Steinbeck', [
  ('Plot: chapters 1 to 3', ["The pool by the river, the bunkhouse, the dream of the farm, Candy's dog, the fight with Curley"]),
  ('Plot: chapters 4 to 6', ["Crooks's room, Curley's wife in the barn, the hunt, back at the river, the ending"]),
  ('George and Lennie', ['Friendship and responsibility: what each one gives the other', 'How the ending is prepared from the first chapter']),
  ('Other characters', ["Candy, Crooks and Curley's wife: age, race, gender and being alone", 'Slim, Curley and Carlson: who has power on the ranch']),
  ('Themes', ['Loneliness, friendship, the American Dream, power and weakness, prejudice, fate']),
  ('Context (AO4, 20 marks)', ['The Great Depression, the Dust Bowl and migrant workers in California', 'Attitudes to race, women, old age and disability in 1930s America']),
  QUOTES, ESSAY_P]),
]
DRAMA = []
HERITAGE = []

def cards(sec, code, title, topics):
    out = []
    for i, t in enumerate(topics, 1):
        name, pts, kind = (*t, 'text')[:3]
        out.append({'id': f'englit-{code}{i}.1', 'g': name, 'n': name, 'sec': sec.format(title), 'k': kind,
                    'p': [{'c': f'{code}{i}.{j}', 't': x} for j, x in enumerate(pts, 1)]})
    return out

d = json.loads(F.read_text(encoding='utf-8')); s = next(x for x in d if x['id'] == 'englit')
kept = {c: [x for x in s['cards'] if x['id'].startswith(f'englit-{c}')] for c in ('TFA', 'AIC', 'MAC')}
first = [x for x in s['cards'] if x['id'].startswith(('englit-P1A', 'englit-P1B'))]
def group(name, where, sec, books, old, coursework=False):
    items = [(t, a, cards(sec, c, t, topics)) for c, t, a, topics in books] + [old]
    items.sort(key=lambda b: b[0].lower().removeprefix('the '))
    g = {'g': name, 'w': where, 'n': 1, 'books': 1, 'c': [{'l': t, 'by': a, 'ids': [x['id'] for x in cs]} for t, a, cs in items]}
    if coursework: g['cw'] = 1
    return g, [x for _, _, cs in items for x in cs]
G = [group('Modern prose', 'Paper 1 Section C', P, PROSE, ('Things Fall Apart', 'Chinua Achebe', kept['TFA'])),
     group('Modern drama', 'Paper 2 Section A', D, DRAMA, ('An Inspector Calls', 'J B Priestley', kept['AIC']), True),
     group('Literary heritage', 'Paper 2 Section B', H, HERITAGE, ('Macbeth', 'William Shakespeare', kept['MAC']), True)]
s['cards'] = first + [x for _, cs in G for x in cs]
s['opts'] = [g for g, _ in G]
ids = [c['id'] for c in s['cards']]
assert len(ids) == len(set(ids)) and all(kept.values()) and len(first) == 6
assert not any('—' in p['t'] for c in s['cards'] for p in c['p'])
F.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print([(g['g'], [(c['l'], len(c['ids'])) for c in g['c']]) for g in s['opts']], len(ids), 'topics')
