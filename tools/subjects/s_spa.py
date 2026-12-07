from mk import Subj
# AQA GCSE Spanish 8692 (first exams 2026). Checked against AQA's specification pages on 7 Dec 2026:
# themes, grammar (3.2.1 Foundation, 3.2.2 Higher only), scheme of assessment, Appendix 1 sound-symbol correspondences,
# vocabulary (1,200 words Foundation, 500 more for Higher). Exam dates: AQA timetable May/June 2027 v1.3.
s = Subj('spa8692', 'Spanish', 'AQA GCSE 8692',
         'https://www.aqa.org.uk/subjects/spanish/gcse/spanish-8692/specification',
         icon='spa', papers=[['Paper 1: Listening', '2027-06-09'], ['Paper 2: Speaking', ''], ['Paper 3: Reading', '2027-06-09'], ['Paper 4: Writing', '2027-06-16']],
         past='https://www.aqa.org.uk/subjects/spanish/gcse/spanish-8692',
         qual=('AQA GCSE Spanish', '8692', 'aqa-gcse-spanish'))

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
    ('2.2a', 'Festivals and celebrations in Spain and Spanish-speaking countries'),
    ('2.2b', 'Family celebrations and traditions; comparing with your own')])
s.card('Celebrity culture', [
    ('2.3a', 'Famous people, influencers and role models; fame and its downsides')])
s.sec('Theme 3: Communication and the world around us', k='vocab')
s.card('Travel and tourism, including places of interest', [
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
    ('V3', 'Higher tier: the extra 500 words of the vocabulary list (1,200 at Foundation)')])

s.sec('Grammar: Foundation and Higher', k='grammar')
s.card('Nouns, articles and adjectives', [
    ('G1', 'Gender and plurals of nouns; definite and indefinite articles; the infinitive used as a noun'),
    ('G2', 'Adjective agreement and position, nationality adjectives; comparatives with más, menos, mejor and peor; [H] superlatives and lo bueno, lo malo'),
    ('G3', 'Possessives and demonstratives; [H] aquel, aquello, possessive pronouns (el mío) and possessives after the noun')])
s.card('Ser and estar', [
    ('G4', 'Ser and estar with adjectives: which to use when')])
s.card('Pronouns', [
    ('G5', 'Subject and object pronouns and where they go; question pronouns; alguno and ninguno'),
    ('G6', '[H] nos and os, conmigo and contigo, lo que, el que and el cual, each other (reciprocal)')])
s.card('Present tense', [
    ('G7', 'Present tense of regular, stem-changing and key irregular verbs; present continuous (estoy hablando)'),
    ('G8', 'Reflexive verbs; deber, poder, querer, tener que, saber; quisiera and me gustaría; verbs like gustar and interesar')])
s.card('Past tenses', [
    ('G9', 'Preterite, imperfect and imperfect continuous; when to use each'),
    ('G10', 'Present perfect (he comido); [H] preterite stem changes in -ir verbs (pidió, durmió)')])
s.card('Future and conditional', [
    ('G11', 'Ir a + infinitive; future and conditional (singular forms at Foundation, [H] plural forms)')])
s.card('Negatives, questions and the imperative', [
    ('G12', 'Negatives no, nunca, nada, nadie; [H] ya no, tampoco, ni ... ni'),
    ('G13', 'Questions by intonation and question words'),
    ('G14', 'Imperative; [H] plural affirmative commands')])
s.card('Impersonal verbs and useful structures', [
    ('G15', 'Hay, hay que, impersonal se, hace with weather and time'),
    ('G16', '[H] parece, basta, falta, hace falta, vale la pena; acabar de, seguir and llevar + -ando/-iendo, desde hace; passive with ser and with se')])
s.card('The present subjunctive [H]', [
    ('G17', '[H] Present subjunctive (singular) after cuando, para que, and que with wishes, commands and feelings')])
s.card('Prepositions, adverbs and word building', [
    ('G18', 'Personal a; de for possession; para and sin + infinitive; verbs with prepositions; [H] antes de and después de + infinitive'),
    ('G19', 'Adverbs, their position and comparisons; recognising word families (reading only)')])

s.sec('Exam skills', k='skill')
s.card('Sounds and spelling (phonics)', [
    ('S1', 'Sound-symbol correspondences for reading aloud and dictation: the five vowels, ll, ch, ñ, j, v, z, c and g before different vowels, que and qui, r and rr, silent h')])
s.card('Listening and dictation', [
    ('S2', 'Listening questions answered in English or without words; each recording plays twice'),
    ('S3', 'Dictation: write down sentences you hear three times (at least 20 words Foundation, 30 Higher)')])
s.card('Speaking: role-play and reading aloud', [
    ('S4', 'Role-play (10 marks): five prompts in English, 2 marks each'),
    ('S5', 'Read aloud (15 marks): a text of at least 35 words (50 at Higher), then four questions on its topic')])
s.card('Speaking: photo card and conversation', [
    ('S6', 'Photo card (25 marks): describe two photos, then an unprepared conversation on the theme'),
    ('S7', 'Use three time frames, opinions and reasons')])
s.card('Reading and translation into English', [
    ('S8', 'Reading questions answered in English or without words; no dictionaries'),
    ('S9', 'Translate a passage into English (at least 35 words Foundation, 50 Higher)')])
s.card('Writing and translation into Spanish', [
    ('S10', 'Foundation: five sentences about a photo, a 50-word task, a grammar gap-fill, a 35-word translation into Spanish, a 90-word task'),
    ('S11', 'Higher: a 50-word translation into Spanish (10 marks), a 90-word task (15 marks) and a 150-word task (25 marks), each with a choice')])
s.save('spa8692.json')
