"""Edexcel GCSE English Literature 1ET0: all 6 Shakespeare plays, 12 post-1914 texts, 7 novels and 4 poetry collections.
Summaries in our own words, no quotations; poems are named only. Macbeth, Boys Don't Cry, Jekyll and Hyde and Conflict came from s_eng.py.
Run in this folder, then python3 tools/build.py."""
from optlib import build

def shake(title, plot1, plot2, main, other, themes, context):
    return [(f'Paper 1 Section A: {title} (closed book)', [
        ('Plot: Acts 1 and 2', [plot1]), ('Plot: Acts 3 to 5', [plot2]), main, other, ('Themes and context', [themes, context]),
        ('Key quotations', ['Learn short quotations for each character and theme: the paper is closed book']),
        ('Extract and theme questions (20 + 20 marks)', ['Part a: close language analysis of a 30-line extract (AO2)', 'Part b: how a theme from the extract appears elsewhere in the play, with context (AO1, AO3)'], 'skill')])]
def modern(title, plot, main, other, themes, context):
    return [(f'Paper 1 Section B: {title} (closed book)', [*plot, main, other, ('Themes, structure and context', [themes, context]),
        ('Essay practice (40 marks)', ['One essay from a choice of two, starting from a short quotation; AO1, AO3, plus 8 marks for spelling, punctuation and grammar'], 'skill')])]
def novel(title, plot, main, other, themes, context):
    return [(f'Paper 2 Section A: {title} (closed book)', [*plot, main, other, ('Themes and context', [themes, context]),
        ('Extract and whole-text questions (20 + 20 marks)', ['Part a: language analysis of a 400-word extract (AO2)', 'Part b: a whole-novel question on plot, setting, character or theme (AO1)'], 'skill')])]
def poems(title, groups):
    return [(f'Paper 2 Section B: {title} poetry', [*groups,
        ('Comparing anthology poems (20 marks)', ['Compare a named poem with one of your choice: language, form, structure (AO2) and context (AO3)'], 'skill')])]

RAJ = shake('Romeo and Juliet', "The street fight, the Capulet party, the balcony, Friar Lawrence's plan, the secret wedding",
  "Mercutio and Tybalt, Romeo's exile, Capulet's anger, the potion, the tomb, peace between the families",
  ('Romeo and Juliet', ['Romeo: from Rosaline to Juliet; love, impulse and despair', 'Juliet: from obedient daughter to making her own choices; how alone she becomes']),
  ('Friar Lawrence, the Nurse, Mercutio, Tybalt and the parents', ['Who helps, who harms, and how far each is to blame']),
  'Love, conflict and family honour, fate and choice, youth and age, haste, life and death', 'Marriage and the power of fathers, honour and duelling, belief in fate and the stars, religion')
MOV = shake('The Merchant of Venice', "The bond, Portia's suitors and the caskets, Jessica leaves home with Lorenzo",
  "Antonio's losses, Bassanio chooses, the trial and Portia in disguise, what happens to Shylock, the rings",
  ('Shylock and Portia', ['Shylock: villain or victim; how he is treated, what he wants and what he loses', "Portia: her father's will, her intelligence, the disguise, and how fair she is"]),
  ('Antonio, Bassanio, Jessica and Lorenzo', ['Friendship, money and risk; Jessica between two worlds; Gratiano and Nerissa']),
  'Justice and mercy, prejudice, money and love, appearance and reality, friendship, promises', "How Jewish people were treated in Shakespeare's time, lending money for interest, Venice as a trading city, women and marriage")
TEM = shake('The Tempest', "The storm, Prospero's story, Ariel and Caliban, Ferdinand meets Miranda, Antonio and Sebastian's plot, Stephano and Trinculo",
  "Ferdinand's test, Caliban's plot, the banquet that vanishes, the masque, Prospero forgives, Ariel is freed, the epilogue",
  ('Prospero and Caliban', ['Prospero: father, magician and ruler; revenge and forgiveness', 'Caliban: monster or victim; whose island it is']),
  ('Ariel, Miranda, Ferdinand and the court', ['Ariel and the wish for freedom; Miranda and Ferdinand; Alonso, Antonio, Sebastian and Gonzalo; Stephano and Trinculo']),
  'Power and control, freedom and service, revenge and forgiveness, magic, colonisation, family', 'Voyages and new colonies, belief in magic, the masque as court entertainment, fathers and daughters')
