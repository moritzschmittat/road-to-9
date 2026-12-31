"""AQA GCSE Design and Technology 8552: the specialist material (specification 3.2, at least one category or system).
Five topics of Section B depend on it. Until a student picks, the general ones from s_dt.py stay (`base`); after that the same five
topics for each material picked take their place, point for point, so the app can carry the ratings over to the first one.
Summaries in our own words. Run in this folder, then python3 tools/build.py."""
import json, pathlib
F = pathlib.Path(__file__).resolve().parents[2] / 'data' / 'curriculum.json'
BASE = ['3.2.4', '3.2.5a', '3.2.6', '3.2.8a', '3.2.9']
NAMES = ['sources and origins', 'using and working with it', 'stock forms and components', 'techniques and processes', 'finishes']
# label, short name in topics, code, then the points: sources (1), using (3), stock forms (1), techniques (3), finishes (1)
MATERIALS = [
 ('Papers and boards', 'Paper and board', 'PB', [
  ['Cellulose fibres from wood and grasses, and how they become paper; life cycle and recycling'],
  ['How properties suit the product: flyers and leaflets, card food packaging', 'Additives that keep moisture out', 'Cutting, creasing, scoring, folding and perforating'],
  ['Sheet, roll and ply; size, thickness, weight and colour; cartridge paper and corrugated card; fasteners, seals and bindings; calculating quantities and nesting'],
  ['Templates, reference points and tolerances; die cutting, perforating, folding, bonding', 'Making many: offset lithography and die cutting', 'Quality control: registration marks'],
  ['Printing, embossing and UV varnishing, for function and looks']]),
 ('Timber', 'Timber', 'TI', [
  ['From tree to usable wood: conversion and seasoning; how manufactured timbers are made; life cycle and recycling'],
  ['How properties suit the product: traditional children\'s toys, flat-pack furniture', 'Seasoning to lower the moisture content', 'Cutting, drilling, chiselling, sanding and planing'],
  ['Planks, boards and standard mouldings; length, width, thickness and diameter; woodscrews, hinges and knock-down fittings; calculating quantities and nesting'],
  ['Templates, jigs, reference points and tolerances; sawing, drilling, laminating, bonding', 'Making many: routing and turning', 'Quality control: checking size with a go/no-go fixture'],
  ['Painting, varnishing and tanalising, for function and looks']]),
 ('Metals', 'Metals', 'ME', [
  ['From ore to metal: extraction and refining; life cycle and recycling'],
  ['How properties suit the product: cooking utensils, hand tools', 'Annealing to soften metal so it can be shaped', 'Cutting, drilling, turning, milling, casting, brazing and welding'],
  ['Sheet, rod, bar and tube; length, width, thickness and diameter; rivets, machine screws, nuts and bolts; calculating quantities and cutting waste'],
  ['Templates, jigs, reference points and tolerances; shearing, drilling, bending, pressing, brazing, welding', 'Making many: milling and casting', 'Quality control: checking size with a depth stop'],
  ['Dip coating, powder coating and galvanising; preventing corrosion and oxidation']]),
 ('Polymers', 'Polymers', 'PO', [
  ['From crude oil to polymers: refining, fractional distillation and cracking; life cycle and recycling'],
  ['How properties suit the product: polymer seating, electrical fittings', 'UV stabilisers against sunlight', 'Cutting, drilling, casting, deforming, printing and welding'],
  ['Sheet, rod, powder, granules, foam and film; length, width, gauge and diameter; screws, nuts and bolts, hinges; calculating quantities and nesting'],
  ['Templates, jigs, reference points and tolerances; vacuum forming, drape forming, blow moulding, 3D printing', 'Making many: injection moulding and extrusion', 'Quality control: the right laser settings for accurate sizes'],
  ['Polishing, printing and vinyl decals, for function and looks']]),
 ('Textiles', 'Textiles', 'TX', [
  ['Fibres from animals, plants and chemicals; processing and spinning them into yarn; life cycle and recycling'],
  ['How properties suit the product: sportswear, furnishings', 'Flame retardants', 'Sewing, pleating, gathering, quilting and piping'],
  ['Yarns and fabrics; roll size, width, weight and ply; zips, press studs and Velcro; calculating quantities and laying out patterns'],
  ['Patterns, reference points and tolerances; cutting, sewing, bonding, batik, printing', 'Making many: weaving, dyeing and printing', 'Quality control: checking a repeating print against the original sample'],
  ['Printing, dyes and stain protection, for function and looks']]),
 ('Electronic and mechanical systems', 'Systems', 'SY', [
  ['AQA names no source for systems: learn the material your teacher chose, such as metals from ore or polymers from crude oil; life cycle and recycling'],
  ['How components suit the product: motor vehicles, domestic appliances', 'Photosensitive board for PCBs; anodising aluminium to harden its surface', 'Cutting, drilling and soldering'],
  ['Components sold by quantity, voltage and current rating: the E12 resistor series, dual in-line IC packages, PIC microcontrollers'],
  ['Templates, jigs, reference points and tolerances; drilling, soldering', 'Making many: pick and place assembly and flow soldering', 'Quality control: UV exposure, developing and etching times for PCBs'],
  ['PCB lacquer and lubrication']]),
]
d = json.loads(F.read_text(encoding='utf-8')); s = next(x for x in d if x['id'] == 'dt8552')
old = [c for c in s['cards'] if not c['id'].startswith(tuple(f'dt8552-{m[2]}.' for m in MATERIALS))]
base = [next(c for c in old if c['id'] == f'dt8552-{b}') for b in BASE]
new, choices = [], []
for label, short, code, groups in MATERIALS:
    ids = []
    for k, (b, name, pts) in enumerate(zip(base, NAMES, groups), 1):
        assert len(pts) == len(b['p']), (label, name)          # ratings are kept by position
        t = f'{short}: {"using and working with them" if k == 2 and short in ("Metals", "Polymers", "Textiles", "Systems") else name}'
        new.append({'id': f'dt8552-{code}.{k}', 'g': t, 'n': t, 'sec': f'Section B: {label}', 'k': 'content', 'p': [{'c': q['c'], 't': x} for q, x in zip(b['p'], pts)]})
        ids.append(new[-1]['id'])
    choices.append({'l': label, 'by': '', 'ids': ids})
i = old.index(base[-1]) + 1
s['cards'] = old[:i] + new + old[i:]
s['opts'] = [{'g': 'Specialist material', 'w': 'Section B', 'n': 1, 'books': 1, 'more': 1, 'base': [c['id'] for c in base], 'c': choices}]
s['optv'], s['what'] = 6, 'materials'
ids = [c['id'] for c in s['cards']]
assert len(ids) == len(set(ids)) and len(old) + len(new) == len(ids) and not any('—' in p['t'] for c in new for p in c['p'])
F.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print(len(old), 'topics before,', len(new), 'for', len(MATERIALS), 'materials')
