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
 ('TKM', 'To Kill a Mockingbird', 'Harper Lee', [
  ('Plot: Part One (chapters 1 to 11)', ['Maycomb, school and the Radley house, the gifts in the tree, the fire, the mad dog, Mrs Dubose']),
  ('Plot: Part Two (chapters 12 to 31)', ["Calpurnia's church, the night at the jail, the trial and verdict, Tom's death, the pageant and the attack, Boo Radley"]),
  ('Scout and Jem', ['What each of them learns, and how differently they take the verdict', 'Scout as narrator: an adult looking back through the eyes of a child']),
  ('Atticus and other characters', ['Atticus as father, lawyer and moral example, and how far he changes anything', 'Boo Radley and Tom Robinson; Bob and Mayella Ewell', 'Calpurnia, Miss Maudie, Aunt Alexandra and Dill']),
  ('Themes', ['Prejudice and justice, growing up, courage, innocence and the mockingbird, class, family']),
  ('Context (AO4, 20 marks)', ['Segregation and the Jim Crow laws in Alabama, the Great Depression', 'Written during the civil rights movement and published in 1960', 'What was expected of women and girls in the American South']),
  QUOTES, ESSAY_P]),
 ('TWR', 'The Whale Rider', 'Witi Ihimaera', [
  ('Plot: prologue, Spring and Summer', ["The legend of Kahutia Te Rangi, Kahu's birth and Koro's disappointment, her love for him, the ancient whale's memories"]),
  ('Plot: Autumn, Winter and the epilogue', ["Rawiri abroad and his return, Kahu's speech at school, the stone from the sea, the stranded whales, Kahu's ride, Koro understands"]),
  ('Kahu and Koro Apirana', ['Kahu: her love, her gift with whales, how she is overlooked', 'Koro: his duty to find a leader, why he rejects her, how he changes']),
  ('Other characters', ['Nanny Flowers, who stands up to Koro; Porourangi', 'Rawiri as narrator, and how his time away changes him', 'The ancient bull whale and the herd']),
  ('Themes', ['Tradition and change, gender and leadership, family love, people and nature, Māori identity, myth and reality']),
  ('Context (AO4, 20 marks)', ['Māori culture and beliefs: the legend of Paikea, the marae, chiefs and the eldest son', 'New Zealand in the 1980s: Māori language and land rights, nuclear testing in the Pacific']),
  QUOTES, ESSAY_P]),
 ('JLC', 'The Joy Luck Club', 'Amy Tan', [
  ("Plot: the mothers' stories (parts 1 and 4)", ["Suyuan's story as told by Jing-mei; An-mei, Lindo and Ying-ying in China and what they lost", 'Part 4: what the mothers want to pass on, and Jing-mei meeting her sisters']),
  ("Plot: the daughters' stories (parts 2 and 3)", ['Part 2, childhood: Waverly and chess, Jing-mei and the piano, Rose and Bing, Lena', 'Part 3, adults: marriages, work and arguments with their mothers']),
  ('The mothers', ['Suyuan Woo, An-mei Hsu, Lindo Jong, Ying-ying St. Clair: what each one survived and hopes for']),
  ('The daughters', ['Jing-mei (June) Woo, Rose Hsu Jordan, Waverly Jong, Lena St. Clair: how each one sees her mother']),
  ('Themes', ['Mothers and daughters, being Chinese and American, storytelling and language, sacrifice, fate and choice, strength']),
  ('Context (AO4, 20 marks)', ['China before 1949: family duty, arranged marriage, the war with Japan', 'Chinese immigrants and their children in San Francisco', 'Four parts of four stories, like the seats and rounds of mahjong']),
  QUOTES, ESSAY_P]),
 ('KAS', 'Klara and the Sun', 'Kazuo Ishiguro', [
  ('Plot: parts 1 to 3', ["Klara in the store, Josie chooses her, life at the house, the trip to the waterfall, Josie's illness, Klara's bargain in the barn"]),
  ('Plot: parts 4 to 6', ["The city, Mr Capaldi's portrait, the Cootings Machine, Klara asks the Sun again, Josie's recovery, the Yard"]),
  ('Klara and Josie', ['Klara as narrator: what she notices and what she gets wrong', 'Josie: illness, friendship, growing up and leaving']),
  ('Other characters', ['The Mother: love, guilt and the plan for a copy', "Rick and Miss Helen; Josie's father Paul; Melania Housekeeper; Manager"]),
  ('Themes', ['What makes a person unique, love and sacrifice, faith and hope, loneliness, technology, inequality']),
  ('Context (AO4, 20 marks)', ['Artificial intelligence and gene editing: hopes and fears in the 21st century', 'A near-future America: lifted children, people replaced at work, pollution', 'Published in 2021; the tradition of dystopian and science fiction']),
  QUOTES, ESSAY_P]),
 ('WLN', 'Western Lane', 'Chetna Maroo', [
  ('Plot: chapters 1 to 4', ["After Ma's death, training at Western Lane, Aunt Ranjan's offer, practising with Ged, choosing the tournament"]),
  ('Plot: chapters 5 to 8', ["The sisters' fight, Pa is hit by the ball, Ged stays away, Gopi goes to Edinburgh, the tournament in Durham and the ending"]),
  ('Gopi', ['Grief, silence and squash: how the game lets her think and feel', 'Gopi as narrator: what she sees and leaves unsaid']),
  ('Other characters', ['Pa: his grief and how he tries to guide his daughters', 'Mona and Khush: how each sister copes', 'Ged; Aunt Ranjan and Uncle Pavan']),
  ('Themes', ['Grief, family and sisterhood, silence and communication, sport and discipline, growing up, belonging']),
  ('Context (AO4, 20 marks)', ['A Gujarati Jain family in England in the 1980s: faith, food, language, community expectations', 'Squash and its real champions, above all Jahangir Khan']),
  QUOTES, ESSAY_P]),
]
DRAMA = [
 ('VFB', 'A View from the Bridge', 'Arthur Miller', [
  ('Plot and structure (Acts 1 and 2)', ["The cousins arrive, Eddie's jealousy, the end of Act 1 with the chair, the phone call, the arrest, the final fight"]),
  ('Eddie and Catherine', ['Eddie: protective uncle, jealousy he cannot admit, his name and honour', 'Catherine: from girl to woman, torn between Eddie and Rodolpho']),
  ('Beatrice, Marco, Rodolpho and Alfieri', ['Beatrice, who sees the truth first; Marco and Rodolpho as contrasts', 'Alfieri: lawyer, narrator and chorus']),
  ('Themes', ['Honour and loyalty, justice and the law, love and desire, masculinity, immigration, community']),
  ('Dramatic methods (AO2)', ["Alfieri's speeches and Greek tragedy, stage directions, the set, silences, props such as the chair, how tension builds"]),
  ESSAY_D]),
 ('CID', 'The Curious Incident of the Dog in the Night-Time', 'Mark Haddon, adapted by Simon Stephens', [
  ('Plot and structure (Parts One and Two)', ["Wellington's death, the investigation, the hidden letters, the journey to London, the maths exam, the ending"]),
  ('Christopher', ['How he sees the world, what he is brilliant at and what he finds hard', 'Truth, trust and how far he comes by the end']),
  ('Ed, Judy, Siobhan and other characters', ['Ed and Judy: love, mistakes and lies', 'Siobhan as teacher and narrator; Mrs Alexander, Mr and Mrs Shears']),
  ('Themes', ['Truth and lies, difference, family, independence and courage, order and chaos']),
  ('Dramatic methods (AO2)', ["Siobhan reading Christopher's book, the play within the play, ensemble and movement, sound and light, short scenes and time shifts"]),
  ESSAY_D]),
 ('KIN', 'Kindertransport', 'Diane Samuels', [
  ('Plot and structure (Acts 1 and 2)', ["Eva leaves Hamburg, life with Lil in Manchester, Faith finds the boxes, Helga comes back, mother and daughter in both times"]),
  ('Eva and Evelyn', ['One person, two actors: how Eva becomes Evelyn and what she leaves behind', 'Guilt, fear and the need to forget']),
  ('Helga, Lil, Faith and the Ratcatcher', ['Mothers and daughters: Helga and Eva, Lil and Eva, Evelyn and Faith', 'The Ratcatcher, and the officials played by the same actor']),
  ('Themes', ['Separation, identity, memory and denial, mothers and daughters, survival and guilt, belonging']),
  ('Dramatic methods (AO2)', ['Past and present on stage at once, the storage room, boxes, letters and toys, the Ratcatcher story and music, German and English']),
  ESSAY_D]),
 ('DKH', "Death and the King's Horseman", 'Wole Soyinka', [
  ('Plot and structure (five scenes)', ["Elesin at the market, the Pilkingses in their costumes, the ritual, the ball and Olunde's return, the cell and the ending"]),
  ('Elesin and Olunde', ['Elesin: love of life, pride and the duty he fails', 'Olunde: between two cultures, and why he acts']),
  ('Iyaloja, the Pilkingses and other characters', ['Iyaloja and the Praise-Singer as voices of the community', 'Simon and Jane Pilkings: how much each of them understands; Amusa and Joseph']),
  ('Themes', ['Duty and honour, life and death, tradition, colonialism and misunderstanding, fathers and sons, sacrifice']),
  ('Dramatic methods (AO2)', ['Drumming, song and dance, proverbs and imagery, costume, contrasts between the market and the residency, features of tragedy']),
  ESSAY_D]),
]
HERITAGE = [
 ('RAJ', 'Romeo and Juliet', 'William Shakespeare', [
  ('Plot: Acts 1 and 2', ["The street fight, the Capulet party, the balcony, Friar Lawrence's plan, the secret wedding"]),
  ('Plot: Acts 3 to 5', ["Mercutio and Tybalt, Romeo's exile, Capulet's anger, the potion, the tomb, peace between the families"]),
  ('Romeo', ['From Rosaline to Juliet: love, impulse and despair']),
  ('Juliet', ['From obedient daughter to making her own choices; how alone she becomes']),
  ('Friar Lawrence, the Nurse and other characters', ['Friar Lawrence and the Nurse: who helps, who harms, how far each is to blame', 'Mercutio, Tybalt, Benvolio, Paris and the parents']),
  ('Themes', ['Love, conflict and family honour, fate and choice, youth and age, haste, life and death']),
  ('Context (AO4)', ['Marriage and the power of fathers, honour and duelling, belief in fate and the stars, religion']),
  ESSAY_H]),
 ('MOV', 'The Merchant of Venice', 'William Shakespeare', [
  ('Plot: Acts 1 to 3', ["The bond, the caskets and the suitors, Jessica leaves, Antonio's ships, Bassanio chooses"]),
  ('Plot: Acts 4 and 5', ['The trial, Portia in disguise, what happens to Shylock, the rings, Belmont']),
  ('Shylock', ['Villain or victim: how he is treated, what he wants and what he loses']),
  ('Portia', ["Her father's will, her intelligence, the disguise, and how fair she is"]),
  ('Antonio, Bassanio, Jessica and other characters', ['Antonio and Bassanio: friendship, money and risk', 'Jessica and Lorenzo; Gratiano, Nerissa and Launcelot Gobbo']),
  ('Themes', ['Justice and mercy, prejudice, money and love, appearance and reality, friendship, promises']),
  ('Context (AO4)', ["How Jewish people were treated in Shakespeare's time, lending money for interest, Venice as a trading city, women and marriage"]),
  ESSAY_H]),
 ('PAP', 'Pride and Prejudice', 'Jane Austen', [
  ('Plot: chapters 1 to 23', ["The Meryton ball, Jane ill at Netherfield, Wickham's story, Mr Collins proposes, Charlotte's choice"]),
  ('Plot: chapters 24 to 42', ["Bingley gone, the visit to Hunsford, Darcy's first proposal and his letter, Lydia goes to Brighton"]),
  ('Plot: chapters 43 to 61', ["Pemberley, Lydia and Wickham, Lady Catherine's visit, two engagements"]),
  ('Elizabeth and Darcy', ['How each misjudges the other, and how each one changes', 'Turning points: the letter and Pemberley']),
  ('Other characters', ['Mr and Mrs Bennet; Jane and Bingley; Lydia and Wickham', 'Mr Collins, Charlotte Lucas and Lady Catherine de Bourgh']),
  ('Themes', ['Pride and prejudice, love and marriage, class, money, reputation, family']),
  ('Context (AO4)', ['Marriage and money for women in Regency England, entailed estates, class and manners, the militia']),
  ESSAY_H]),
 ('GEX', 'Great Expectations', 'Charles Dickens', [
  ("Plot: chapters 1 to 19", ['The convict on the marshes, the forge, Satis House and Estella, the news of the fortune']),
  ("Plot: chapters 20 to 39", ["London, Mr Jaggers and Wemmick, Herbert, Pip ashamed of Joe, the benefactor's return"]),
  ("Plot: chapters 40 to 59", ["Magwitch's story, Miss Havisham and the fire, Orlick, the escape on the river, Pip and Joe, the ending"]),
  ('Pip', ['Ambition, shame and guilt; how the older Pip judges his younger self']),
  ('Other characters', ['Joe and Mrs Joe, Biddy, Magwitch', 'Miss Havisham and Estella; Jaggers, Wemmick, Herbert, Orlick and Compeyson']),
  ('Themes', ['Class and ambition, being a gentleman, crime and guilt, love and rejection, money, loyalty']),
  ('Context (AO4)', ['Class and social mobility in Victorian England, prisons and transportation to Australia, London, education', 'First published in weekly parts: cliffhangers, and two versions of the ending']),
  ESSAY_H]),
 ('TSL', 'The Scarlet Letter', 'Nathaniel Hawthorne', [
  ('Plot: The Custom-House and chapters 1 to 12', ["The narrator finds the letter, Hester on the scaffold, Chillingworth's promise, Hester and Pearl, Dimmesdale's night on the scaffold"]),
  ('Plot: chapters 13 to 24', ['Hester changes in the eyes of the town, the meeting in the forest, the plan to leave, Election Day, the confession, the ending']),
  ('Hester and Pearl', ['Hester: shame, strength and independence', 'Pearl: a real child and a living symbol']),
  ('Dimmesdale and Chillingworth', ['Dimmesdale: hidden guilt and public praise', 'Chillingworth: how revenge changes him']),
  ('Symbols and setting', ['The letter A and how its meaning shifts, the three scaffold scenes, the forest and the town, light and dark']),
  ('Themes', ['Sin and guilt, public shame and private truth, revenge, identity, the individual and society, women']),
  ('Context (AO4)', ['Puritan Boston in the 1640s: religion, law and punishment', "Hawthorne in 1850: his family's link to the Salem witch trials, American Romanticism"]),
  ESSAY_H]),
]

