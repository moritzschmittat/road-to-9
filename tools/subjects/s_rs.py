from mk import Subj
s = Subj('rsedqb', 'Religious Studies', 'Eduqas GCSE Route B',
         'https://www.eduqas.co.uk/media/wpojjvm0/eduqas-gcse-rs-spec-full-from-2016-e-14-05-2020.pdf',
         icon='rs', papers=[['Component 1: Foundational Catholic Theology', '2027-05-13'], ['Component 2: Applied Catholic Theology', '2027-05-21'], ['Component 3: Judaism', '2027-06-07']],
         past='https://www.eduqas.co.uk/qualifications/religious-studies-gcse/#tab_pastpapers',
         qual=('Eduqas GCSE Religious Studies Route B', 'Route B', 'eduqas-gcse-religious-studies-b'))
s.d['note'] = 'Catholic Christianity with Judaism'

s.sec('Component 1, Theme 1: Origins and meaning')
s.card('Origins of the universe and human life', [
    ('1.1', 'Creation out of nothing (Augustine); Catholic, other Christian and non-religious views, including the Big Bang'),
    ('1.2', 'Evolution, Darwin and Dawkins against purposeful creation; John Paul II on evolution')])
s.card('Value of human life', [
    ('1.3', 'Imago Dei; the value of human life, including abortion'),
    ('1.4', 'Peter Singer on speciesism and Catholic responses')])
s.card('Creation and the Bible', [
    ('1.5', 'The two Genesis creation accounts compared; Catholic and Humanist views on protecting the planet'),
    ('1.6', 'Revelation and inspiration; how the Bible was formed and its literary forms; reading Genesis')])
s.card('Painting and symbolism', [
    ('1.7', 'Michelangelo\'s Creation of Adam and what it says about Catholic belief'),
    ('1.8', 'The Tree of Life mosaic in San Clemente, Rome; the cross as tree of life, Christ as the New Adam')])
s.card('Loving and serving', [
    ('1.9', 'Imago Dei and Catholic Social Teaching (Gaudium et Spes); inter-faith dialogue; CAFOD and a local charity such as SVP'),
    ('1.10', 'Concepts: creation ex nihilo, evolution, imago Dei, inspiration, omnipotence, revelation, stewardship, transcendence')])

s.sec('Component 1, Theme 2: Good and evil')
s.card('Good, evil and suffering', [
    ('2.1', 'Original sin and evil as privation (Augustine); moral and natural evil'),
    ('2.2', 'Philosophical and non-religious challenges to God\'s goodness; free will; the meaning of suffering (Isaiah 53)')])
s.card('The Trinity and the Incarnation', [
    ('2.3', 'One God in three persons: the Nicene Creed, the Bible and Augustine'),
    ('2.4', 'Jesus fully God and fully human (John 1, Philippians 2); the Incarnation and suffering (Salvifici Doloris)')])
s.card('Jesus and moral authority', [
    ('2.5', 'Jesus fulfilling the law (Sermon on the Mount); Natural Law and conscience; suffering and virtue')])
s.card('Sculpture and popular devotion', [
    ('2.6', 'Sculpture in Catholic worship; Michelangelo\'s Pietà'),
    ('2.7', 'Pilgrimage to Lourdes as a response to suffering; the Rosary and the Sorrowful Mysteries'),
    ('2.8', 'Concepts: conscience, evil, free will, goodness, incarnation, Natural Law, privation, suffering')])

s.sec('Component 2, Theme 3: Life and death')
s.card('Death, dying well and the afterlife', [
    ('3.1', 'Dying well and palliative care; Church teaching on euthanasia and assisted suicide; sanctity and quality of life'),
    ('3.2', 'Bodily resurrection (1 Corinthians 15) compared with survival of the soul; secular views of death')])
