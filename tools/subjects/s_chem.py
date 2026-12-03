from mk import Subj
s = Subj('chem8462', 'Chemistry', 'AQA GCSE 8462',
         'https://www.aqa.org.uk/subjects/chemistry/gcse/chemistry-8462/specification',
         icon='chem', papers=[['Paper 1', '2027-05-17'], ['Paper 2', '2027-06-15']],
         past='https://www.aqa.org.uk/subjects/chemistry/gcse/chemistry-8462/assessment-resources',
         qual=('AQA GCSE Chemistry', '8462', 'aqa-gcse-chemistry'))

s.sec('Atomic structure and the periodic table')
s.card('Atoms, elements, compounds and mixtures', [
    ('4.1.1.1', 'Atoms, elements and compounds; symbols, formulae and word and balanced equations'),
    ('4.1.1.2', 'Mixtures and separating them: filtration, crystallisation, distillation, fractional distillation, chromatography')])
s.card('The atom and electrons', [
    ('4.1.1.3', 'How the model of the atom developed: plum pudding, alpha scattering, Bohr, neutrons'),
    ('4.1.1.4', 'Protons, neutrons and electrons: relative charges and masses; atomic and mass number'),
    ('4.1.1.5', 'Size and mass of atoms; isotopes'),
    ('4.1.1.6', 'Relative atomic mass from isotope abundances'),
    ('4.1.1.7', 'Electronic structure, for example 2,8,1, as numbers and diagrams')])
s.card('The periodic table', [
    ('4.1.2.1', 'Groups and periods; electrons in the outer shell and similar reactions'),
    ('4.1.2.2', 'How Mendeleev built the table and why it was accepted'),
    ('4.1.2.3', 'Metals and non-metals: where they are and how they form ions')])
s.card('Groups 0, 1 and 7', [
    ('4.1.2.4', 'Group 0: unreactive, boiling points rise down the group'),
    ('4.1.2.5', 'Group 1: reactions with oxygen, chlorine and water; reactivity rises down the group'),
    ('4.1.2.6', 'Group 7: properties, reactions with metals, displacement; reactivity falls down the group')])
s.card('Transition metals', [
    ('4.1.3.1', 'Transition metals compared with Group 1: melting point, density, strength, reactivity'),
    ('4.1.3.2', 'Ions with different charges, coloured compounds, catalysts')])

s.sec('Bonding, structure and properties')
s.card('Ionic bonding', [
    ('4.2.1.1', 'Three kinds of bond: ionic, covalent, metallic'),
    ('4.2.1.2', 'Ionic bonding by electron transfer; dot and cross diagrams; ion charges from the group'),
    ('4.2.1.3', 'Giant ionic lattices; working out the formula of an ionic compound'),
    ('4.2.2.3', 'Properties of ionic compounds: high melting points, conduct when molten or dissolved')])
s.card('Covalent bonding and small molecules', [
    ('4.2.1.4', 'Covalent bonds; dot and cross and other diagrams of small molecules and their limits'),
    ('4.2.2.4', 'Small molecules: low melting and boiling points, weak intermolecular forces, no conduction'),
    ('4.2.2.5', 'Polymers: long chains, solid at room temperature')])
s.card('Giant covalent structures and carbon', [
    ('4.2.2.6', 'Giant covalent structures: very high melting points'),
    ('4.2.3.1', 'Diamond: hard, high melting point, no conduction'),
    ('4.2.3.2', 'Graphite: layers, slippery, conducts electricity'),
    ('4.2.3.3', 'Graphene and fullerenes, including nanotubes, and their uses')])
s.card('Metals, states of matter and nanoparticles', [
    ('4.2.1.5', 'Metallic bonding: delocalised electrons'),
    ('4.2.2.7', 'Properties of metals and alloys; why alloys are harder; 4.2.2.8 metals conduct'),
    ('4.2.2.1', 'Three states of matter, particle model and its limits; state symbols (4.2.2.2)'),
    ('4.2.4', 'Nanoparticles: size, surface area to volume ratio, uses and risks')])

s.sec('Quantitative chemistry')
s.card('Conservation of mass and relative formula mass', [
    ('4.3.1.1', 'Conservation of mass and balanced equations'),
    ('4.3.1.2', 'Relative formula mass (Mr)'),
    ('4.3.1.3', 'Mass changes when a gas is given off or taken in'),
    ('4.3.1.4', 'Uncertainty in measurements')])