MAA = shake('Much Ado About Nothing', "The soldiers come to Messina, Beatrice and Benedick argue, the masked ball, Claudio and Hero, Don John's first trick, Benedick is fooled",
  "Beatrice is fooled, the trick at the window, Hero shamed at her wedding, Dogberry and the Watch, the truth comes out, two weddings",
  ('Beatrice and Benedick', ['Wit, pride and fear of marriage; how each is tricked into love', "What changes after Hero's wedding"]),
  ('Hero, Claudio, Don Pedro, Don John, Leonato and Dogberry', ['Claudio: quick to love and quick to blame; Hero and Leonato; Don John as villain; Dogberry and comedy']),
  'Love and marriage, honour and reputation, tricks and truth, gender, appearance and reality', "Marriage and women's reputation, soldiers and male honour, comedy and its rules, illegitimacy")
TWN = shake('Twelfth Night', "The shipwreck, Viola becomes Cesario, Orsino and Olivia, Sir Toby and friends, Malvolio finds the letter",
  "Malvolio's stockings and imprisonment, the duel, Antonio and Sebastian, mistaken identity, who marries whom",
  ('Viola, Orsino and Olivia', ['Viola: courage, disguise and love she cannot speak of', 'Orsino and Olivia: in love with the idea of love or grief']),
  ('Malvolio, Sir Toby, Maria, Sir Andrew and Feste', ['Malvolio: pride and whether he deserves the trick', 'Sir Toby, Maria and Sir Andrew; Feste as the wise fool; Sebastian and Antonio']),
  'Love and desire, disguise and identity, gender, class and ambition, folly and madness', 'The feast of Twelfth Night and misrule, boys playing women, Puritans, social rank')

AIC = modern('An Inspector Calls', [('Plot: Acts 1 to 3', ["Each family member's link to Eva Smith, the cliffhanger endings of the acts, the final phone call"])],
  ('The Inspector and Mr and Mrs Birling', ["The Inspector as Priestley's voice; Arthur and Sybil as the older generation"]),
  ('Sheila, Eric and Gerald', ['How the younger characters change, and Gerald as the one in between; Eva Smith, whom we never see']),
  'Responsibility, class, gender, age and generations, capitalism and socialism', 'Set in 1912, first performed in 1945; dramatic irony, one room and real time; Britain before and after two wars')
HOB = modern("Hobson's Choice", [('Plot: Acts 1 to 4', ["Maggie chooses Willie, the new shop, Hobson in the cellar, the wedding evening and the settlement, Hobson ill, the partnership"])],
  ('Maggie, Willie and Hobson', ['Maggie: practical, determined, ahead of her time', 'Willie Mossop: from the cellar to partner', 'Hobson: power, drink and decline']),
  ('Alice, Vickey, Albert, Freddy and Mrs Hepworth', ['The sisters and what they want; Mrs Hepworth and the value of good work; Jim Heeler']),
  'Class and money, women and independence, family and power, work and education, love and marriage', 'Salford in 1880, written in the 1910s; trade and social climbing, votes and rights for women; comedy in four acts')
BBR = modern('Blood Brothers', [('Plot: Acts 1 and 2', ['The twins are parted, they meet at seven and become blood brothers, the move, growing up with Linda, work and unemployment, prison, the ending'])],
  ('Mickey and Edward', ['Mickey: from playful boy to broken man', 'Edward: generous, protected, unaware', 'How class shapes two lives that began the same']),
  ('Mrs Johnstone, Mrs Lyons, Linda, Sammy and the Narrator', ['Two mothers and a secret; Linda between the brothers; Sammy; the Narrator and superstition']),
  'Class and opportunity, fate and superstition, nature and nurture, friendship, mothers, growing up', 'Liverpool from the 1960s to the 1980s: unemployment, new towns, Thatcher; songs, the Narrator, and an ending we know from the start')
JOU = modern("Journey's End", [('Plot: Acts 1 to 3', ["Raleigh arrives, Stanhope and the letter, Hibbert wants to leave, the raid, the dinner, the German attack"])],
  ('Stanhope, Osborne and Raleigh', ['Stanhope: leadership, fear and whisky', 'Osborne: calm and kindness', 'Raleigh: hero worship and what he learns']),
  ('Trotter, Hibbert, Mason and the Colonel', ['Different ways to cope: food, humour, fear, routine; orders from people who are not there']),
  'Comradeship, fear and courage, class, heroism, waiting, the waste of war', 'A dugout near St Quentin in March 1918; Sherriff fought in the war; one set, sound and light; first performed in 1928')
