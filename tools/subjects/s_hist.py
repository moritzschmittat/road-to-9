from mk import Subj
s = Subj('hist1hi0', 'History', 'Edexcel GCSE 1HI0',
         'https://qualifications.pearson.com/en/qualifications/edexcel-gcses/history-2016.html',
         icon='hist', papers=[['Paper 1: Thematic study and historic environment', '2027-05-20'], ['Paper 2: Period study and British depth study', '2027-05-28'], ['Paper 3: Modern depth study', '2027-06-09']],
         past='https://qualifications.pearson.com/en/qualifications/edexcel-gcses/history-2016.coursematerials.html',
         qual=('Edexcel GCSE History', '1HI0', 'edexcel-gcse-history'))
s.d['note'] = 'Options: 10 Crime and punishment with Whitechapel, P4 Cold War, B3 Henry VIII, 31 Weimar and Nazi Germany'

s.sec('Paper 1: Crime and punishment in Britain, c1000 to present')
s.card('Medieval crime, c1000 to c1500', [
    ('10.1.1', 'Crimes against the person, property and authority; poaching as a social crime; Norman Forest Laws'),
    ('10.1.2', 'Tithings, hue and cry, parish constables; fines, corporal and capital punishment; Wergild'),
    ('10.1.3', 'The Church: sanctuary, benefit of clergy, trial by ordeal and why it ended')])
s.card('Early modern crime, c1500 to c1700', [
    ('10.2.1', 'Heresy, treason, vagabondage and witchcraft as crimes'),
    ('10.2.2', 'Town watchmen; transportation and the start of the Bloody Code'),
    ('10.2.3', 'The Gunpowder Plotters, 1605; Matthew Hopkins and the witch-hunts of 1645 to 1647')])
s.card('Crime in the 18th and 19th centuries', [
    ('10.3.1', 'Highway robbery, poaching, smuggling; end of witchcraft trials; the Tolpuddle Martyrs'),
    ('10.3.2', 'The Fielding brothers, new police forces and the CID; end of transportation, public execution and the Bloody Code'),
    ('10.3.3', 'Prison reform: John Howard, Elizabeth Fry, Pentonville and the separate system, Robert Peel')])
s.card('Crime in modern Britain, c1900 to present', [
    ('10.4.1', 'New forms of theft and smuggling (such as cybercrime and people smuggling); driving, race and drug crimes'),
    ('10.4.2', 'Neighbourhood Watch; specialised, scientific and preventive policing'),
    ('10.4.3', 'Abolition of the death penalty, open prisons, young offenders, non-custodial sentences'),
    ('10.4.4', 'Conscientious objectors in both World Wars; the Derek Bentley case')])
s.card('Change over time: factors', [
    ('10.5', 'Attitudes in society, the Church and government, science and technology: how they drove or held back change')])
s.sec('Paper 1: Whitechapel, c1870 to c1900')
s.card('Whitechapel: place and people', [
    ('W1', 'Housing, overcrowding, the Peabody Estate, workhouses, poverty and discontent'),
    ('W2', 'Lodging houses, pubs, unemployment; Irish and Eastern European Jewish migration')])
s.card('Policing Whitechapel and Jack the Ripper', [
    ('W3', 'H Division and the beat constable; gangs, alcohol, prostitution, attacks on Jewish people'),
    ('W4', 'Detective methods, police cooperation problems, the Ripper case, the press, the Vigilance Committee'),
    ('W5', 'The Metropolitan Police, CID, Sir Charles Warren and public attitudes')])
s.card('Sources for Whitechapel', [
    ('W6', 'Local and national sources: census, Booth\'s survey, police and workhouse records, newspapers, Punch'),
    ('W7', 'Strengths and weaknesses of sources; framing a follow-up question')])

s.sec('Paper 2: Superpower relations and the Cold War, 1941 to 1991')
s.card('Origins of the Cold War, 1941 to 1947', [
    ('P4.1.1', 'The Grand Alliance; Tehran, Yalta and Potsdam'),
    ('P4.1.2', 'Ideological differences; Stalin, Truman and Churchill; the atomic bomb, Long and Novikov telegrams, satellite states')])
s.card('The Cold War develops, 1947 to 1956', [
    ('P4.1.3', 'Truman Doctrine and Marshall Plan; Cominform, Comecon and NATO'),
    ('P4.1.4', 'Berlin blockade and airlift; two Germanies'),
    ('P4.1.5', 'The arms race, the Warsaw Pact, the Hungarian Uprising 1956 and the reaction')])
s.card('Cold War crises, 1958 to 1970', [
    ('P4.2.1', 'Berlin refugees, the 1958 ultimatum, summits; the Berlin Wall and Kennedy\'s visit'),
    ('P4.2.2', 'Cuban Revolution, Bay of Pigs, the Cuban Missile Crisis and its consequences, the hotline and arms treaties'),
    ('P4.2.3', 'Prague Spring, Brezhnev Doctrine and the reaction')])
s.card('The end of the Cold War, 1970 to 1991', [
    ('P4.3.1', 'Détente: SALT 1, Helsinki Accords, SALT 2'),
    ('P4.3.2', 'Afghanistan, the Carter Doctrine, Olympic boycotts; Reagan, SDI and the Second Cold War'),
    ('P4.3.3', 'Gorbachev, the fall of the Berlin Wall, collapse of the USSR and the Warsaw Pact')])

