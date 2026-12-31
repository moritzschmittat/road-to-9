"""Edexcel GCSE History 1HI0: all 17 options (specification Issue 3). Same style as s_hist.py, which wrote the first four.
Run in this folder, then python3 tools/build.py."""
from optlib import build

MED = [('Paper 1: Medicine in Britain, c1250 to present', [
  ('Medieval medicine, c1250 to c1500', ['Ideas about cause: God and the supernatural, the Four Humours, miasma; Hippocrates and Galen', 'Prevention and treatment: prayer, bloodletting, purging, remedies; physicians, apothecaries, barber surgeons; hospitals', 'The Black Death, 1348 to 1349: treatment and prevention']),
  ('Medical Renaissance, c1500 to c1700', ['Old and new ideas; Thomas Sydenham; the printing press and the Royal Society', 'Care at home and in hospitals; medical training and Vesalius', 'William Harvey and the circulation of the blood; the Great Plague in London, 1665']),
  ('Medicine in the 18th and 19th centuries', ['Pasteur\'s germ theory and Koch\'s work on microbes', 'Florence Nightingale and hospitals; anaesthetics and antiseptics; the Public Health Act, 1875', 'Jenner and vaccination; John Snow, cholera and the Broad Street pump, 1854']),
  ('Modern medicine, c1900 to present', ['Genetic and lifestyle causes; better diagnosis: blood tests, scans and monitors', 'The NHS; magic bullets, antibiotics and high-tech treatment; mass vaccination and government campaigns', 'Fleming, Florey and Chain: penicillin; the fight against lung cancer']),
  ('Change over time: factors', ['The Church and government, science and technology, attitudes in society: how they drove or held back change'])]),
 ('Paper 1: The British sector of the Western Front, 1914 to 1918', [
  ('The trenches and medical conditions', ['Ypres, the Somme, Arras and Cambrai; how trenches were built; the problems of terrain and transport', 'Illness in the trenches; wounds from rifles and explosives, shrapnel, infection, gas']),
  ('Treating the wounded', ['The RAMC and FANY; stretcher bearers and ambulances', 'Stages of treatment: aid post, dressing station, casualty clearing station, base hospital; the hospital under Arras', 'The Thomas splint, mobile x-ray units, the blood bank at Cambrai']),
  ('Medicine at the time and sources', ['What was known about infection, aseptic surgery, x-rays and blood transfusion', 'National and local sources: army records, reports, newspapers, personal accounts, photographs; their strengths and weaknesses; framing a follow-up question'])])]

WAR = [('Paper 1: Warfare and British society, c1250 to present', [
  ('Medieval warfare, c1250 to c1500', ['Infantry, archers and knights; the longbow, gunpowder and cannon; the decline of the knight', 'Recruiting and training; impact on civilians: feudal duties and plunder', 'Falkirk, 1298; Agincourt, 1415']),
  ('Early modern warfare, c1500 to c1700', ['Musketeers, pikemen, dragoons and cavalry; the start of a standing army', 'Recruiting and training, including the New Model Army; requisitioning', 'Naseby, 1645']),
  ('Warfare in the 18th and 19th centuries', ['Rifles, field guns and heavy artillery; steam transport and mass production', 'Cardwell\'s reforms; impact on civilians; newspapers and photography in the Crimean and Boer Wars', 'Waterloo, 1815; Balaclava, 1854']),
  ('Modern warfare, c1900 to present', ['Machine guns, tanks, aircraft, radar, chemical and nuclear weapons; computers and guerrilla war', 'Conscription, women in the forces, a professional army; the Home Front, conscientious objectors, censorship and propaganda', 'The Western Front and the Somme, 1916; the Iraq War, 2003']),
  ('Change over time: factors', ['Governments and individuals, science, technology and communications, attitudes in society: how they drove or held back change'])]),
 ('Paper 1: London and the Second World War, 1939 to 1945', [
  ('London as a target', ['Why London mattered: government, port and industry; how easy it was to reach', 'Preparing in 1939: evacuation, shelters, gas masks', 'Black Saturday, 7 September 1940; bombs, incendiaries, V1 and V2; Deptford, 1944']),
  ('Life in London during the war', ['Air-raid precautions, Underground stations and Mickey\'s shelter', 'South Hallsville School, 1940, and Bethnal Green, 1943', 'Leisure, disruption and morale; the Royal Family, ministers and the Cabinet War Rooms; Dig for Victory']),
  ('Sources for wartime London', ['Local and national sources: council records, newspapers, Mass Observation, newsreels, memoirs; propaganda and censorship', 'Strengths and weaknesses of sources; framing a follow-up question'])])]

