from mk import Subj

L = Subj('englang1en0', 'English Language', 'Edexcel GCSE 1EN0',
         'https://qualifications.pearson.com/en/qualifications/edexcel-gcses/english-language-2015.html',
         icon='englang', papers=[['Paper 1: Fiction and imaginative writing', '2027-05-24'], ['Paper 2: Non-fiction and transactional writing', '2027-06-08']],
         past='https://qualifications.pearson.com/en/qualifications/edexcel-gcses/english-language-2015.coursematerials.html',
         qual=('Edexcel GCSE English Language', '1EN0', 'edexcel-gcse-english-language'))
L.k_ = 'skill'
L.sec('Paper 1 Section A: 19th-century fiction')
L.card('Short questions on the extract (Q1, Q2)', [
    ('1A.1', 'Q1 and Q2: find and pick out information and ideas; 1 and 2 marks'),
    ('1A.2', 'Read 19th-century prose fluently: older vocabulary, long sentences, the context of the time')])
L.card('Language and structure (Q3, 6 marks)', [
    ('1A.3', 'How the writer uses language and structure to create effects, with subject terms and short quotations')])
L.card('Evaluating the extract (Q4, 15 marks)', [
    ('1A.4', 'Evaluate how successfully the writer achieves an effect, with critical judgement and references to the text')])
L.sec('Paper 1 Section B: Imaginative writing')
L.card('Narrative writing (Q5 or Q6, 40 marks)', [
    ('1B.1', 'Plan and write a story linked to the paper\'s theme; one task offers two images as prompts'),
    ('1B.2', 'AO5: tone, style and register for purpose; organise ideas, structure and paragraphs (24 marks)'),
    ('1B.3', 'AO6: varied vocabulary and sentences, accurate spelling and punctuation (16 marks)')])
L.card('Descriptive writing', [
    ('1B.4', 'Description that builds atmosphere: imagery, senses, zooming in and out, controlled pace')])
L.sec('Paper 2 Section A: Non-fiction reading')
L.card('Short questions on Texts 1 and 2 (Q1, Q2, Q4, Q5)', [
    ('2A.1', 'Find and pick out information from a 20th- and a 21st-century non-fiction text; 1 and 2 marks each')])
L.card('Analysing language and structure (Q3, 15 marks)', [
    ('2A.2', 'How the writer uses language and structure to influence and interest the reader')])
L.card('Evaluating a text (Q6, 15 marks)', [
    ('2A.3', 'Evaluate how successfully the writer presents ideas, with critical judgement')])
L.card('Synthesis and comparison (Q7a 6 marks, Q7b 14 marks)', [
    ('2A.4', 'Q7a: pull together evidence from both texts on one topic'),
    ('2A.5', 'Q7b: compare the writers\' ideas and perspectives and how they are presented')])
L.sec('Paper 2 Section B: Transactional writing')
L.card('Letters, articles and reviews (Q8 or Q9, 40 marks)', [
    ('2B.1', 'Write for a given audience, purpose and form: letter, article, review, report'),
    ('2B.2', 'Conventions of each form: headlines, greetings, sign-offs, subheadings')])
L.card('Speeches and persuasive writing', [
    ('2B.3', 'Speeches, talks and essays; rhetorical devices; a clear line of argument'),
    ('2B.4', 'AO5 24 marks and AO6 16 marks: plan, paragraph, vary sentences, proofread')])
L.sec('Whole papers')
L.card('Timed Paper 1 (1 hour 45)', [
    ('X1', 'Full paper under time, about 1 hour reading and 45 minutes writing')], k='skill')
L.card('Timed Paper 2 (2 hours 5)', [
    ('X2', 'Full paper under time, about 1 hour 15 reading and 50 minutes writing')], k='skill')
L.card('Spoken language presentation', [
    ('SL', 'Prepared presentation of up to 10 minutes with questions; graded Pass, Merit or Distinction, separate from the GCSE grade')], k='skill')
L.save('englang1en0.json')

T = Subj('englit1et0', 'English Literature', 'Edexcel GCSE 1ET0',
         'https://qualifications.pearson.com/en/qualifications/edexcel-gcses/english-literature-2015.html',
         icon='englit', papers=[['Paper 1: Shakespeare and post-1914 literature', '2027-05-12'], ['Paper 2: 19th-century novel and poetry since 1789', '2027-05-19']],
         past='https://qualifications.pearson.com/en/qualifications/edexcel-gcses/english-literature-2015.coursematerials.html',
         qual=('Edexcel GCSE English Literature', '1ET0', 'edexcel-gcse-english-literature'))