s.card('Moles', [
    ('4.3.2.1', '[H] The mole, Avogadro constant, mass = moles × Mr'),
    ('4.3.2.2', '[H] Masses from balanced equations'),
    ('4.3.2.3', '[H] Balance an equation from masses'),
    ('4.3.2.4', '[H] Limiting reactants')])
s.card('Concentration, yield and atom economy', [
    ('4.3.2.5', 'Concentration in g/dm³'),
    ('4.3.3.1', 'Percentage yield and why it is below 100%'),
    ('4.3.3.2', 'Atom economy and why it matters'),
    ('4.3.4', '[H] Concentration in mol/dm³ and titration calculations'),
    ('4.3.5', '[H] Volumes of gases: 24 dm³ per mole at room temperature and pressure')])

s.sec('Chemical changes')
s.card('Reactivity and extracting metals', [
    ('4.4.1.1', 'Metals reacting with oxygen; oxidation and reduction as oxygen gained or lost'),
    ('4.4.1.2', 'The reactivity series and displacement reactions'),
    ('4.4.1.3', 'Extracting metals by reduction with carbon'),
    ('4.4.1.4', '[H] Oxidation and reduction as loss and gain of electrons; ionic equations')])
s.card('Acids, salts and pH', [
    ('4.4.2.1', 'Acids with metals; [H] as redox'),
    ('4.4.2.2', 'Neutralisation with alkalis, bases and carbonates; naming salts'),
    ('4.4.2.3', 'Making a pure, dry soluble salt'),
    ('RP1', 'Required practical: prepare a pure dry salt from an insoluble oxide or carbonate'),
    ('4.4.2.4', 'pH scale, indicators and H⁺ / OH⁻ ions')])
s.card('Titrations and strong and weak acids', [
    ('4.4.2.5', 'Titration method'),
    ('RP2', 'Required practical: titration to find the reacting volumes of an acid and alkali'),
    ('4.4.2.6', '[H] Strong and weak acids; dilute and concentrated; pH and factor of ten')])
s.card('Electrolysis', [
    ('4.4.3.1', 'What electrolysis is; electrolytes and electrodes'),
    ('4.4.3.2', 'Electrolysis of molten ionic compounds'),
    ('4.4.3.3', 'Extracting aluminium from molten aluminium oxide and cryolite'),
    ('4.4.3.4', 'Electrolysis of aqueous solutions: which product forms at each electrode'),
    ('RP3', 'Required practical: electrolysis of aqueous solutions'),
    ('4.4.3.5', '[H] Half equations at the electrodes')])

s.sec('Energy changes')
s.card('Exothermic and endothermic reactions', [
    ('4.5.1.1', 'Exothermic and endothermic reactions and everyday uses'),
    ('RP4', 'Required practical: temperature change when solutions react'),
    ('4.5.1.2', 'Reaction profiles and activation energy'),
    ('4.5.1.3', '[H] Energy change from bond energies')])
s.card('Cells, batteries and fuel cells', [
    ('4.5.2.1', 'Simple cells and batteries; what changes the voltage; non-rechargeable versus rechargeable'),
    ('4.5.2.2', 'Hydrogen fuel cells compared with batteries; [H] half equations')])

s.sec('Rates and equilibrium')
s.card('Rate of reaction', [
    ('4.6.1.1', 'Measuring and calculating rates; tangents to find rate at a point [H]'),
    ('4.6.1.2', 'Factors: concentration, pressure, surface area, temperature, catalysts'),
    ('RP5', 'Required practical: effect of concentration on rate (gas volume or cloudiness)')])
s.card('Collision theory and catalysts', [
    ('4.6.1.3', 'Collision theory and activation energy'),
    ('4.6.1.4', 'Catalysts and reaction profiles with a catalyst')])
s.card('Reversible reactions and equilibrium', [
    ('4.6.2.1', 'Reversible reactions; ammonium chloride'),
    ('4.6.2.2', 'Energy in reversible reactions'),
    ('4.6.2.3', 'Dynamic equilibrium in a closed system'),
    ('4.6.2.4', '[H] Le Chatelier: effect of changing concentration, temperature and pressure (4.6.2.5 to 4.6.2.7)')])