MIG = [('Paper 1: Migrants in Britain, c800 to present', [
  ('Migrants in medieval England, c800 to c1500', ['Why they came: Vikings, Normans, Jewish people and European traders; towns, wool and royal finance', 'Relations with the authorities and local people; the status of aliens; impact: the Danelaw, trade, culture, buildings', 'Viking York']),
  ('Migrants in early modern England, c1500 to c1700', ['Why they came from Europe and Africa: religion, cloth, trading companies and privateering', 'Relations with local people; impact on trade, industry, farming and culture', 'Flemish and Walloon weavers in Sandwich and Canterbury; the Huguenots']),
  ('Migrants in the 18th and 19th centuries', ['Why they came from Ireland, Europe and the Empire: industry, towns, transatlantic slavery', 'Relations with local people and the media; impact on culture, trade, politics and towns', 'Irish migrants in Liverpool; Jewish migrants in the East End']),
  ('Migrants in modern Britain, c1900 to present', ['World wars, the end of Empire, the Commonwealth and the EU; refugees; the Aliens Act, 1905, and the British Nationality Acts', 'Anti-immigration and equal rights movements; the Race Relations Act, 1965; impact on culture, politics and public services', 'Bristol in the mid-20th century; Asian migrants in Leicester from 1945']),
  ('Change over time: factors', ['Government and Church, religion, the economy, attitudes in society: how they shaped migration'])]),
 ('Paper 1: Notting Hill, c1948 to c1970', [
  ('Housing and Caribbean culture', ['Why people came from the Caribbean; crowded housing, slum landlords and Peter Rachman; the Notting Hill Housing Trust', 'Shops, markets, cafés, clubs and music; All Saints Road; pardner schemes']),
  ('Racism, policing and Black activism', ['The Notting Hill Riots, 1958; the murder of Kelso Cochrane; Mosley\'s Union Movement', 'Claudia Jones, the West Indian Gazette and the 1959 Caribbean Carnival', 'Frank Crichlow, the Mangrove and the Mangrove Nine; the British Black Panthers']),
  ('Notting Hill in context and sources', ['Rebuilding after the war and the need for workers; the Swinging Sixties and poverty in London', 'Local and national sources: newspapers, council and police records, census data, memoirs; their strengths and weaknesses; framing a follow-up question'])])]

SPA = [('Paper 2: Spain and the New World, c1490 to c1555', [
  ('Spain reaches the New World, c1490 to 1512', ['Spain\'s crusading spirit; Columbus and his sponsors; the first voyage, 1492', 'The Caribbean: La Navidad, Taínos and Caribs, gold; rivalry with Portugal and the Treaty of Tordesillas, 1494', 'Columbus as governor; Santo Domingo; smallpox, slavery and missionaries']),
  ('The conquistadors, 1513 to c1528', ['Balboa and the Pacific; Cuba and Panama; Magellan and the Philippines', 'Cortés and Montezuma; Aztecs and Tlaxcalans; the capture of Tenochtitlan', 'Cortés as governor; what happened to the Aztecs']),
  ('The Spanish Empire, c1528 to c1555', ['Pizarro and the Incas: Cajamarca, revolt and the siege of Cuzco', 'Silver, viceroys and encomiendas; Las Casas and the New Laws, 1542', 'Impact on Spain: gold and silver, treasure fleets, the slave trade, the House of Trade and the Council of the Indies'])])]

BAM = [('Paper 2: British America, 1713 to 1783', [
  ('British settlement in North America, 1713 to 1741', ['Growing colonies: immigration, social tension, trade in tobacco and tea, piracy', 'The slave trade and plantations; how enslaved people were treated; runaways in Spanish Florida', 'The Stono Rebellion, 1739; the New York Conspiracy, 1741; smuggling and the fur trade']),
  ('A disrupted society, 1742 to 1764', ['Religious revivals, the Enlightenment, newspapers and libraries; Benjamin Franklin', 'King George\'s War; the French and Indian War; the Treaty of Paris and the Proclamation of 1763', 'The Sugar Act, 1764; Pontiac\'s Rebellion; the Paxton Boys']),
  ('The loss of an empire, 1765 to 1783', ['The Stamp Act and the Sons of Liberty; the Boston Massacre and Tea Party; the Intolerable Acts; the Continental Congresses', 'Paine and Jefferson; the Declaration of Independence; Saratoga and Yorktown; French and Spanish help; the Peace of Paris', 'What the war meant for enslaved people, Native Americans and Loyalists'])])]

