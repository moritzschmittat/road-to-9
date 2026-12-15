from mk import Subj
# Edexcel GCSE Music 1MU0 (2016). Checked on 15 Dec 2026 against Pearson's specification Issue 4 (Dec 2021):
# qualification at a glance, Component 3 areas of study and set works, musical elements, contexts and language, paper structure.
# No set work changes for 2027 (Pearson GCSE Music updates, Feb and Sep 2026).
# Component 3 Appraising 1MU0/03: Thursday 27 May 2027, afternoon, 1h 45m (Pearson GCSE Summer 2027 final timetable).
# Components 1 and 2 (performing, composing): marks and samples due 15 May 2027; composing briefs released 1 Sep 2026.
s = Subj('mus1mu0', 'Music', 'Edexcel GCSE 1MU0',
         'https://qualifications.pearson.com/content/dam/pdf/GCSE/Music/2016/specification/pearson-edexcel-gcse-9-to-1-in-music-specification-issue4.pdf',
         icon='music', papers=[['Component 3: Appraising', '2027-05-27']],
         past='https://qualifications.pearson.com/en/qualifications/edexcel-gcses/music-2016.coursematerials.html',
         qual=('Edexcel GCSE Music', '1MU0', 'edexcel-gcse-music'))
s.d['note'] = ('The plan covers the Appraising exam (40%): the eight set works and listening skills. '
               'Performing and composing (the other 60%) are done in school; marks are due by 15 May 2027.')

s.sec('Area of study 1: Instrumental music 1700 to 1820')
s.card('Bach: Brandenburg Concerto no. 5, 3rd movement', [
    ('1.1a', 'Context: Baroque concerto grosso, written in 1721; a small solo group (concertino) against the full ensemble (ripieno)'),
    ('1.1b', 'Sonority: concertino of flute, violin and harpsichord; ripieno strings with basso continuo'),
    ('1.1c', 'Structure: ternary (da capo) form, A B A; the B section moves to the relative minor, B minor'),
    ('1.1d', 'Texture and melody: fugal, imitative entries; sequences, ornaments and a lively gigue-like rhythm'),
    ('1.1e', 'Tonality and harmony: D major, with modulations to related keys and cadences marking the sections')])
s.card('Beethoven: Piano Sonata no. 8 "Pathétique", 1st movement', [
    ('1.2a', 'Context: written in 1798, between the Classical and Romantic eras; for the piano of the time'),
    ('1.2b', 'Structure: sonata form with a slow Grave introduction, exposition, development, recapitulation and coda; the Grave returns'),
    ('1.2c', 'Tonality: C minor; the second subject is in E flat minor rather than the expected major key'),
    ('1.2d', 'Dynamics and articulation: sudden contrasts, sforzandos, accents; dramatic, wide range of the keyboard'),
    ('1.2e', 'Texture and rhythm: tremolo and broken octaves in the bass, dotted rhythms in the introduction, fast Allegro tempo')])

s.sec('Area of study 2: Vocal music')
s.card('Purcell: Music for a While', [
    ('2.1a', 'Context: Baroque song from 1692, written as incidental music for a play (Oedipus)'),
    ('2.1b', 'Structure: built on a repeating ground bass; overall ternary shape, A B A'),
    ('2.1c', 'Sonority: solo voice with continuo, such as harpsichord and bass viol'),
    ('2.1d', 'Word painting: melody shapes that show the words, such as falling notes on "drop"'),
    ('2.1e', 'Tonality and harmony: A minor, modulating to related keys; chromatic notes and dissonance (suspensions) for expression')])
s.card('Queen: Killer Queen', [
    ('2.2a', 'Context: rock song from the album Sheer Heart Attack (1974), written by Freddie Mercury'),
    ('2.2b', 'Structure: verses and choruses with an instrumental break built around a guitar solo'),
    ('2.2c', 'Sonority and studio: lead vocal, close backing vocal harmonies, piano, bass, drums, overdubbed and layered guitar parts'),
    ('2.2d', 'Melody and word painting: how the voice and backing vocals bring out the lyrics; syncopation and swung rhythm'),
    ('2.2e', 'Harmony and tonality: chromatic chords, key changes and their effect')])