s.sec('Organic chemistry')
s.card('Crude oil and alkanes', [
    ('4.7.1.1', 'Crude oil, hydrocarbons, alkane formula CnH2n+2'),
    ('4.7.1.2', 'Fractional distillation and petrochemicals'),
    ('4.7.1.3', 'Properties of hydrocarbons with chain length; complete combustion')])
s.card('Cracking and alkenes', [
    ('4.7.1.4', 'Cracking (catalytic and steam); bromine water test for alkenes; why cracking is useful'),
    ('4.7.2.1', 'Alkenes: C=C, formula CnH2n, structures'),
    ('4.7.2.2', 'Alkene reactions with oxygen, hydrogen, water and halogens')])
s.card('Alcohols and carboxylic acids', [
    ('4.7.2.3', 'Alcohols: methanol to butanol, reactions, uses, fermentation'),
    ('4.7.2.4', 'Carboxylic acids: reactions, esters; [H] why they are weak acids')])
s.card('Polymers', [
    ('4.7.3.1', 'Addition polymerisation and repeating units'),
    ('4.7.3.2', '[H] Condensation polymerisation'),
    ('4.7.3.3', '[H] Amino acids and polypeptides'),
    ('4.7.3.4', 'DNA, proteins, starch and cellulose as natural polymers')])

s.sec('Chemical analysis')
s.card('Purity, formulations and chromatography', [
    ('4.8.1.1', 'Pure substances and melting points'),
    ('4.8.1.2', 'Formulations'),
    ('4.8.1.3', 'Chromatography and Rf values'),
    ('RP6', 'Required practical: paper chromatography')])
s.card('Tests for gases and ions', [
    ('4.8.2', 'Tests for hydrogen, oxygen, carbon dioxide and chlorine'),
    ('4.8.3.1', 'Flame tests for lithium, sodium, potassium, calcium, copper'),
    ('4.8.3.2', 'Metal hydroxide precipitates with sodium hydroxide'),
    ('4.8.3.3', 'Tests for carbonates, halides and sulfates (4.8.3.4, 4.8.3.5)'),
    ('RP7', 'Required practical: identify ions in unknown single ionic compounds')])
s.card('Instrumental methods', [
    ('4.8.3.6', 'Why instrumental methods are used'),
    ('4.8.3.7', 'Flame emission spectroscopy')])

s.sec('Chemistry of the atmosphere')
s.card('The Earth\'s atmosphere', [
    ('4.9.1.1', 'Proportions of gases in today\'s atmosphere'),
    ('4.9.1.2', 'The early atmosphere and the evidence'),
    ('4.9.1.3', 'How oxygen increased (algae and plants)'),
    ('4.9.1.4', 'How carbon dioxide decreased')])
s.card('Greenhouse gases and climate change', [
    ('4.9.2.1', 'Greenhouse gases and how they keep the Earth warm'),
    ('4.9.2.2', 'Human activities that add greenhouse gases; evaluating evidence'),
    ('4.9.2.3', 'Effects of global climate change'),
    ('4.9.2.4', 'Carbon footprints and how to reduce them')])
s.card('Atmospheric pollutants', [
    ('4.9.3.1', 'Pollutants from burning fuels: CO, SO₂, nitrogen oxides, particulates'),
    ('4.9.3.2', 'Their effects on health and the environment')])

s.sec('Using resources')
s.card('Sustainable development and water', [
    ('4.10.1.1', 'Using the Earth\'s resources and sustainable development'),
    ('4.10.1.2', 'Potable water: filtering, sterilising, desalination'),
    ('RP8', 'Required practical: analyse and purify water samples'),
    ('4.10.1.3', 'Waste water treatment')])
s.card('Extracting metals and life cycles', [
    ('4.10.1.4', '[H] Phytomining and bioleaching'),
    ('4.10.2.1', 'Life cycle assessments'),
    ('4.10.2.2', 'Reduce, reuse, recycle')])
s.card('Materials', [
    ('4.10.3.1', 'Corrosion and how to prevent it, including sacrificial protection'),
    ('4.10.3.2', 'Alloys: bronze, brass, gold, steels, aluminium alloys'),
    ('4.10.3.3', 'Ceramics, polymers and composites; thermosoftening and thermosetting polymers')])
s.card('The Haber process and fertilisers', [
    ('4.10.4.1', 'The Haber process and its conditions; [H] the trade-off between rate and yield'),
    ('4.10.4.2', 'NPK fertilisers and how they are made')])
s.save('chem8462.json')
