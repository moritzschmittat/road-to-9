"""AQA GCSE History 8145: all 16 options (specification at a glance; historic environment sites for 2027 from AQA's autumn 2026 update).
The site of each British depth study changes every year: update the four 'Historic environment' topics for 2028.
Run in this folder, then python3 tools/build.py."""
from optlib import build

A1A = [('Paper 1A: America, 1840–1895', [
  ('Going west: ideas and reasons', ['Changing views of the Great American Desert', 'Manifest Destiny', 'Reasons for leaving the East and for going west']),
  ('The Mormons', ['Persecution and Brigham Young’s leadership', 'The journey to the Great Salt Lake and how they made it work', 'The Mountain Meadows Massacre, 1857, and its aftermath']),
  ('Pioneer farmers and miners', ['The trails west and their dangers', 'Hardships of the first farmers', 'The gold rush of 1849 and life in mining towns']),
  ('The Plains Indians', ['Way of life: buffalo, horses, beliefs about land and nature', 'Early government policy and the Permanent Indian Frontier', 'How relations with settlers changed']),
  ('Conflict on the Plains, 1851–1867', ['The Fort Laramie Treaty, 1851, and why concentration failed', 'The Indian Wars, 1862–1867, and the Sand Creek Massacre', 'Fetterman’s Trap']),
  ('Causes of the American Civil War', ['Differences between North and South; slavery', 'Westward expansion, free states and the Missouri Compromise', 'Abolitionists and John Brown', 'Lincoln’s election and the break-up of the Union']),
  ('The Civil War and its impact', ['Abraham Lincoln and Jefferson Davis as leaders', 'Social and economic impact on civilians']),
  ('Reconstruction, 1866–1877', ['The end of slavery: constitutional amendments and civil rights laws', 'Reconstruction in the South; carpetbaggers', 'Federal power against state power']),
  ('Homesteaders', ['Who they were and why they came', 'Government land laws and the railroads', 'Problems of farming on the Plains and how they were solved']),
  ('The end of the Plains Indians’ way of life', ['Small reservations and attitudes after 1865', 'The Battle of the Little Bighorn, 1876', 'The Dawes Act, 1887', 'Wounded Knee, 1890, and the closing of the frontier'])])]

A1B = [('Paper 1A: Germany, 1890–1945', [
  ('Kaiser Wilhelm II and his Germany', ['The Kaiser’s rule and the growth of parliament', 'Prussian militarism and the Navy Laws', 'Industrialisation, social reform and socialism']),
  ('The impact of the First World War', ['War weariness, economic problems and defeat', 'The end of the monarchy', 'Reparations, the Ruhr occupation and hyperinflation']),
  ('Weimar in crisis, 1919–1923', ['The new democracy', 'The Spartacists and the Kapp Putsch', 'The Munich Putsch']),
  ('The Stresemann era, 1924–1929', ['The new currency, the Dawes Plan and the Young Plan', 'How far Germany recovered', 'Weimar culture']),
  ('The Depression and the rise of the Nazis', ['Impact of the Depression', 'Growing support for extremist parties, 1928–1932', 'The SA and Hitler’s appeal']),
  ('Hitler becomes Chancellor', ['The elections of 1932', 'Papen, Hindenburg and the appointment in January 1933', 'Why Weimar democracy failed']),
  ('Creating a dictatorship', ['The Reichstag Fire and the Enabling Act', 'Parties and trade unions removed', 'The Night of the Long Knives; Hitler as Führer']),
  ('The Nazi economy and the war', ['Employment, public works and rearmament', 'Self-sufficiency; who gained and who lost', 'War at home: bombing, rationing, labour shortages, refugees']),
  ('Women, young people and the Churches', ['Policies towards women', 'Youth groups and education', 'Control of the Churches']),
  ('Racial policy and persecution', ['Nazi racial ideas and policy', 'Persecution of Jewish people and other groups', 'The Final Solution']),
  ('Propaganda and the police state', ['Goebbels, propaganda and censorship', 'Nazi culture', 'Himmler, the SS and the Gestapo']),
  ('Opposition and resistance', ['The White Rose, Swing Youth and Edelweiss Pirates', 'The July bomb plot, 1944', 'Why opposition was limited'])])]