s.card('Heaven, hell, purgatory and the Magisterium', [
    ('3.3', 'Heaven and hell in the parables of judgement; purgatory'),
    ('3.4', 'The Magisterium, ordinary and extraordinary; the Second Vatican Council and its four main documents')])
s.card('Artefacts, music and the funeral rite', [
    ('3.5', 'The Passion sarcophagus; the Paschal candle at the Easter Vigil and baptism'),
    ('3.6', 'Fauré\'s Requiem; symbols, prayers and readings of the Catholic funeral rite')])
s.card('Prayer', [
    ('3.7', 'Formulaic and spontaneous prayer; the Lord\'s Prayer; praying and offering Mass for the dead'),
    ('3.8', 'Concepts: death, eternal life, heaven, hell, judgement, Magisterium, resurrection, soul')])

s.sec('Component 2, Theme 4: Sin and forgiveness')
s.card('Crime and punishment', [
    ('4.1', 'Crime and sin; absolutism and relativism'),
    ('4.2', 'Retribution, deterrence and rehabilitation; forgiveness and punishment'),
    ('4.3', 'Capital punishment: how Catholic teaching developed; Christian and non-religious arguments')])
s.card('Redemption and the Church', [
    ('4.4', 'Salvation, grace and free will; how Jesus\' life, death, resurrection and ascension save; hell and God\'s mercy'),
    ('4.5', 'One, holy, catholic and apostolic; Mary as model of the Church; Body of Christ and People of God')])
s.card('Church buildings and sacraments', [
    ('4.6', 'Altar, font, orientation and architecture of Catholic churches'),
    ('4.7', 'The seven sacraments; the Eucharist as source and summit')])
s.card('Mission and evangelisation', [
    ('4.8', 'The call to evangelise (Evangelii Gaudium); mission locally, nationally and globally'),
    ('4.9', 'Evangelising in Britain: census trends; laws and festivals rooted in Christianity'),
    ('4.10', 'Concepts: absolutism, Eucharist, evangelisation, forgiveness, punishment, relativism, salvation, sin')])

s.sec('Component 3: Judaism')
s.card('God, shekinah and the Messiah', [
    ('J1', 'God as One, Creator, Law-giver and Judge; the Shema; the shekinah'),
    ('J2', 'Orthodox and Reform views on the Messiah')])
s.card('Covenant, life on earth and the afterlife', [
    ('J3', 'Covenants with Abraham and Moses; the Promised Land; the Ten Commandments'),
    ('J4', 'Sanctity of life and pikuach nefesh; free will and the 613 mitzvot'),
    ('J5', 'Orthodox and Reform beliefs about life after death, judgement and resurrection')])
s.card('Worship and the synagogue', [
    ('J6', 'Synagogue services and the Amidah; home worship, Shema, mezuzah; Shabbat; tallit, tefillin, kippah'),
    ('J7', 'Bimah, aron hakodesh, Torah scrolls, ner tamid, seating, minyan; the synagogue in British communities')])
s.card('Rituals', [
    ('J8', 'Brit Milah, Bar Mitzvah, Bat Mitzvah and Bat Chayil, marriage'),
    ('J9', 'Mourning: onen, kaddish, sheloshim, yahrzeit, the chevra kadisha')])
s.card('Daily life and festivals', [
    ('J10', 'Tenakh and Talmud in daily life; kosher, treyf, pareve; keeping kosher in Britain'),
    ('J11', 'Rosh Hashanah, Yom Kippur, Pesach and Sukkot in Britain'),
    ('J12', 'Concepts: synagogue, shekinah, Shabbat, kosher, Torah, mitzvot, Messiah, Covenant')])

s.sec('Exam skills')
s.card('Question types', [
    ('X1', '(a) define a concept, 2 marks; (b) describe, 5 marks; (c) explain, 8 marks'),
    ('X2', '(d) evaluate a statement, 15 marks: argue both sides and reach a judgement; non-religious views in Component 1 Theme 1')], k='skill')
s.save('rsedqb.json')