ANF = modern('Animal Farm', [('Plot: chapters 1 to 5', ["Old Major's dream, the Rebellion, the Seven Commandments, the Battle of the Cowshed, Snowball is driven out"]),
   ('Plot: chapters 6 to 10', ['The windmill, trade with humans, confessions and killings, the Battle of the Windmill, Boxer, pigs and humans at one table'])],
  ('Napoleon, Snowball and Squealer', ['How each gains or loses power: force, ideas and words', 'Who they stand for in Russian history']),
  ('Boxer, Clover, Benjamin, Mollie, Old Major and the humans', ['Loyalty, doubt, knowing and not acting; Mr Jones, Mr Pilkington and Mr Frederick']),
  'Power and corruption, equality, propaganda and language, violence and fear, class, broken promises', 'The Russian Revolution, Stalin and Trotsky; published in 1945; fable, allegory and satire; how the commandments change')
LOF = modern('Lord of the Flies', [('Plot: chapters 1 to 6', ['The conch, the fire, the hunters, the beast, the first signs of cruelty, the dead parachutist']),
   ('Plot: chapters 7 to 12', ["Jack leaves, the pig's head, Simon, the attack on the camp, Piggy and the conch, the hunt for Ralph, the rescue"])],
  ('Ralph and Jack', ['Ralph: order, hope of rescue and doubt', 'Jack: control, hunting and fear as power']),
  ('Piggy, Simon, Roger, Sam and Eric', ['Piggy and reason; Simon and the truth about the beast; Roger and cruelty; the littluns']),
  'Civilisation and savagery, fear, power and leadership, the loss of innocence, good and evil', 'The Second World War and the nuclear age; Golding as a teacher and naval officer; adventure stories; symbols: conch, glasses, fire, beast')
ANM = modern('Anita and Me', [('Plot: first half', ["Tollington, the stolen sweets and other lies, Meena meets Anita, the gang, family parties, Nanima arrives"]),
   ('Plot: second half', ["The fete and Sam's outburst, Anita's family falls apart, the attack, Meena in hospital, the night at the pond, moving on"])],
  ('Meena and Anita', ['Meena: storyteller between two cultures; what she sees when she grows up', 'Anita: bold, cruel and neglected; why the friendship ends']),
  ("Mama, Papa, Nanima, Tracey, Sam and Robert", ["Meena's parents and aunties; Nanima and India; Tracey and Deirdre; Sam Lowbridge; Robert; the people of the village"]),
  'Identity and belonging, friendship, racism, growing up, family and community, truth and lies', 'A mining village in the Black Country in the 1960s and 70s; migration from India and Partition; an adult looking back with humour')
WIB = modern('The Woman in Black', [('Plot: first half', ["Christmas Eve, the journey to Crythin Gifford, the funeral, Eel Marsh House, the sounds on the causeway"]),
   ('Plot: second half', ["Kipps returns with Spider, the nursery, the letters, the marsh, Mr Daily's story, what happens afterwards"])],
  ('Arthur Kipps and the Woman in Black', ['Arthur: from sure of himself to haunted', 'Jennet Humfrye: loss, grief and revenge']),
  ('Mr Daily, Mr Bentley, Mr Jerome, Keckwick and Stella', ['Who warns him and who stays silent; Mrs Drablow; Stella and the ending']),
  'The supernatural, revenge, grief and loss, isolation, fear, reason and belief', 'The ghost story tradition and the gothic; published in 1983 but written like an older tale; first person, weather and place, tension')
EMP = modern('The Empress', [('Plot: Act 1', ["The voyage, Rani dismissed at Tilbury, Hari and Lascar Sally's boarding house, Lord Oakham, Abdul Karim at court"]),
   ('Plot: Act 2', ['Rani and her baby, the home for ayahs, working for Dadabhai, Hari and the lascars, Victoria and Abdul, the partings and the ending'])],
  ('Rani and Hari', ['Rani: from trusting girl to independent woman', 'Hari: lascar, letter writer and campaigner; what each of them survives']),
  ('Queen Victoria, Abdul Karim, Dadabhai Naoroji and others', ['The Queen and her teacher; Lady Sarah and the court', 'Dadabhai Naoroji in Parliament; Gandhi; Lascar Sally, Firoza and Lord Oakham']),
  'Empire and power, migration, race and class, women, friendship and love, belonging', 'Britain and India from 1887 to 1901: ayahs, lascars, the Jubilees, the first Indian MPs; two acts, two stories side by side, real people and invented ones')