A1D = [('Paper 1A: America, 1920–1973', [
  ('The Boom', ['Mass production: Ford and the motor industry', 'Advertising, consumer goods and hire purchase', 'Republican policies and the stock market boom', 'Who missed out']),
  ('Social and cultural change in the 1920s', ['Cinema and jazz', 'The position of women; flappers']),
  ('A divided society', ['Prohibition and organised crime', 'Immigrants, racial tension and the Ku Klux Klan', 'The Red Scare; Sacco and Vanzetti']),
  ('The Depression', ['Unemployment, farmers and businesses', 'Hoover’s response and why he became unpopular', 'Roosevelt’s election, 1932']),
  ('The New Deal', ['What it did for different groups', 'Successes and limits', 'Opposition, including the Supreme Court', 'Roosevelt’s part in it; popular culture in the 1930s']),
  ('The impact of the Second World War', ['Economic recovery: Lend-Lease and exports', 'African-Americans in the war years', 'Women in the war years']),
  ('Post-war society', ['Prosperity and consumerism', 'McCarthyism', 'Rock and roll and television']),
  ('Segregation and peaceful protest', ['Segregation laws and life in the 1950s', 'Martin Luther King and peaceful campaigns']),
  ('Black Power and the Civil Rights Acts', ['Malcolm X and the Black Power movement', 'The Civil Rights Acts of 1964 and 1968', 'How much changed']),
  ('Kennedy, Johnson and the Great Society', ['Poverty', 'Education and health']),
  ('Feminist movements', ['Equal pay and the National Organization for Women', 'Roe v Wade, 1973, and the equal rights ruling, 1972', 'Opposition to the Equal Rights Amendment'])])]

A2A = [('Paper 1B: The First World War, 1894–1918', [
  ('Alliances and crises', ['The two alliance systems', 'Crises in Morocco, 1905 and 1911', 'Crises in the Balkans']),
  ('Anglo-German rivalry', ['The Kaiser’s aims and colonial tension', 'The naval race']),
  ('The outbreak of war', ['The assassination at Sarajevo', 'The July Crisis', 'The Schlieffen Plan and Belgium', 'Who was responsible']),
  ('The Schlieffen Plan fails', ['Why it failed', 'The Battle of the Marne', 'The start of stalemate']),
  ('War on the Western Front', ['Trench warfare: tactics and weapons', 'The war of attrition']),
  ('Key battles', ['Verdun', 'The Somme', 'Passchendaele', 'Reasons, events and significance of each']),
  ('The wider war', ['Gallipoli and its failure', 'Jutland and the war at sea', 'U-boats and convoys']),
  ('Russia leaves, America joins', ['Revolution and Russia’s withdrawal', 'Why the USA entered and what it changed']),
  ('Military developments in 1918', ['New tactics and technology', 'The German spring offensive', 'The Allied advance']),
  ('Germany surrenders', ['The impact of the blockade', 'The Kaiser’s abdication and the armistice', 'Haig and Foch: what they contributed'])])]

A2B = [('Paper 1B: The inter-war years, 1918–1939', [
  ('The aims of the peacemakers', ['The armistice', 'Wilson, Clemenceau and Lloyd George', 'How far each got what he wanted']),
  ('The Treaty of Versailles', ['Territory', 'Military limits', 'War guilt and reparations']),
  ('The impact of the peace settlement', ['German reactions', 'The wider settlement and the new states', 'Strengths and weaknesses']),
  ('The League of Nations in the 1920s', ['How it was set up, membership and powers', 'Its agencies', 'Successes and failures: Åland Islands, Upper Silesia, Vilna, Corfu, Bulgaria']),
  ('Diplomacy outside the League', ['The Locarno treaties', 'The Kellogg-Briand Pact']),
  ('The collapse of the League', ['The effects of the Depression', 'The Manchurian crisis', 'The Abyssinian crisis', 'Why it could not prevent war in 1939']),
  ('Hitler’s aims and rearmament', ['What Hitler wanted', 'Rearmament and conscription', 'The Stresa Front and the Anglo-German Naval Agreement']),
  ('Tension grows, 1936–1938', ['The Rhineland', 'Mussolini and the Axis', 'The Anschluss', 'Arguments for and against appeasement']),
  ('The Sudeten crisis and Munich', ['The crisis of 1938', 'The Munich agreement and reactions to it']),
  ('The outbreak of war', ['The end of Czechoslovakia', 'The Nazi-Soviet Pact', 'The invasion of Poland', 'Who was responsible'])])]