def cards(sec, code, title, topics):
    out = []
    for i, t in enumerate(topics, 1):
        name, pts, kind = (*t, 'text')[:3]
        out.append({'id': f'englit-{code}{i}.1', 'g': name, 'n': name, 'sec': sec.format(title), 'k': kind,
                    'p': [{'c': f'{code}{i}.{j}', 't': x} for j, x in enumerate(pts, 1)]})
    return out

d = json.loads(F.read_text(encoding='utf-8')); s = next(x for x in d if x['id'] == 'englit')
NEW = {b[0] for b in PROSE + DRAMA + HERITAGE}
assert len(NEW) == 15
kept = {c: [x for x in s['cards'] if x['id'].startswith(f'englit-{c}')] for c in ('TFA', 'AIC', 'MAC')}
first = [x for x in s['cards'] if x['id'].startswith(('englit-P1A', 'englit-P1B'))]
def group(name, where, sec, books, old, coursework=False):
    items = [(t, a, cards(sec, c, t, topics)) for c, t, a, topics in books] + [old]
    items.sort(key=lambda b: b[0].lower().removeprefix('the '))
    g = {'g': name, 'w': where, 'n': 1, 'books': 1, 'c': [{'l': t, 'by': a, 'ids': [x['id'] for x in cs], **({'had': 1} if t == old[0] else {})} for t, a, cs in items]}
    if coursework: g['cw'] = 1
    return g, [x for _, _, cs in items for x in cs]
G = [group('Modern prose', 'Paper 1 Section C', P, PROSE, ('Things Fall Apart', 'Chinua Achebe', kept['TFA'])),
     group('Modern drama', 'Paper 2 Section A', D, DRAMA, ('An Inspector Calls', 'J B Priestley', kept['AIC']), True),
     group('Literary heritage', 'Paper 2 Section B', H, HERITAGE, ('Macbeth', 'William Shakespeare', kept['MAC']), True)]
s['cards'] = first + [x for _, cs in G for x in cs]
s['opts'] = [g for g, _ in G]; s['optv'] = 1
ids = [c['id'] for c in s['cards']]
assert len(ids) == len(set(ids)) and all(kept.values()) and len(first) == 6
assert not any('—' in p['t'] for c in s['cards'] for p in c['p'])
F.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print([(g['g'], [(c['l'], len(c['ids'])) for c in g['c']]) for g in s['opts']], len(ids), 'topics')
