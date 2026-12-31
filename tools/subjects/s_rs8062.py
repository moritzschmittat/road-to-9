"""AQA GCSE Religious Studies A 8062: all seven religions and Themes A to H. Run in this folder, then python3 tools/build.py."""
from optlib import build

CATHOLIC = [('Catholic Christianity: beliefs and teachings', [
  ('The Trinity and creation', ['One God in three persons: the Nicene Creed and the Council of Nicaea', 'The creation accounts in Genesis and what they mean for Catholics', 'People made in the image of God; caring for creation']),
  ('Incarnation and redemption', ['Jesus as fully God and fully human', 'How his life, death, resurrection and ascension bring redemption']),
  ('Life after death', ['Resurrection and judgement', 'Heaven, hell and purgatory']),
  ('The seven sacraments', ['What a sacrament is', 'Baptism, confirmation and reconciliation', 'Anointing of the sick, matrimony and holy orders']),
  ('The Eucharist', ['Its meaning and importance for Catholics', 'How other Christians understand it'])]),
 ('Catholic Christianity: practices', [
  ('Prayer', ['Prayer as raising the heart and mind to God', 'Formal and informal prayer; the Lord’s Prayer']),
  ('Popular piety, pilgrimage and funerals', ['The Rosary and the Stations of the Cross', 'Pilgrimage, with one Roman Catholic site as your example', 'The funeral rite']),
  ('Love of neighbour and Catholic social teaching', ['Loving your neighbour locally, nationally and across the world', 'Catholic social teaching, including Gaudium et Spes', 'Justice, peace and reconciliation: Corrymeela or Pax Christi']),
  ('Mission and Catholic agencies', ['Mission and evangelism', 'CAFOD, Trócaire and Missio', 'The Society of St Vincent de Paul'])])]

HINDUISM = [('Hinduism: beliefs and teachings', [
  ('Brahman and the divine', ['Brahman without form (nirguna) and with form (saguna)', 'The divine everywhere, within the heart and beyond, as a personal God']),
  ('Deities and avatars', ['The Tri-murti: Brahma, Vishnu and Shiva', 'Ganesha, Lakshmi, Hanuman and Saraswati', 'Avatars such as Krishna and Rama']),
  ('The universe', ['Prakriti and the three gunas; maya', 'Many worlds and the cycle of four ages']),
  ('Atman, samsara and karma', ['Atman: the eternal self', 'Samsara, karma and moksha', 'Free will and responses to suffering']),
  ('Dharma and the aims of life', ['Sanatana dharma and varnashrama dharma', 'The four aims: dharma, artha, kama and moksha', 'Knowledge, ignorance and virtues such as ahimsa'])]),
 ('Hinduism: practices', [
  ('Places and forms of worship', ['Home, temple, outdoors and the heart', 'Havan, puja, arati, darshan, bhajan or kirtan, japa', 'Differences between Shaivism and Vaishnavism']),
  ('Focuses of worship', ['One God, many deities, gurus and murtis', 'Holy land and rivers, sacred plants and animals']),
  ('Festivals and pilgrimage', ['Diwali and Holi', 'Varanasi and the Kumbh Mela']),
  ('Yoga, the environment and charity', ['Four paths: karma, jnana, astanga and bhakti yoga', 'Environmental projects and cow protection', 'Charities for well-being, inclusion and women’s rights'])])]

ISLAM = [('Islam: beliefs and teachings', [
  ('The six articles and five roots of faith', ['The six articles of faith in Sunni Islam', 'The five roots of Usul ad-Din in Shi’a Islam', 'Similarities and differences']),
  ('Tawhid and the nature of God', ['Tawhid: the oneness of God (Surah 112)', 'Omnipotent, beneficent, merciful, fair and just; Adalat in Shi’a Islam', 'Immanent and transcendent']),
  ('Angels, predestination and Akhirah', ['Angels, including Jibril and Mika’il', 'Predestination, free will and the Day of Judgement', 'Life after death: accountability, resurrection, heaven and hell']),
  ('Prophets and the Imamate', ['Risalah: Adam and Ibrahim', 'The importance of Muhammad', 'The Imamate in Shi’a Islam']),
  ('Holy books', ['The Qur’an: revelation and authority', 'The Torah, Psalms, Gospel and Scrolls of Abraham'])]),
 ('Islam: practices', [
  ('The Five Pillars, Ten Obligatory Acts and Shahadah', ['The Five Pillars in Sunni Islam', 'The Ten Obligatory Acts in Shi’a Islam', 'Shahadah: words and place in Muslim life']),
  ('Salah', ['Times, direction, wudu, rak’ahs and recitations', 'Prayer at home and in the mosque; Jummah', 'Sunni and Shi’a differences']),
  ('Sawm and Zakah', ['Sawm: Ramadan, reasons, exceptions and the Night of Power', 'Zakah: how it is given and why; Khums in Shi’a Islam']),
  ('Hajj', ['Origins and importance', 'What pilgrims do at the Ka’aba, Mina, Arafat and Muzdalifah']),
  ('Jihad and festivals', ['Greater and lesser jihad, and the conditions for lesser jihad', 'Id-ul-Fitr and Id-ul-Adha', 'Ashura'])])]