REF = modern('Refugee Boy', [('Plot: first half', ["Alem and his father under the stars, the letter at the hotel, the children's home, Mustapha and Sweeney, the Fitzgeralds"]),
   ('Plot: second half', ["News of his mother, his father comes back, the court, the campaign, his father's death, the ending"])],
  ('Alem and his father', ['Alem: polite, clever, brave; what he loses and what he keeps', 'Mr Kelo: the hardest choice a father can make']),
  ('Mustapha, Sweeney, Ruth and the Fitzgeralds', ["Friends and bullies at the home; Ruth's distance and change; Mr and Mrs Fitzgerald"]),
  'Belonging and home, family, war and its cost, justice, identity and language, friendship', "The war between Ethiopia and Eritrea, asylum in Britain; Lemn Sissay's play from Benjamin Zephaniah's novel; flashbacks, repeated scenes, Amharic and English")
COR = modern('Coram Boy', [('Plot: Part One (1741)', ["Otis and Meshak, the choir school, Ashbrook, Melissa, Alexander leaves home, the baby Meshak saves"]),
   ('Plot: Part Two (1750)', ["Aaron and Toby at the Coram Hospital, Mish, Mr Gaddarn, the music, the ship, father and son, the epilogue"])],
  ('Alexander, Aaron and Meshak', ['Alexander: music against duty', 'Aaron: talent and the search for who he is', 'Meshak: guilt, love and visions of angels']),
  ('Otis Gardiner, Toby, Melissa, Thomas and Mrs Lynch', ['Otis and Mrs Lynch: profit from misery; Toby and slavery; Melissa; Thomas and friendship across class']),
  'Family and parents, good and evil, class and wealth, childhood and cruelty, slavery, music and hope', "Thomas Coram's Foundling Hospital, Handel, the slave trade and poverty in 18th-century England; two parts, stories that meet")

JEY = novel('Jane Eyre', [('Plot: chapters 1 to 10', ['Gateshead and the red room, Lowood, Helen Burns, Jane becomes a teacher']),
   ('Plot: chapters 11 to 27', ['Thornfield, Rochester, the fire, the guests, Gateshead again, the proposal, the wedding, Jane leaves']),
   ('Plot: chapters 28 to 38', ['Alone on the moor, the Rivers family, the inheritance, St John, the return to Rochester'])],
  ('Jane and Rochester', ['Jane: conscience, passion and independence', 'Rochester: power, secrets and change']),
  ('Bertha, St John, Helen, Mrs Reed and others', ['Bertha Mason and how she is described; St John and duty; Helen Burns; Mrs Reed, Mr Brocklehurst, Adèle, Blanche Ingram']),
  'Love and independence, class, gender, religion and morality, childhood, belonging', 'Governesses and the choices women had, Victorian religion and charity schools, the gothic, marriage law and attitudes to mental illness')
GEX = novel('Great Expectations', [('Plot: chapters 1 to 19', ['The convict on the marshes, the forge, Satis House and Estella, the news of the fortune']),
   ('Plot: chapters 20 to 39', ["London, Mr Jaggers and Wemmick, Herbert, Pip ashamed of Joe, the benefactor's return"]),
   ('Plot: chapters 40 to 59', ["Magwitch's story, Miss Havisham and the fire, Orlick, the escape on the river, Pip and Joe, the ending"])],
  ('Pip', ['Ambition, shame and guilt; how the older Pip judges his younger self']),
  ('Joe, Magwitch, Miss Havisham, Estella and others', ['Joe and Biddy; Magwitch; Miss Havisham and Estella; Jaggers, Wemmick, Herbert, Orlick, Compeyson']),
  'Class and ambition, being a gentleman, crime and guilt, love and rejection, money, loyalty', 'Class and social mobility in Victorian England, prisons and transportation, London, education; first published in weekly parts')