WES = [('Paper 2: The American West, c1835 to c1895', [
  ('The early settlement of the West, c1835 to c1862', ['The Plains Indians: tribes, way of life, beliefs about land, war and property', 'The Oregon Trail, Manifest Destiny, the Gold Rush, the Donner Party and the Mormons; early farming', 'The Permanent Indian Frontier; the Fort Laramie Treaty and the Indian Appropriations Act, 1851; lawlessness']),
  ('Development of the Plains, c1862 to c1876', ['The Homestead Act, the Pacific Railroad Act and the Transcontinental Railroad; the Timber Culture Act; law and order', 'Cattle: Iliff, McCoy and Goodnight; Abilene; cowboys; ranchers against homesteaders', 'Little Crow\'s War, Sand Creek and Red Cloud\'s War; reservations; the second Fort Laramie Treaty, 1868']),
  ('Conflicts and conquest, c1876 to c1895', ['New technology, the winter of 1886 to 1887 and the end of the open range; the Exodusters; the Oklahoma Land Rush, 1893', 'Billy the Kid, Wyatt Earp and the Johnson County War; Little Big Horn, 1876; Wounded Knee, 1890', 'The end of the buffalo, life on reservations, the Dawes Act, 1887'])])]

MID = [('Paper 2: Conflict in the Middle East, 1945 to 1995', [
  ('The birth of the state of Israel, 1945 to 1963', ['British withdrawal; Jewish and Arab aims; the King David Hotel; UN Resolution 181; the war of 1948 to 1949', 'Changed borders and Palestinian refugees; the Law of Return; relations with Egypt', 'Nasser; Gaza and Sinai; the Suez Crisis, 1956; the United Arab Republic']),
  ('The escalating conflict, 1964 to 1973', ['The Cairo Conference; tension with Syria and Jordan; the Six Day War, 1967', 'UN Resolution 242; occupied territories and refugees; the PLO, PFLP and Black September; Munich', 'Israel and Egypt; the Yom Kippur War, 1973']),
  ('Attempts at a solution, 1974 to 1995', ['The oil crisis and Kissinger\'s shuttle diplomacy; Sadat\'s visit; Camp David and the Treaty of Washington', 'Arafat at the UN; the PLO in Lebanon and the invasion of 1982; the First Intifada', 'Arafat renounces terrorism; the end of the Cold War and the Gulf War; the Oslo Accords; the treaty between Israel and Jordan'])])]

ASN = [('Paper 2: Anglo-Saxon and Norman England, c1060 to 1088', [
  ('Anglo-Saxon society and the succession crisis', ['Monarchy, earldoms, local government and law; economy, towns and villages; the Church', 'The House of Godwin; Harold\'s embassy to Normandy; the rising against Tostig; the death of Edward the Confessor']),
  ('The Norman invasion, 1066', ['Rival claims: William, Harald Hardrada, Edgar; the Witan and Harold\'s coronation', 'Gate Fulford and Stamford Bridge', 'Hastings and why William won: leadership, troops, tactics']),
  ('William I in power, 1066 to 1071', ['The earls submit; rewards, the Marcher earldoms, castles', 'Resistance: Edwin and Morcar; Edgar the Aethling and the North; Hereward the Wake at Ely']),
  ('The legacy of resistance and the Revolt of the Earls', ['The Harrying of the North; landownership; keeping royal power', 'The Revolt of the Earls, 1075: reasons, defeat, effects']),
  ('Norman England, 1066 to 1088', ['The feudal system; Stigand, Lanfranc and Church reform', 'Government: sheriffs, demesne, forest, the Domesday Book', 'Norman aristocracy, language and Bishop Odo; William, his sons and the disputed succession'])])]

RIJ = [('Paper 2: Richard I and King John, 1189 to 1216', [
  ('Feudal society and kingship', ['The feudal system; the role of the Church', 'Kingship; how Richard and John became king; the murder of Prince Arthur; their characters']),
  ('Royal government and English society', ['Governing without Richard and with John; royal income, scutage and the taxes of 1207', 'Farming, peasants and towns; Jewish people in England and the pogroms of 1189 to 1190']),
  ('Richard the Crusader King', ['What a crusade was; causes of the Third Crusade; who went and why', 'Philip II, Acre, Arsuf and the failure to retake Jerusalem; capture and ransom']),
  ('The loss of Normandy', ['The aims of Richard, John and Philip II; Château Gaillard', 'How Normandy was lost, 1204']),
  ('King John\'s downfall, 1205 to 1216', ['The quarrel with the Pope and the Interdict', 'Money, arbitrary power, the plot of 1212 and defeat in 1214', 'The rebellion of 1215, Magna Carta, the First Barons\' War and Prince Louis; William Marshal and England in 1216'])])]