JUDAISM = [('Judaism: beliefs and teachings', [
  ('The nature of God', ['God as one and as creator', 'God as law-giver and judge, loving and merciful', 'The divine presence: Shekhinah']),
  ('Life after death and the Messiah', ['Life after death, judgement and resurrection', 'Different views on the Messiah']),
  ('The Covenants', ['The Covenant with Abraham and the Promised Land', 'The Covenant at Sinai: Moses and the Ten Commandments']),
  ('Moral principles and the mitzvot', ['Justice, healing the world, charity and kindness', 'The sanctity of life and pikuach nefesh', 'Free will and the 613 mitzvot: between people and God, and between people'])]),
 ('Judaism: practices', [
  ('The synagogue', ['Why it matters to the community', 'Bimah, aron hakodesh and ner tamid', 'Orthodox and Reform synagogues compared']),
  ('Worship and prayer', ['Public worship and the Amidah', 'Private prayer and worship at home', 'Studying the Tenakh and the Talmud']),
  ('Shabbat', ['Shabbat in the synagogue', 'Shabbat at home and why it matters']),
  ('Family life and rituals', ['Birth ceremonies, including Brit Milah', 'Bar and Bat Mitzvah; marriage', 'Mourning for the dead']),
  ('Dietary laws and festivals', ['Kosher and trefah; keeping milk and meat apart', 'Rosh Hashanah and Yom Kippur', 'Pesach'])])]

SIKHISM = [('Sikhism: beliefs and teachings', [
  ('The nature of God', ['The Mool Mantra', 'God as creator: shown in the universe and separate from it']),
  ('Karma, rebirth and mukti', ['Karma and rebirth', 'Mukti: its positive and negative sides', 'The five khands and what stands in the way']),
  ('The purpose of life', ['Human life as the chance to unite with God; developing virtues', 'Gurmukh and manmukh; getting rid of haumai']),
  ('Oneness and equality', ['Equality of all people, including women', 'Equality in the lives of Guru Nanak and Guru Gobind Singh, the Guru Granth Sahib and Sikh life today']),
  ('Sewa and the sangat', ['Sewa through tan, man and dhan', 'The role of the sangat'])]),
 ('Sikhism: practices', [
  ('The gurdwara', ['Design, furniture and artefacts, including palki and takht', 'Its role in the community; langar']),
  ('Prayer and worship', ['Nam japna, prayer at home and in the gurdwara', 'The akhand path']),
  ('Festivals and pilgrimage', ['Vaisakhi and Divali', 'Gurpurbs in India and in Britain', 'Visiting historic gurdwaras, including the Golden Temple']),
  ('Birth, naming and the Khalsa', ['Birth and naming ceremonies; Singh and Kaur', 'Amrit Sanskar, the Khalsa and the five Ks', 'Sahajdhari and amritdhari Sikhs'])])]

B = 'Theme B: Religion and life'
THEME_B = [(B, [
  ('Origins and value of the universe', ['Religious teachings on how the universe began and how they are interpreted', 'Religion and science: the Big Bang', 'Stewardship, dominion, awe and wonder']),
  ('The environment and animals', ['Natural resources and pollution', 'Animal experimentation (know contrasting beliefs)', 'Animals for food']),
  ('Origins and value of human life', ['Religious teachings on how human life began; evolution', 'Sanctity of life and quality of life', 'Beliefs about death and an afterlife, and how they affect the value of life']),
  ('Abortion and euthanasia', ['Abortion: the law, religious and non-religious views (know contrasting beliefs)', 'Euthanasia: the law, religious and non-religious views (know contrasting beliefs)', 'Arguments from the sanctity and the quality of life'])])]