T.d['note'] = 'Texts: Macbeth, Boys Don\'t Cry, Jekyll and Hyde, Conflict poems'
T.k_ = 'text'
T.sec('Paper 1 Section A: Macbeth (closed book)')
T.card('Plot: Acts 1 and 2', [('MAC1', 'The witches\' prophecies, Lady Macbeth\'s persuasion, Duncan\'s murder and the aftermath')])
T.card('Plot: Acts 3 to 5', [('MAC2', 'Banquo\'s murder and ghost, the second prophecies, the Macduffs, sleepwalking, the fall')])
T.card('Macbeth and Lady Macbeth', [
    ('MAC3', 'Macbeth: from brave soldier to tyrant; ambition, guilt and the turning points'),
    ('MAC4', 'Lady Macbeth: power, manipulation, gender and her collapse')])
T.card('Banquo, Macduff, Malcolm and the witches', [('MAC5', 'Foils to Macbeth, good kingship, the supernatural')])
T.card('Themes and context', [
    ('MAC6', 'Ambition, kingship and order, guilt, appearance and reality, the supernatural, masculinity'),
    ('MAC7', 'James I, the Gunpowder Plot, divine right of kings, the Great Chain of Being, witchcraft')])
T.card('Key quotations', [('MAC8', 'Learn short quotations for each character and theme: the paper is closed book')])
T.card('Extract and theme questions (20 + 20 marks)', [
    ('MAC9', 'Part a: close language analysis of a 30-line extract (AO2)'),
    ('MAC10', 'Part b: how a theme from the extract appears elsewhere in the play, with context (AO1, AO3)')], k='skill')
T.sec('Paper 1 Section B: Boys Don\'t Cry (closed book)')
T.card('Plot', [('BDC1', 'Dante\'s results day, Melanie leaves baby Emma, life as a teenage father, Adam\'s attack, the ending')])
T.card('Dante and Adam', [
    ('BDC2', 'Dante: ambition, shock, learning to be a father'),
    ('BDC3', 'Adam: openly gay, confident, the attack and its effect on the family')])
T.card('Dad, Melanie, Josh and Collins', [('BDC4', 'Dad\'s parenting and change; Melanie\'s choice; friendship and homophobia')])
T.card('Themes, structure and context', [
    ('BDC5', 'Masculinity, fatherhood, responsibility, prejudice, family and love'),
    ('BDC6', 'Two first-person narrators in turn; 21st-century Britain and attitudes to young parents and sexuality')])
T.card('Essay practice (40 marks)', [
    ('BDC7', 'One essay from a choice of two, starting from a short quotation; AO1, AO3, plus 8 marks for spelling, punctuation and grammar')], k='skill')
T.sec('Paper 2 Section A: Jekyll and Hyde (closed book)')
T.card('Plot: chapters 1 to 5', [('JH1', 'The door, the search for Hyde, Jekyll at ease, the Carew murder, the letter')])
T.card('Plot: chapters 6 to 10', [('JH2', 'Lanyon\'s decline, the window, the last night, Lanyon\'s narrative, Jekyll\'s full statement')])
T.card('Jekyll and Hyde', [('JH3', 'Duality, repression, how Hyde grows stronger, Jekyll\'s confession')])
T.card('Utterson, Lanyon, Enfield and Poole', [('JH4', 'Respectable Victorian men, reputation, silence, the narrative viewpoint')])
T.card('Themes and context', [
    ('JH5', 'Duality, science and religion, reputation, violence, secrecy, London at night'),
    ('JH6', 'Victorian respectability, Darwin, gothic fiction, scientific progress, the double life')])
T.card('Extract and whole-text questions (20 + 20 marks)', [
    ('JH7', 'Part a: language analysis of a 400-word extract (AO2)'),
    ('JH8', 'Part b: a whole-novel question on plot, setting, character or theme (AO1)')], k='skill')
T.sec('Paper 2 Section B: Conflict poetry')
T.card('Romantic poems', [
    ('CON1', 'A Poison Tree (Blake)'), ('CON2', 'The Destruction of Sennacherib (Byron)'),
    ('CON3', 'Extract from The Prelude: Boating (Wordsworth)')])
T.card('Literary heritage poems', [
    ('CON4', 'The Man He Killed (Hardy)'), ('CON5', 'Cousin Kate (Rossetti)'),
    ('CON6', 'Exposure (Owen)'), ('CON7', 'The Charge of the Light Brigade (Tennyson)')])
T.card('Contemporary poems 1', [
    ('CON8', 'Half-caste (Agard)'), ('CON9', 'Catrin (Clarke)'),
    ('CON10', 'War Photographer (Satyamurti)'), ('CON11', 'Belfast Confetti (Carson)')])
T.card('Contemporary poems 2', [
    ('CON12', 'The Class Game (Casey)'), ('CON13', 'Poppies (Weir)'),
    ('CON14', 'No Problem (Zephaniah)'), ('CON15', 'What Were They Like? (Levertov)')])
T.card('Comparing anthology poems (20 marks)', [
    ('CON16', 'Compare a named poem with one of your choice: language, form, structure (AO2) and context (AO3)')], k='skill')
T.card('Comparing two unseen poems (20 marks)', [
    ('UNS1', 'Compare how two unseen contemporary poems present a shared theme (AO1, AO2)')], k='skill')
T.save('englit1et0.json')