ELI = [('Paper 2: Early Elizabethan England, 1558 to 1588', [
  ('Elizabeth\'s accession and religious settlement', ['England in 1558; legitimacy, gender, marriage; money and the French threat', 'The Religious Settlement of 1559; the Church of England', 'Puritan and Catholic challenges']),
  ('Mary, Queen of Scots, plots and revolts', ['Mary\'s claim and her arrival in England, 1568', 'The Revolt of the Northern Earls; the Ridolfi, Throckmorton and Babington plots; Walsingham\'s spies', 'Mary\'s execution, 1587']),
  ('War with Spain and the Armada', ['Political, religious and commercial rivalry; privateering and Drake', 'The Netherlands and Robert Dudley; the raid on Cadiz', 'The Armada: Spanish plans, why England won, consequences']),
  ('Education, leisure and the poor', ['Education at home, in schools and universities; sport, pastimes and the theatre', 'Why poverty and vagabondage grew; attitudes and policies towards the poor']),
  ('Exploration and Virginia', ['Why people explored; new technology; Drake sails around the world', 'Raleigh and Virginia: the attempt to settle and why it failed'])])]

RUS = [('Paper 3: Russia and the Soviet Union, 1917 to 1941', [
  ('Russia in 1917 and the February Revolution', ['Discontent, opposition and the impact of the First World War', 'Petrograd: strikes and mutiny; the Tsar abdicates']),
  ('The Provisional Government and the Bolshevik Revolution', ['Problems and weaknesses; Kerensky; the Kornilov Revolt', 'Lenin\'s return, the April Theses and the July Days', 'The seizure of power in October; Trotsky and Lenin']),
  ('The Bolsheviks take control, 1917 to 1921', ['The first decrees; the Constituent Assembly; the Treaty of Brest-Litovsk', 'The Civil War: causes, events and why the Bolsheviks won']),
  ('Lenin\'s Russia, 1918 to 1924', ['The Red Terror and the Cheka; the Kronstadt Mutiny; central control and the USSR', 'War Communism and the New Economic Policy', 'Changes for women, in education and in culture']),
  ('Stalin\'s rise to power, 1924 to 1928', ['Stalin and his rivals: Trotsky, Kamenev, Zinoviev, Bukharin', 'How he removed them']),
  ('Terror, propaganda and the cult of Stalin', ['The purges, the NKVD, labour camps and show trials', 'Censorship, socialist realism, education and religion; the 1936 Constitution', 'The cult of Stalin']),
  ('Collectivisation and the Five-Year Plans', ['Why and how farming was collectivised; the kulaks; famine in Ukraine', 'Gosplan, the Five-Year Plans and the Stakhanovites; successes and failures']),
  ('Life in the Soviet Union', ['Living and working conditions in town and countryside', 'Women: family, work and politics; the persecution of ethnic minorities'])])]

CHI = [('Paper 3: Mao\'s China, 1945 to 1976', [
  ('The Civil War, 1945 to 1949', ['The Communists and the Guomindang: strengths and weaknesses; Mao\'s role', 'Manchuria and the Huai-Hai Campaign; why the Communists won']),
  ('Establishing communist rule, 1949 to 1957', ['Mao\'s ideas and the role of the party', 'Terror; the Three Antis and Five Antis', 'The Hundred Flowers campaign and the Anti-Rightist purge']),
  ('Farming, communes and famine', ['Landlords attacked, land shared out, farms collectivised', 'The communes, Lysenkoism and the Great Famine; private farming returns']),
  ('Industry and the Great Leap Forward', ['The first Five-Year Plan, 1953 to 1957; Soviet help', 'The Great Leap Forward: aims, failures, the Lushan Conference; reform from 1962']),
  ('The Cultural Revolution', ['Why: the power struggle with Liu and Deng; the Socialist Education Movement', 'The Red Guards, Jiang Qing and the four olds; terror and destruction']),
  ('Effects and end of the Cultural Revolution', ['Purges; Lin Biao; effects on society, education and the economy', 'The army restores order; Zhou Enlai and Deng; young people sent to the countryside', 'The Gang of Four and Mao\'s death']),
  ('Control, family and women', ['Propaganda, censorship, the cult of Mao; Reform Through Labour', 'The Marriage Law, 1950, and the end of foot binding; family life and collectivisation']),
  ('Education, health and culture', ['Literacy and Pinyin; schools after 1966; barefoot doctors', 'Attacks on traditional culture and religion; revolutionary art'])])]