A2D = [('Paper 1B: Conflict and tension in Asia, 1950–1975', [
  ('Causes of the Korean War', ['Korean nationalism and the division of the country', 'The North’s invasion', 'How the USA and the UN responded']),
  ('The Korean War: UN campaign and Chinese intervention', ['The landing at Inchon and the advance north', 'China enters the war', 'MacArthur is sacked']),
  ('The end of the Korean War', ['Stalemate and peace talks', 'The armistice', 'Impact on Korea and on the UN']),
  ('The end of French rule in Vietnam', ['Dien Bien Phu', 'The Geneva Agreement', 'Civil war in the South; the Vietcong']),
  ('The USA gets involved', ['The Domino Theory', 'Eisenhower and Kennedy', 'Strategic Hamlets']),
  ('Johnson’s War', ['The Gulf of Tonkin', 'Vietcong tactics and the American response', 'Mass bombing', 'My Lai']),
  ('The Tet Offensive and growing protest', ['The Tet Offensive, 1968, and its impact', 'Demands for peace and student protests']),
  ('Nixon’s War', ['Vietnamisation', 'Bombing and chemical warfare', 'Laos and Cambodia']),
  ('Opposition to the war', ['Kent State', 'Television and the media', 'The Watergate affair']),
  ('The end of the Vietnam War', ['The Paris peace talks and Kissinger', 'American withdrawal', 'The fall of Saigon and the cost of the war'])])]

A2E = [('Paper 1B: The Gulf and Afghanistan, 1990–2009', [
  ('Tension in the Gulf', ['The region after the Iran-Iraq war', 'Oil', 'The link with the Israeli-Palestinian conflict']),
  ('The Gulf War, 1990–1991', ['Saddam Hussein invades Kuwait', 'The UN response and the coalition campaign', 'Consequences for Iraq and the region']),
  ('Al-Qaeda and 11 September', ['Al-Qaeda’s aims', 'Osama bin Laden', 'The attacks of 11 September 2001 and reactions to them']),
  ('Afghanistan and the Taliban', ['The Taliban regime', 'Its reputation as a rogue state', 'Its links with Al-Qaeda']),
  ('The war on terror', ['President Bush’s aims', 'The campaign of 2001 and the end of Taliban rule', 'Problems facing Karzai’s government', 'The Taliban return']),
  ('Iraq under Saddam Hussein', ['How Kurds and Shia Muslims were treated', 'The role of the UN', 'The debate about links with Al-Qaeda']),
  ('The invasion of Iraq, 2003', ['Weapons inspectors and weapons of mass destruction', 'Oil and other motives; international opposition', 'The campaign and Saddam’s downfall']),
  ('Iraq after the invasion', ['The insurgency', 'Elections', 'The surge of 2007', 'The impact on global terrorism; the situation by 2009'])])]

T2B = [('Paper 2A: Power and the people, c1170 to present', [
  ('King John and Magna Carta', ['The barons and their complaints', 'Magna Carta, 1215', 'Its short and long-term impact']),
  ('Henry III, Simon de Montfort and parliament', ['Henry III and his barons', 'The Provisions of Oxford', 'The Parliament of 1265']),
  ('The Peasants’ Revolt', ['Causes', 'What the rebels and the government did', 'Impact']),
  ('The Pilgrimage of Grace', ['Causes: religious, economic and political', 'Henry VIII’s response', 'What it meant for royal power']),
  ('The English Revolution', ['Divine right and quarrels with parliament', 'The New Model Army and radical ideas', 'The trial and execution of Charles I', 'Cromwell and the Commonwealth']),
  ('The American Revolution', ['Causes: representation and tax', 'The war and independence', 'Impact on Britain and America']),
  ('Extending the vote', ['Radical protest', 'The Great Reform Act, 1832', 'Chartism: methods and impact']),
  ('Protest and reform in the 19th century', ['The Anti-Slavery movement', 'The Anti-Corn Law League', 'Factory and social reformers']),
  ('Workers’ movements', ['The GNCTU and the Tolpuddle Martyrs', 'New Model Unions', 'New unionism: the match girls’ and dockers’ strikes']),
  ('Women’s rights', ['The campaign for the vote: suffragists, suffragettes and the Pankhursts', 'Government responses and the vote', 'Progress towards equality in the 20th century']),
  ('Workers’ rights in the 20th century', ['The General Strike, 1926', 'Trade union reform later in the century']),
  ('Minority rights', ['A multi-racial society after the Second World War', 'Discrimination, protest and reform', 'The Brixton Riots and the Scarman Report']),
  ('Factors across time', ['War, religion, chance and the economy', 'Government and communication', 'Ideas such as equality, democracy and representation', 'Role of individuals; how factors combine'])])]

