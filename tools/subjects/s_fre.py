from mk import Subj
s = Subj('fre8652', 'French', 'AQA GCSE 8652',
         'https://www.aqa.org.uk/subjects/french/gcse/french-8652/specification',
         icon='fre', papers=[['Paper 1: Listening', '2027-05-26'], ['Paper 2: Speaking', ''], ['Paper 3: Reading', '2027-05-26'], ['Paper 4: Writing', '2027-06-08']],
         past='https://www.aqa.org.uk/subjects/french/gcse/french-8652/assessment-resources',
         qual=('AQA GCSE French', '8652', 'aqa-gcse-french'))

s.sec('Theme 1: People and lifestyle', k='vocab')
s.card('Identity and relationships with others', [
    ('1.1a', 'Describe yourself, family and friends: looks, personality, how you get on'),
    ('1.1b', 'Relationships, marriage and partnership, role models')])
s.card('Healthy living and lifestyle', [
    ('1.2a', 'Food, drink, sport and exercise; healthy and unhealthy habits'),
    ('1.2b', 'Illness, the body, wellbeing, plans to live more healthily')])
s.card('Education and work', [
    ('1.3a', 'School subjects, the school day, rules, opinions of school'),
    ('1.3b', 'Jobs, work experience, future plans and ambitions')])
s.sec('Theme 2: Popular culture', k='vocab')
s.card('Free-time activities', [
    ('2.1a', 'Hobbies, music, cinema, TV, reading, sport'),
    ('2.1b', 'Eating out and shopping; what you did last weekend and will do next')])
s.card('Customs, festivals and celebrations', [
    ('2.2a', 'Festivals and celebrations in France and French-speaking countries'),
    ('2.2b', 'Family celebrations and traditions; comparing with your own')])
s.card('Celebrity culture', [
    ('2.3a', 'Famous people, influencers and role models; fame and its downsides')])
s.sec('Theme 3: Communication and the world around us', k='vocab')
s.card('Travel and tourism', [
    ('3.1a', 'Holidays, transport, accommodation, places of interest'),
    ('3.1b', 'Past and future holidays; problems while travelling')])
s.card('Media and technology', [
    ('3.2a', 'Phones, internet, social media, gaming; pros and cons')])
s.card('The environment and where people live', [
    ('3.3a', 'Home, town and region; city versus countryside'),
    ('3.3b', 'Environmental problems and what we can do')])
s.card('High-frequency words', [
    ('V1', 'Numbers, dates, times, days, months, seasons, colours, weather'),
    ('V2', 'Question words, connectives, opinion phrases, time expressions'),
    ('V3', 'Higher tier: the extra 500 words of the vocabulary list')])

s.sec('Grammar: Foundation and Higher', k='grammar')
s.card('Nouns, articles and adjectives', [
    ('G1', 'Gender and plurals of nouns; definite, indefinite and partitive articles'),
    ('G2', 'Adjective agreement and position; comparatives and superlatives; possessives and demonstratives')])
s.card('Pronouns', [
    ('G3', 'Subject, reflexive, object and emphatic pronouns; y and en [H]; relative pronouns qui, que, [H] dont')])
s.card('Present tense and key irregular verbs', [
    ('G4', 'Present tense of regular verbs and of aller, avoir, être, faire; modal verbs; reflexive verbs')])
s.card('Past tenses', [
    ('G5', 'Perfect tense with avoir and être; agreement of past participles'),
    ('G6', 'Imperfect for "used to" and "was ...ing"; when to use each tense')])
s.card('Future and conditional', [
    ('G7', 'Near future with aller + infinitive'),
    ('G8', '[H] Simple future and conditional, including irregular stems')])
s.card('Negatives, questions and the imperative', [
    ('G9', 'Negatives ne...pas, jamais, rien, plus, personne'),
    ('G10', 'Forming questions: intonation, est-ce que, inversion'),
    ('G11', 'Imperative; [H] present participle with en; depuis with the present')])
s.card('Prepositions, adverbs and word building', [
    ('G12', 'Prepositions and à/de with articles; adverbs and their position'),
    ('G13', 'Recognising word families: -ment, -tion, -able (reading only)')])

s.sec('Exam skills', k='skill')
s.card('Sounds and spelling (phonics)', [
    ('S1', 'Sound-symbol correspondences for reading aloud and dictation: liaison, silent letters, nasal vowels')])
s.card('Listening and dictation', [
    ('S2', 'Listening questions in English and French'),
    ('S3', 'Dictation: write down short sentences you hear')])
s.card('Speaking: role-play and reading aloud', [
    ('S4', 'Role-play (10 marks): prompts in English on a card, including asking a question'),
    ('S5', 'Read aloud (15 marks): a text of 50 or more words, then four unprepared questions on its topic')])
s.card('Speaking: photo card and conversation', [
    ('S6', 'Photo card (25 marks): talk about two photos, then an unprepared conversation on the theme'),
    ('S7', 'Use three time frames, opinions and reasons')])
s.card('Reading and translation into English', [
    ('S8', 'Reading questions in English and French; inference'),
    ('S9', 'Translate a short passage into English')])
s.card('Writing and translation into French', [
    ('S10', 'Higher: translate sentences into French (10 marks)'),
    ('S11', 'Higher: a 90-word task (15 marks) and a 150-word task (25 marks) with a choice of questions')])
s.save('fre8652.json')