FF = 'Theme F: Religion, human rights and social justice'
THEME_F = [(FF, [
  ('Human rights and social justice', ['Human rights and the responsibilities that come with them', 'Social justice', 'Freedom of religion and of religious expression (know contrasting beliefs)']),
  ('Prejudice and discrimination', ['The status and treatment of women in religion (know contrasting beliefs)', 'People in same-sex relationships', 'Racial prejudice; positive discrimination']),
  ('Wealth and its responsibilities', ['The right attitude to wealth', 'How wealth should be used (know contrasting beliefs)', 'The duty to tackle poverty and its causes']),
  ('Poverty, exploitation and charity', ['Fair pay, high interest on loans, people-trafficking', 'What people in poverty can do for themselves', 'Giving to charity'])])]
G, H = 'Theme G: St Mark’s Gospel, the life of Jesus', 'Theme H: St Mark’s Gospel, religious, moral and spiritual truths'
MARK = [(G, [
  ('The early ministry of Jesus', ['John prepares the way; baptism and temptation (1:1–13)', 'The paralysed man (2:1–12); Jairus’ daughter (5:21–24, 35–43)', 'Rejected at Nazareth (6:1–6); feeding the five thousand (6:30–44)']),
  ('The later ministry of Jesus', ['Caesarea Philippi (8:27–33); the transfiguration (9:2–9)', 'Jesus predicts his passion; James and John’s request (10:32–45)', 'Bartimaeus (10:46–52); the entry into Jerusalem (11:1–11)']),
  ('The final days in Jerusalem', ['The Last Supper and Gethsemane (14:12–52)', 'The trials before the Jewish authorities and Pilate (14:53, 57–65; 15:1–15)', 'Crucifixion, burial and the empty tomb (15:21–16:8)']),
  ('Why these events matter', ['Titles: Son of Man, Son of God, Christ (Messiah), Son of David', 'Jesus as teacher and miracle worker; are the miracles historical?', 'Different beliefs about the Last Supper, the resurrection and Mark’s authority'])]),
 (H, [
  ('The Kingdom of God', ['Parables: the sower, the growing seed, the mustard seed (4:1–9, 14–20, 26–32)', 'The children and the rich man (10:13–27)', 'The greatest commandment (12:28–34)']),
  ('People on the edge of society', ['The man with leprosy (1:40–45); the call of Levi (2:13–17)', 'The Syro-Phoenician woman’s daughter (7:24–30); the boy with epilepsy (9:14–29)', 'The widow at the treasury (12:41–44); the anointing at Bethany (14:1–9)']),
  ('Faith and discipleship', ['The first disciples (1:16–20); the woman with a haemorrhage (5:24–34)', 'The mission of the Twelve (6:7–13); cost and rewards (8:34–38, 10:28–31)', 'Peter’s denials (14:27–31, 66–72); the commission and ascension (16:14–20)']),
  ('What they mean for Christians', ['Different ideas of the Kingdom: present or future, within a person or a community', 'Attitudes to people society ignored, then and now', 'Discipleship and faith today; the authority of Jesus’ teaching'])])]

build('rs', 2, [
 ('Religions', 'Paper 1', 2, {}, [
  ('Christianity', '', 'C.', {'not': 'Catholic Christianity'}), ('Catholic Christianity', '', 'CC', CATHOLIC, {'not': 'Christianity'}), ('Buddhism', '', 'B.'),
  ('Hinduism', '', 'HI', HINDUISM), ('Islam', '', 'IS', ISLAM), ('Judaism', '', 'JU', JUDAISM), ('Sikhism', '', 'SI', SIKHISM)]),
 ('Themes', 'Paper 2', 4, {'more': 1}, [
  ('Theme A', 'Relationships and families', 'A.'), ('Theme B', 'Religion and life', 'TB', THEME_B), ('Theme C', 'The existence of God and revelation', 'T.C'),
  ('Theme D', 'Religion, peace and conflict', 'D.'), ('Theme E', 'Religion, crime and punishment', 'E.'), ('Theme F', 'Human rights and social justice', 'TF', THEME_F),
  ('St Mark’s Gospel', 'Themes G and H, counts as two', 'TG', MARK, {'k': 2})])], ['S1', 'S2', 'S3'])
