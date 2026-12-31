"""OCR GCSE Latin J282 and Classical Greek J292: the Literature and Culture paper (06) and the picker for the two literature papers.
Topics and set texts for exams in 2027 and 2028 (OCR's fifth cycle; everything changes for 2029). The set texts came earlier and keep their ids.
Summaries in our own words; sources are named only. Run in this folder, then python3 tools/build.py."""
import json, pathlib
F = pathlib.Path(__file__).resolve().parents[2] / 'data' / 'curriculum.json'
SKILL = ('Literature and Culture: answering with sources', [
    'Short questions on the sources in the insert, some of them new to you',
    'Longer answers (6, 8 and 12 marks): use the insert and other sources you have studied',
    'Say how far a source can be trusted: who made it, when and why; argue both sides, then conclude'], 'skill')
LATIN = [('Literature and Culture (J282/06): Myths and Beliefs', [
   ('Roman gods', ['The twelve gods and what each was responsible for', 'What people expected from the gods and gave them', 'Sources: Livy 22.10, Ovid on Baucis and Philemon, the head of Minerva']),
   ('State religion', ['The Temple of Jupiter in Pompeii: what it looked like and what happened there', 'Sacrifices: who took part and in what order', 'Sources: the temple in Pompeii, Marcus Aurelius making a sacrifice']),
   ('Beliefs in the afterlife', ['Tombs in Pompeii: where they stood and what they show', 'What Romans believed happened after death', 'Sources: the tombs, Ovid’s Fasti 2, the epitaph of Mus']),
   ('Aeneas, Romulus and Remus', ['Aeneas leaves Troy', 'The visit to the underworld', 'Romulus and Remus found Rome', 'Sources: Ovid, Virgil’s Aeneid 6, Livy 1.4–6, Bernini’s statue, the she-wolf'])]),
  ('Literature and Culture (J282/06): The Romans in Britain', [
   ('The Roman army in Britain', ['How a camp or fort was laid out', 'Life in camp and training', 'Sources: fort plan, Chesters barracks, Vegetius, tombstones from Chester and Gloucester, Tacitus’ Agricola 12–16']),
   ('Roman roads', ['How a road was built', 'The main routes across Britain', 'Source: the map of Roman Britain']),
   ('Roman villas', ['The buildings of a villa and how they changed', 'The villa estate and the people who worked on it', 'Sources: plans of Lockleys, a winged-corridor villa and North Leigh; Columella']),
   ('Roman Bath (Aquae Sulis)', ['The layout of the bath complex', 'Bathing and religion: Sulis Minerva', 'Sources: Solinus, the Great Bath, the dedication to Sulis'])]), ('Exam skills', [SKILL])]
GREEK = [('Literature and Culture (J292/06): Athenian Society', [
   ('The Acropolis', ['The layout of the Acropolis', 'The Parthenon and the Propylaia', 'The role and importance of Athena', 'Sources: photograph and plan, Plutarch’s Pericles 12–13']),
   ('The people of Athens', ['Who could be a citizen', 'Metics: who they were and what they did', 'Slaves: work, treatment and value', 'Sources: Aristotle, Xenophon, inscriptions on metics and property, the shoemaker vase, Euripides']),
   ('Athenian democracy', ['The Ekklesia and the Boule', 'The law courts', 'Ostracism', 'Athenian pride in their democracy', 'Sources: Aristotle, Aristophanes’ Acharnians, court equipment and water clock, ostraka, Thucydides 2.36–38'])]),
  ('Literature and Culture (J292/06): The Olympic Games', [
   ('Preparation and organisation', ['The layout of Olympia', 'The Olympic truce', 'The officials: how they were chosen and what they did', 'Sources: plan of the sanctuary, Pausanias 5.9, the bronze discus']),
   ('Competing at Olympia', ['Who could compete and how athletes trained', 'Prizes and the glory of winning', 'Cheating', 'Sources: Isocrates, Pausanias 5.21, Pindar, vases of athletes']),
   ('The events', ['Running and chariot races', 'Wrestling, boxing and pankration', 'The pentathlon', 'Sources: Philostratos, Epictetus, the race in armour, Pausanias 5.8']),
   ('Religion at the games', ['The importance of Zeus', 'The temple of Zeus and Pheidias’ statue', 'Sacrifices and rituals during the games', 'Sources: Pausanias 5.24 and 5.10–11, Strabo, the temple in cross-section'])]), ('Exam skills', [SKILL])]
SETS = {
 'lat': (LATIN, '2027-05-18', '2027-06-07', '2027-06-11', {'Prose Literature A': 'Gellius and Pliny', 'Prose Literature B': 'Apuleius: Cupid and Psyche', 'Verse Literature A': 'Ovid: Pyramus and Thisbe', 'Verse Literature B': 'Virgil: Aeneid 2'}, 'Myths and Beliefs, The Romans in Britain'),
 'grk': (GREEK, '2027-05-24', '2027-06-08', '2027-06-14', {'Prose Literature A': 'Herodotus', 'Prose Literature B': 'Lysias: On the Murder of Eratosthenes', 'Verse Literature A': 'Homer: Odyssey 10', 'Verse Literature B': 'Euripides: Trojan Women'}, 'Athenian Society, The Olympic Games')}
d = json.loads(F.read_text(encoding='utf-8'))
for sid, (secs, prose, verse, culture, by, topics) in SETS.items():
    s = next(x for x in d if x['id'] == sid)
    old = [c for c in s['cards'] if not c['id'].startswith(f'{sid}-LC')]; new, k = [], 0
    for sec, cards in secs:
        for name, pts, *kind in cards:
            k += 1; new.append({'id': f'{sid}-LC{k}', 'g': name, 'n': name, 'sec': sec, 'k': kind[0] if kind else 'content', 'p': [{'c': f'LC{k}.{j}', 't': p} for j, p in enumerate(pts, 1)]})
    i = next(i for i, c in enumerate(old) if c['sec'] == 'Exam skills'); s['cards'] = old[:i] + new[:-1] + old[i:] + new[-1:]; assert old[-1]['sec'] == 'Exam skills' == new[-1]['sec']
    texts = {'Prose Literature A': 'PA', 'Prose Literature B': 'PB', 'Verse Literature A': 'VA', 'Verse Literature B': 'VB'}
    c = [{'l': l, 'by': by[l], 'ids': [x['id'] for x in old if x['id'].startswith(f'{sid}-{p}')], 'had': 1, 'paper': ['Prose literature', prose] if p[0] == 'P' else ['Verse literature', verse]} for l, p in texts.items()]
    c.append({'l': 'Literature and Culture', 'by': topics, 'ids': [x['id'] for x in new], 'paper': ['Literature and Culture', culture]})
    s['opts'] = [{'g': 'Set texts', 'h': 'Literature papers', 'w': 'Papers 2 to 6', 'n': 2, 'books': 1, 'c': c}]   # 'Set texts' is the name students' picks are saved under
    s['optv'], s['what'], s['listall'] = 7, 'options', 1   # listall: the website page lists the topics of every choice
    ids = [x['id'] for x in s['cards']]; assert len(ids) == len(set(ids)) and all(x['ids'] for x in c) and not any('—' in p['t'] for x in new for p in x['p'])
    print(sid, len(old), 'topics before,', len(new), 'new')
F.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