ACC = novel('A Christmas Carol', [('Plot: Staves 1 and 2', ["Scrooge on Christmas Eve, Marley's ghost, the Ghost of Christmas Past: school, Fan, Fezziwig, Belle"]),
   ('Plot: Staves 3 to 5', ["The Ghost of Christmas Present, the Cratchits, Fred's party, Ignorance and Want; the Ghost of Christmas Yet to Come; Scrooge changes"])],
  ('Scrooge', ['Why he became cold; the steps of his change; what he does at the end']),
  ('The ghosts, the Cratchits, Fred, Marley and Belle', ['What each ghost shows him; Bob and Tiny Tim; Fred as a contrast; Marley as a warning']),
  'Poverty and responsibility, redemption, family, greed and generosity, memory, time', 'The Poor Law and workhouses, child labour, London in 1843, the Victorian Christmas; the ghost story as a message')
PAP = novel('Pride and Prejudice', [('Plot: chapters 1 to 23', ["The Meryton ball, Jane ill at Netherfield, Wickham's story, Mr Collins proposes, Charlotte's choice"]),
   ('Plot: chapters 24 to 42', ["Bingley gone, the visit to Hunsford, Darcy's first proposal and his letter, Lydia goes to Brighton"]),
   ('Plot: chapters 43 to 61', ["Pemberley, Lydia and Wickham, Lady Catherine's visit, two engagements"])],
  ('Elizabeth and Darcy', ['How each misjudges the other and how each one changes', 'Turning points: the letter and Pemberley']),
  ('The Bennets, Bingley, Wickham, Collins, Charlotte and Lady Catherine', ['Mr and Mrs Bennet as parents; Jane and Lydia; three other marriages; comic characters and what they show']),
  'Pride and prejudice, love and marriage, class, money, reputation, family', 'Marriage and money for women in Regency England, entailed estates, class and manners, the militia')
SIL = novel('Silas Marner', [('Plot: chapters 1 to 10', ["Lantern Yard, the weaver of Raveloe and his gold, Godfrey and Dunstan Cass, the theft, the village gathers round"]),
   ('Plot: chapters 11 to 15', ["The New Year's Eve party, Molly in the snow, the child by the hearth, Godfrey's secret, Silas keeps Eppie"]),
   ('Plot: chapters 16 to 21 and the conclusion', ['Sixteen years later, the pit is drained, Godfrey tells the truth, Eppie chooses, back to Lantern Yard, the wedding'])],
  ('Silas and Eppie', ['Silas: trust, betrayal, gold and love', 'Eppie: how a child brings him back to people']),
  ('Godfrey, Nancy, Dunstan, Dolly and the villagers', ['Godfrey and the cost of silence; Nancy; Dunstan; Dolly Winthrop and simple faith; life in Raveloe']),
  'Love and money, community and isolation, religion and faith, family and parents, choices and consequences', 'Village life before the railways, weaving and the Industrial Revolution, chapel and church, class: the squire and the poor')
FRA = novel('Frankenstein', [("Plot: Walton's letters and chapters 1 to 10", ["Walton in the ice, Victor's childhood and studies, the creation, William and Justine, the meeting on the glacier"]),
   ("Plot: chapters 11 to 16, the creature's story", ['Learning to live, the De Lacey family, rejection, the demand for a companion']),
   ('Plot: chapters 17 to 24', ['The promise and its breaking, Clerval, the wedding night, the chase, Walton and the ending'])],
  ('Victor and the creature', ['Victor: ambition, secrecy and responsibility', 'The creature: gentle, rejected, violent; who is the monster']),
  ('Walton, Elizabeth, Clerval, Justine and the De Laceys', ['Walton as a mirror of Victor; Elizabeth and Justine; Clerval; what family means']),
  'Ambition and knowledge, responsibility, isolation, nature, revenge, prejudice', 'New science and electricity, the Romantics, the gothic, the myth of Prometheus, Mary Shelley in 1816; stories inside stories')

REL = poems('Relationships', [
  ('Romantic poems', ['La Belle Dame Sans Merci (Keats)', 'A Child to his Sick Grandfather (Baillie)', 'She Walks in Beauty (Byron)', 'A Complaint (Wordsworth)']),
  ('Literary heritage poems', ['Neutral Tones (Hardy)', 'Sonnet 43 (Barrett Browning)', 'My Last Duchess (Browning)']),
  ('Contemporary poems 1', ['1st Date: She and 1st Date: He (Cope)', 'Valentine (Duffy)', 'One Flesh (Jennings)', 'i wanna be yours (Cooper Clarke)']),
  ('Contemporary poems 2', ["Love's Dog (Hadfield)", 'Nettles (Scannell)', 'The Manhunt (Armitage)', 'My Father Would Not Show Us (de Kok)'])])