s.sec('Area of study 3: Music for stage and screen')
s.card('Schwartz: Defying Gravity (Wicked)', [
    ('3.1a', 'Context: the Act 1 finale of the musical Wicked (2003); Elphaba decides to break free'),
    ('3.1b', 'Structure: sections follow the drama, with changes of tempo, metre and mood; a recurring "unlimited" motif'),
    ('3.1c', 'Sonority: voices (Elphaba and Glinda, ensemble) with pit orchestra, rock band and synthesisers'),
    ('3.1d', 'Vocal style: belting, dialogue-like sung sections and a big climax; how the music shows character'),
    ('3.1e', 'Melody, harmony and dynamics: key changes, building texture and dynamics towards the end')])
s.card('Williams: Star Wars, Main title and Rebel blockade runner', [
    ('3.2a', 'Context: film score for Star Wars Episode IV: A New Hope (1977), recorded by a full symphony orchestra'),
    ('3.2b', 'Leitmotifs: themes linked to characters and ideas, and how they are changed to tell the story'),
    ('3.2c', 'Sonority: large orchestra; brass fanfares, percussion, strings; how orchestration creates excitement and tension'),
    ('3.2d', 'Melody and rhythm: fanfare figures, triplets, wide leaps; ostinato and changes of tempo for the action'),
    ('3.2e', 'Harmony and tonality: B flat major for the main theme, then more dissonant, chromatic music for the battle')])

s.sec('Area of study 4: Fusions')
s.card('Afro Celt Sound System: Release', [
    ('4.1a', 'Context: from Volume 2: Release (1999); fuses Celtic, West African and electronic dance music'),
    ('4.1b', 'Sonority: uilleann pipes, whistles and bodhrán; African drums and kora; synths, samples and drum loops'),
    ('4.1c', 'Vocals: Sinéad O\'Connor in English and Iarla Ó Lionáird singing in Irish'),
    ('4.1d', 'Texture and structure: layers added and taken away over riffs, ostinatos and drones; how the piece builds'),
    ('4.1e', 'Tonality and rhythm: modal melodies; repeated dance-music beat with syncopation')])
s.card('Esperanza Spalding: Samba Em Preludio', [
    ('4.2a', 'Context: from the album Esperanza (2008); a Brazilian song by Baden Powell and Vinicius de Moraes, arranged as jazz'),
    ('4.2b', 'Sonority: voice and double bass (both Spalding), acoustic guitar; sung in Portuguese'),
    ('4.2c', 'Fusion: Brazilian bossa nova and samba with jazz harmony and improvisation'),
    ('4.2d', 'Tempo and rhythm: free, rubato sections and a steadier groove; syncopated Latin rhythms'),
    ('4.2e', 'Harmony and melody: minor key, extended jazz chords (sevenths, ninths), chromatic movement')])

s.sec('Listening skills')
s.card('Pitch, melody and harmony', [
    ('E1', 'Melodic devices: sequence, ostinato, riff, pedal, drone, ornaments, conjunct and disjunct movement'),
    ('E2', 'Cadences: perfect, imperfect, plagal and interrupted; recognising simple chord progressions'),
    ('E3', 'Consonance, dissonance, chromatic notes and suspensions')])
s.card('Tonality and structure', [
    ('E4', 'Major, minor, modal, pentatonic and chromatic; hearing a modulation, such as to the dominant or relative key'),
    ('E5', 'Forms: binary, ternary, rondo, theme and variations, ground bass, sonata form, verse and chorus, call and response')])
s.card('Sonority and texture', [
    ('E6', 'Recognising instruments and voices, playing techniques (pizzicato, tremolo) and articulation (legato, staccato)'),
    ('E7', 'Textures: monophonic, homophonic, polyphonic, unison, chordal, melody and accompaniment, imitation')])
s.card('Tempo, metre, rhythm and dynamics', [
    ('E8', 'Simple and compound time, pulse, tempo markings, rubato, accelerando and ritardando'),
    ('E9', 'Rhythmic devices: dotted rhythms, syncopation, triplets, swing; dynamics and their markings')])
s.card('Musical language and dictation', [
    ('L1', 'Staff notation: treble and bass clef notes, rhythms, key signatures up to four sharps and four flats'),
    ('L2', 'Chords and chord symbols, such as I, IV, V and G7'),
    ('L3', 'Dictation: completing a melody or a rhythm from what you hear')])
s.card('Contexts and the exam', [
    ('X1', 'How purpose, audience, time and place shape music; matching an unfamiliar piece to its style and era'),
    ('X2', 'Section A: questions on six of the set works, dictation, and an unfamiliar piece with a skeleton score'),
    ('X3', 'Section B (12 marks): an extended answer comparing a set work with an unfamiliar piece, using musical vocabulary')])

s.save('mus1mu0.json')