T2C = [('Paper 2A: Migration, empires and the people, c790 to present', [
  ('Vikings and Anglo-Saxons', ['Invasion and settlement; the Danelaw', 'Alfred the Great and Wessex', 'Cnut, Emma of Normandy and the North Sea Empire']),
  ('Normans and the Angevin Empire', ['England and France after 1066', 'Henry II and the invasion of Ireland', 'John’s losses']),
  ('The Hundred Years’ War', ['What happened', 'How it helped to shape an English identity']),
  ('Sugar and the Caribbean', ['Piracy and plunder', 'John Hawkins and the slave trade', 'Settlements and plantations', 'Impact on Britain and the Caribbean']),
  ('Colonies in North America', ['Raleigh and Jamestown', 'The Pilgrim Fathers', 'Indigenous peoples and indentured servants', 'The loss of the American colonies']),
  ('Migrants to and from Britain, 1500–1800', ['Huguenots', 'The Ulster plantations', 'The Highland Clearances']),
  ('Britain and India', ['The East India Company, Clive and Hastings', 'The Rebellion of 1857', 'Impact on India and on Britain']),
  ('Britain and Africa', ['Trade and missionaries; South Africa and Egypt', 'The Scramble for Africa; Cecil Rhodes', 'The Boer War', 'Imperial propaganda']),
  ('Migration in the age of empire', ['Irish and Jewish migration', 'Transportation to Australia; migration from Asia to Africa', 'From countryside to town within Britain']),
  ('The end of Empire', ['The impact of two World Wars and Suez', 'Nationalism in India: Gandhi', 'Independence in Africa: Nkrumah and Kenyatta']),
  ('The legacy of Empire', ['Windrush and Caribbean migration; Claudia Jones', 'Migration from Asia and Africa, including Uganda', 'The Commonwealth and the Falklands War']),
  ('Britain and Europe', ['The effects of the Second World War and the Cold War', 'European Union membership', 'Migration to and from Europe']),
  ('Factors across time', ['War, religion, chance and the economy', 'Government and communication', 'Ideas such as imperialism and civilisation', 'Role of individuals; how factors combine'])])]

D2A = [('Paper 2B: Norman England, c1066–c1100', [
  ('The claims to the throne', ['The death of Edward the Confessor', 'Harold Godwinson, Harald Hardrada, William and Edgar: their claims']),
  ('Stamford Bridge and the invasion', ['The Battle of Stamford Bridge', 'William’s preparations and landing', 'Anglo-Saxon and Norman armies compared']),
  ('Keeping control: castles and revolts', ['Castles', 'Revolts, 1067–1075', 'The Harrying of the North', 'William as a leader; William II’s inheritance']),
  ('Feudalism and government', ['Landholding, lordship and military service', 'What the Normans kept and what they changed', 'Justice: ordeals and murdrum', 'The Domesday Book']),
  ('Life in towns and villages', ['Work, buildings and food', 'How towns grew', 'Forest law']),
  ('The Norman Church', ['The Anglo-Saxon Church before 1066', 'Lanfranc’s reforms; new cathedrals', 'The Church’s wealth and courts']),
  ('Kings, Church and Pope', ['William I and the papacy', 'William II and the Church', 'The Investiture Controversy']),
  ('Monasteries, language and learning', ['Norman reforms and new abbeys', 'Life in a monastery', 'Schools and education; Latin, French and English']),
  ('Historic environment 2027: the Battle of Hastings', ['The site: the ridge, the slopes and the armies’ positions', 'Events and tactics: shield wall, cavalry, feigned retreats', 'Why William won', 'What the battle and its site tell us about the Conquest'])])]