USA = [('Paper 3: The USA, 1954 to 1975', [
  ('Civil rights in the early 1950s', ['Segregation, discrimination and voting in the South; the NAACP and CORE', 'Brown v Topeka, 1954; Little Rock, 1957']),
  ('Montgomery and the opposition', ['The Montgomery Bus Boycott; Rosa Parks and Martin Luther King; the SCLC and the Civil Rights Act, 1957', 'The Ku Klux Klan and the murder of Emmett Till; White Citizens\' Councils; the Dixiecrats']),
  ('Protest and progress, 1960 to 1965', ['Greensboro and the sit-ins; the Freedom Riders; James Meredith', 'Birmingham and the March on Washington; Freedom Summer', 'Kennedy, Johnson and the Civil Rights Act, 1964; Selma and the Voting Rights Act, 1965']),
  ('Malcolm X, Black Power and civil rights to 1975', ['Malcolm X: beliefs, methods and change of view', 'Stokely Carmichael, the 1968 Olympics and the Black Panthers', 'Riots and the Kerner Report; King in the North and his assassination; progress by 1975']),
  ('The USA goes to war in Vietnam', ['Dien Bien Phu; Eisenhower and the domino theory; Diem', 'Kennedy and the Strategic Hamlet Program', 'Johnson, the Vietcong and the Gulf of Tonkin, 1964']),
  ('The nature of the war', ['Vietcong guerrilla tactics', 'Search and Destroy, Rolling Thunder and chemical weapons', 'The Tet Offensive, 1968']),
  ('Nixon\'s war', ['Vietnamisation and why it failed; the Nixon Doctrine', 'Cambodia, Laos and the bombing of North Vietnam']),
  ('Reactions at home', ['Opposition: students, television and the draft; My Lai and Lt Calley; Kent State', 'Support: fear of communism, the hard hats and the silent majority']),
  ('The end of the war', ['The peace negotiations and the Paris Peace Agreement, 1973; the cost to the USA', 'Why the USA failed: North Vietnam\'s strengths, American weaknesses, opposition at home'])])]

build('hist1hi0', 4, [
 ('Thematic study', 'Paper 1', 1, {}, [
  ('Crime and punishment', 'With Whitechapel · option 10', ['10.', 'W']), ('Medicine', 'With the Western Front · option 11', '11', MED),
  ('Warfare', 'With wartime London · option 12', '12', WAR), ('Migrants in Britain', 'With Notting Hill · option 13', '13', MIG)]),
 ('Period study', 'Paper 2', 1, {}, [
  ('Spain and the New World', 'c1490 to c1555 · P1', 'P1', SPA), ('British America', '1713 to 1783 · P2', 'P2', BAM), ('The American West', 'c1835 to c1895 · P3', 'P3', WES),
  ('The Cold War', '1941 to 1991 · P4', 'P4.'), ('Conflict in the Middle East', '1945 to 1995 · P5', 'P5', MID)]),
 ('British depth study', 'Paper 2', 1, {}, [
  ('Anglo-Saxon and Norman England', 'c1060 to 1088 · B1', 'B1', ASN), ('Richard I and King John', '1189 to 1216 · B2', 'B2', RIJ),
  ('Henry VIII and his ministers', '1509 to 1540 · B3', 'B3.'), ('Early Elizabethan England', '1558 to 1588 · B4', 'B4', ELI)]),
 ('Modern depth study', 'Paper 3', 1, {}, [
  ('Russia and the Soviet Union', '1917 to 1941 · option 30', '30', RUS), ('Weimar and Nazi Germany', '1918 to 1939 · option 31', '31.'),
  ('Mao\'s China', '1945 to 1976 · option 32', '32', CHI), ('The USA', '1954 to 1975 · option 33', '33', USA)])],
 ['X'], {'X1.1': ('Paper 1 questions', ['Historic environment: describe two features; how useful are two sources; a follow-up enquiry', 'Thematic study: explain a similarity or difference; explain why (12); how far do you agree (16 plus 4 for spelling and grammar)']),
         'X2.1': ('Paper 2 questions', ['Period study: explain two consequences; write a narrative account; explain the importance of two events', 'British depth study: describe two features; explain why (12); how far do you agree (16)'])}, note='')