TAP = poems('Time and Place', [
  ('Romantic poems', ['To Autumn (Keats)', 'Composed upon Westminster Bridge, September 3, 1802 (Wordsworth)', 'London (Blake)']),
  ('Poems from 1845 to 1920', ['Home Thoughts from Abroad (Browning)', 'I started Early, Took my Dog (Dickinson)', 'Where the Picnic was (Hardy)', 'Adlestrop (Thomas)', 'In Romney Marsh (Davidson)']),
  ('Modern poems 1', ['Absence (Jennings)', 'Stewart Island (Adcock)', 'First Flight (Fanthorpe)', "Nothing's Changed (Afrika)"]),
  ('Modern poems 2', ['Hurricane Hits England (Nichols)', 'Postcard from a Travel Snob (Hannah)', 'Presents from my Aunts in Pakistan (Alvi)'])])
BEL = poems('Belonging', [
  ('Earlier poems 1', ['To My Sister (Wordsworth)', 'Sunday Dip (Clare)', 'Captain Cook (To My Brother) (Landon)']),
  ('Earlier poems 2', ['I Remember, I Remember (Hood)', 'Mild the Mist Upon the Hill (Emily Brontë)', 'Clear and Gentle Stream (Bridges)']),
  ('Modern poems 1', ['Island Man (Nichols)', 'The Émigrée (Rumens)', 'We Refugees (Zephaniah)', "My Mother's Kitchen (Hardi)"]),
  ('Modern poems 2', ['Peckham Rye Lane (Blakemore)', 'In Wales, wanting to be Italian (Dharker)', 'Kumukanda (Chingonyi)', 'Us (Kunial)', 'Jamaican British (Antrobus)'])])

WS = 'William Shakespeare'
build('englit1et0', 5, [
 ('Shakespeare play', 'Paper 1 Section A', 1, {}, [
  ('Macbeth', WS, 'MAC'), ('The Merchant of Venice', WS, 'MOV', MOV), ('Much Ado About Nothing', WS, 'MAA', MAA), ('Romeo and Juliet', WS, 'RAJ', RAJ), ('The Tempest', WS, 'TEM', TEM), ('Twelfth Night', WS, 'TWN', TWN)]),
 ('Post-1914 play or novel', 'Paper 1 Section B', 1, {}, [
  ('An Inspector Calls', 'J B Priestley', 'AIC', AIC), ('Anita and Me', 'Meera Syal', 'ANM', ANM), ('Animal Farm', 'George Orwell', 'ANF', ANF), ('Blood Brothers', 'Willy Russell', 'BBR', BBR),
  ("Boys Don't Cry", 'Malorie Blackman', 'BDC'), ('Coram Boy', 'Jamila Gavin', 'COR', COR), ('The Empress', 'Tanika Gupta', 'EMP', EMP), ("Hobson's Choice", 'Harold Brighouse', 'HOB', HOB),
  ("Journey's End", 'R C Sherriff', 'JOU', JOU), ('Lord of the Flies', 'William Golding', 'LOF', LOF), ('Refugee Boy', 'Benjamin Zephaniah, adapted by Lemn Sissay', 'REF', REF), ('The Woman in Black', 'Susan Hill', 'WIB', WIB)]),
 ('19th-century novel', 'Paper 2 Section A', 1, {}, [
  ('A Christmas Carol', 'Charles Dickens', 'ACC', ACC), ('Dr Jekyll and Mr Hyde', 'Robert Louis Stevenson', 'JH'), ('Frankenstein', 'Mary Shelley', 'FRA', FRA), ('Great Expectations', 'Charles Dickens', 'GEX', GEX),
  ('Jane Eyre', 'Charlotte Brontë', 'JEY', JEY), ('Pride and Prejudice', 'Jane Austen', 'PAP', PAP), ('Silas Marner', 'George Eliot', 'SIL', SIL)]),
 ('Poetry collection', 'Paper 2 Section B', 1, {}, [
  ('Relationships', '15 poems', 'REL', REL), ('Conflict', '15 poems', 'CON'), ('Time and Place', '15 poems', 'TAP', TAP), ('Belonging', '15 poems', 'BEL', BEL)])],
 ['UNS'], note='', what=None, seq=True, sec={'UNS1': 'Paper 2 Section B: Unseen poetry'})