s.sec('Paper 2: Henry VIII and his ministers, 1509 to 1540')
s.card('Henry VIII and Wolsey, 1509 to 1529', [
    ('B3.1.1', 'England in 1509; Henry\'s character, aims and style of government'),
    ('B3.1.2', 'Wolsey\'s rise, reforms (enclosures, finance, justice, Eltham Ordinances) and the Amicable Grant'),
    ('B3.1.3', 'Wolsey\'s foreign policy: Treaty of London, Field of the Cloth of Gold, problems in the 1520s')])
s.card('The annulment and Wolsey\'s fall', [
    ('B3.1.4', 'Catherine of Aragon and the succession; the annulment, Pope Clement VII, the Boleyns, Wolsey\'s fall')])
s.card('Henry VIII and Cromwell, 1529 to 1540', [
    ('B3.2.1', 'Cromwell\'s rise and role as Chief Minister'),
    ('B3.2.2', 'The fall of Anne Boleyn, Jane Seymour, Anne of Cleves'),
    ('B3.2.3', 'Reform of government and finance; use of parliament'),
    ('B3.2.4', 'Cromwell\'s fall in 1540')])
s.card('The Reformation and its impact', [
    ('B3.3.1', 'Break with Rome: Acts of Succession and Supremacy, oaths and treason laws'),
    ('B3.3.2', 'Opposition: Elizabeth Barton, John Fisher, Thomas More; Cranmer and Cromwell\'s changes to the Church')])
s.card('Monasteries and the Pilgrimage of Grace', [
    ('B3.3.3', 'Religious houses, the 1535 commissions, the dissolution, winners and losers'),
    ('B3.3.4', 'The Pilgrimage of Grace 1536: causes, events, Aske and Norfolk')])

s.sec('Paper 3: Weimar and Nazi Germany, 1918 to 1939')
s.card('Weimar Republic: birth and early crises, 1918 to 1923', [
    ('31.1.1', 'End of the war, the Kaiser abdicates, the armistice; strengths and weaknesses of the constitution'),
    ('31.1.2', 'Stab in the back, Versailles, Spartacists, Freikorps, Kapp Putsch'),
    ('31.1.3', '1923: hyperinflation and the Ruhr occupation')])
s.card('The Golden Years, 1924 to 1929', [
    ('31.1.4', 'Stresemann, Rentenmark, Dawes and Young Plans, American loans; Locarno and the League'),
    ('31.1.5', 'Living standards, women, and culture: architecture, art and cinema')])
s.card('Hitler\'s rise, 1919 to 1928', [
    ('31.2.1', 'Hitler joins the DAP; the Twenty-Five Points; the SA'),
    ('31.2.2', 'The Munich Putsch and Mein Kampf; limited support and the Bamberg Conference')])
s.card('Hitler becomes Chancellor, 1929 to 1933', [
    ('31.2.3', 'Depression, unemployment, communist support; why Nazi support grew'),
    ('31.2.4', 'The 1932 elections; Hindenburg, von Papen and Hitler\'s appointment')])
s.card('Creating a dictatorship and the police state', [
    ('31.3.1', 'Reichstag Fire, Enabling Act, banning parties and unions; Night of the Long Knives; Führer and army oath'),
    ('31.3.2', 'Gestapo, SS, concentration camps; control of the courts')])
s.card('Propaganda, the Churches and opposition', [
    ('31.3.3', 'Goebbels: censorship, media, rallies, the 1936 Olympics, culture; the Concordat and Reich Church'),
    ('31.3.4', 'Support and opposition: Niemöller, Swing Youth, Edelweiss Pirates')])
s.card('Life in Nazi Germany: women, youth and work', [
    ('31.4.1', 'Women and the family'),
    ('31.4.2', 'Hitler Youth, League of German Maidens, schools and teachers'),
    ('31.4.3', 'Reducing unemployment; Labour Front, Strength Through Joy, Beauty of Labour; living standards')])
s.card('Persecution of minorities', [
    ('31.4.4', 'Racial beliefs; Slavs, Roma and Sinti, gay people, disabled people; the 1933 boycott, Nuremberg Laws, Kristallnacht')])

s.sec('Exam skills')
s.card('Paper 1 questions', [
    ('X1.1', 'Whitechapel: describe two features; how useful are two sources; a follow-up enquiry'),
    ('X1.2', 'Crime and punishment: explain a similarity or difference; explain why (12); how far do you agree (16 plus 4 for spelling and grammar)')], k='skill')
s.card('Paper 2 questions', [
    ('X2.1', 'Cold War: explain two consequences; write a narrative account; explain the importance of two events'),
    ('X2.2', 'Henry VIII: describe two features; explain why (12); how far do you agree (16)')], k='skill')
s.card('Paper 3 questions', [
    ('X3.1', 'Inference from a source; explain why (12)'),
    ('X3.2', 'How useful are two sources; how and why two interpretations differ; how far do you agree with an interpretation (16 plus 4)')], k='skill')
s.save('hist1hi0.json')