D2B = [('Paper 2B: Medieval England, Edward I, 1272–1307', [
  ('Edward becomes king', ['Henry III’s legacy and the Barons’ Wars', 'Problems when he came to the throne; the nobles', 'Edward’s character']),
  ('Government and the rights of the king', ['Robert Burnell and the Hundred Rolls', 'The Statutes of Westminster and Mortmain', 'The Quo Warranto inquiries']),
  ('Parliament', ['How Edward used parliaments', 'The Model Parliament, 1295']),
  ('Trade, towns and villages', ['Farming and the wool trade; the wool tax', 'Italian bankers and the Statute of Merchants', 'The recoinage']),
  ('The Jewish community', ['Life and restrictions under Edward', 'The expulsion of 1290: reasons and impact']),
  ('Education and learning', ['The Church and the universities', 'Roger Bacon and Duns Scotus']),
  ('Law, crime and punishment', ['Courts, trials and punishments', 'The Statutes of Gloucester, 1278, and Winchester, 1285']),
  ('Medieval warfare and the conquest of Wales', ['Cavalry, infantry and siege warfare', 'The Welsh Wars, 1277 and 1282–1283', 'The Statute of Rhuddlan and castle building; the cost']),
  ('War with Scotland', ['The Great Cause: Balliol and Bruce', 'The Scottish campaigns; William Wallace', 'How far Edward earned the name Hammer of the Scots']),
  ('Historic environment 2027: the Battle of Stirling Bridge', ['The site: the narrow bridge, the river and the ground', 'The armies and their leaders: Wallace, Moray and Surrey', 'Events and tactics', 'Why the Scots won and what changed'])])]

D2D = [('Paper 2B: Restoration England, 1660–1685', [
  ('The Restoration of the monarchy', ['The legacy of the Civil War and Cromwell', 'The return of Charles II and the settlement']),
  ('Charles II and Parliament', ['Relations with Parliament; money and religion', 'The Cabal and the first parties', 'Ruling without Parliament from 1681']),
  ('The Catholic question', ['James, Duke of York, and the succession', 'The Popish Plot and the Exclusion Bill', 'The Rye House Plot']),
  ('Charles II’s court', ['His character', 'Fashion and court life', 'What the court was for']),
  ('The Great Plague, 1665', ['Causes and what people believed', 'Responses', 'Results']),
  ('The Great Fire, 1666', ['Causes and what people believed', 'Responses and results', 'Rebuilding London; Christopher Wren']),
  ('Restoration culture', ['Theatre and comedy; women on stage', 'Coffee houses', 'The Royal Society; Samuel Pepys']),
  ('Land and trade', ['The East India Company and Bombay; Hudson Bay; Tangier', 'Henry Morgan and Jamaica', 'Mercantilism, the Navigation Acts and the slave trade']),
  ('War', ['Sea power and naval warfare', 'The Second and Third Dutch Wars', 'Relations with Spain and France']),
  ('Historic environment 2027: the Dutch Raid on the Medway, June 1667', ['The site: the river, Sheerness, the chain and Chatham', 'Events: how the Dutch got through', 'Why England was not ready', 'What the raid changed'])])]

build('hist', 3, [
 ('Period study', 'Paper 1 Section A', 1, {}, [
  ('America, 1840–1895', 'Expansion and consolidation', '1AA', A1A), ('Germany, 1890–1945', 'Democracy and dictatorship', '1AB', A1B),
  ('Russia, 1894–1945', 'Tsardom and communism', '1A.'), ('America, 1920–1973', 'Opportunity and inequality', '1AD', A1D)]),
 ('Wider world depth study', 'Paper 1 Section B', 1, {}, [
  ('First World War, 1894–1918', 'Conflict and tension', '1BA', A2A), ('Inter-war years, 1918–1939', 'Conflict and tension', '1BB', A2B),
  ('East and West, 1945–1972', 'Conflict and tension: the Cold War', '1B.'), ('Asia, 1950–1975', 'Conflict and tension', '1BD', A2D), ('Gulf and Afghanistan, 1990–2009', 'Conflict and tension', '1BE', A2E)]),
 ('Thematic study', 'Paper 2 Section A', 1, {}, [
  ('Health and the people', 'c1000 to present', '2A.'), ('Power and the people', 'c1170 to present', '2AB', T2B), ('Migration, empires and the people', 'c790 to present', '2AC', T2C)]),
 ('British depth study', 'Paper 2 Section B', 1, {}, [
  ('Norman England', 'c1066–c1100', '2BA', D2A), ('Medieval England: Edward I', '1272–1307', '2BB', D2B), ('Elizabethan England', 'c1568–1603', '2B.'), ('Restoration England', '1660–1685', '2BD', D2D)])],
 ['S'], {'S5': ('Paper 2B: British depth study questions', None)})
