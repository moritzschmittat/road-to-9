from mk import Subj
s = Subj('bio8461', 'Biology', 'AQA GCSE 8461',
         'https://www.aqa.org.uk/subjects/biology/gcse/biology-8461/specification',
         icon='bio', papers=[['Paper 1', '2027-05-11'], ['Paper 2', '2027-06-10']],
         past='https://www.aqa.org.uk/subjects/biology/gcse/biology-8461/assessment-resources',
         qual=('AQA GCSE Biology', '8461', 'aqa-gcse-biology'))

s.sec('Cell biology')
s.card('Cell structure', [
    ('4.1.1.1', 'Eukaryotic and prokaryotic cells: nucleus or not, plasmids, relative sizes and orders of magnitude'),
    ('4.1.1.2a', 'Animal cell parts and what they do: nucleus, cytoplasm, cell membrane, mitochondria, ribosomes'),
    ('4.1.1.2b', 'Extra parts in plant and algal cells: chloroplasts, permanent vacuole, cellulose cell wall')])
s.card('Specialised cells and differentiation', [
    ('4.1.1.3', 'How sperm, nerve, muscle, root hair, xylem and phloem cells are adapted to their jobs'),
    ('4.1.1.4', 'Differentiation: most animal cells specialise early, many plant cells can differentiate all their life')])
s.card('Microscopy', [
    ('4.1.1.5a', 'Light and electron microscopes compared: magnification, resolution and what each lets us see'),
    ('4.1.1.5b', 'Magnification = image size ÷ real size; use standard form and convert mm, µm and nm'),
    ('RP1', 'Required practical: prepare a slide and draw and label cells seen under a light microscope')])
s.card('Culturing microorganisms', [
    ('4.1.1.6a', 'Bacteria divide by binary fission; work out a population after a number of divisions'),
    ('4.1.1.6b', 'Uncontaminated cultures: sterile equipment, agar plates, lid taped, incubate at 25 °C'),
    ('RP2', 'Required practical: effect of antiseptics or antibiotics on bacterial growth, using areas of clear zones (πr²)')])
s.card('Chromosomes, mitosis and stem cells', [
    ('4.1.2.1', 'Chromosomes, genes and DNA; chromosomes come in pairs in body cells'),
    ('4.1.2.2', 'The cell cycle and mitosis, and why it matters for growth and repair'),
    ('4.1.2.3a', 'Stem cells in embryos, adult bone marrow and plant meristems, and what they can become'),
    ('4.1.2.3b', 'Uses of stem cells and therapeutic cloning: benefits, risks, ethical and religious objections')])
s.card('Diffusion and surface area', [
    ('4.1.3.1a', 'Diffusion and the factors that change its rate: concentration gradient, temperature, surface area'),
    ('4.1.3.1b', 'Surface area to volume ratio and why bigger organisms need exchange surfaces and transport systems'),
    ('4.1.3.1c', 'How lungs, small intestine, gills and roots are adapted for exchange')])
s.card('Osmosis and active transport', [
    ('4.1.3.2', 'Osmosis: water moving across a partially permeable membrane'),
    ('RP3', 'Required practical: effect of salt or sugar concentration on the mass of plant tissue; percentage change'),
    ('4.1.3.3', 'Active transport against a concentration gradient using energy, in root hairs and the gut'),
    ('4.1.3', 'Compare diffusion, osmosis and active transport')])

s.sec('Organisation')
s.card('Digestion and enzymes', [
    ('4.2.1', 'Levels of organisation: cells, tissues, organs, organ systems'),
    ('4.2.2.1a', 'Organs of the digestive system and what each does'),
    ('4.2.2.1b', 'Enzymes and the lock and key model; effect of temperature and pH'),
    ('4.2.2.1c', 'Carbohydrases, proteases and lipases: where they are made, what they break down; role of bile')])
s.card('Food tests and the enzyme practical', [
    ('RP4', 'Required practical: food tests for sugars, starch, protein and lipids'),
    ('RP5', 'Required practical: effect of pH on the rate of amylase activity'),
    ('4.2.2.1d', 'Calculate rate of reaction from results')])
s.card('Heart and blood vessels', [
    ('4.2.2.2a', 'Double circulation and the structure of the heart; coronary arteries; natural pacemaker'),
    ('4.2.2.2b', 'Arteries, veins and capillaries: structure linked to function; rate of blood flow'),
    ('4.2.2.3', 'Blood: plasma, red blood cells, white blood cells and platelets'),
    ('4.2.2.2c', 'The lungs: trachea, bronchi, alveoli and gas exchange; breathing rate calculations')])
s.card('Coronary heart disease', [
    ('4.2.2.4a', 'Coronary heart disease: fatty build-up in coronary arteries; stents and statins'),
    ('4.2.2.4b', 'Faulty valves and heart failure: replacement valves, transplants, artificial hearts'),
    ('4.2.2.4c', 'Weigh up the benefits and risks of each treatment')])
s.card('Health, lifestyle and cancer', [
    ('4.2.2.5', 'Health and disease; how diseases interact; reading data on disease'),
    ('4.2.2.6', 'Risk factors: diet, smoking, exercise, alcohol, carcinogens; correlation versus cause'),
    ('4.2.2.7', 'Benign and malignant tumours; risk factors for cancer')])
s.card('Plant tissues and transport', [
    ('4.2.3.1', 'Leaf tissues and their jobs: epidermis, palisade and spongy mesophyll, xylem, phloem, meristem'),
    ('4.2.3.2a', 'Xylem and transpiration; phloem and translocation'),
    ('4.2.3.2b', 'Stomata and guard cells; factors that change the rate of transpiration and how to measure it')])

s.sec('Infection and response')
s.card('Pathogens and communicable disease', [
    ('4.3.1.1', 'Pathogens (viruses, bacteria, protists, fungi), how they spread and how to reduce spread'),
    ('4.3.1.2', 'Viral diseases: measles, HIV, tobacco mosaic virus'),
    ('4.3.1.3', 'Bacterial diseases: salmonella and gonorrhoea'),
    ('4.3.1.4', 'Fungal disease: rose black spot; protist disease: malaria (4.3.1.5)')])
s.card('Human defences and vaccination', [
    ('4.3.1.6a', 'Non-specific defences: skin, nose, trachea and bronchi, stomach'),
    ('4.3.1.6b', 'White blood cells: phagocytosis, antibodies and antitoxins'),
    ('4.3.1.7', 'Vaccination and herd immunity')])
s.card('Antibiotics and new drugs', [
    ('4.3.1.8', 'Antibiotics kill bacteria, painkillers treat symptoms, neither works on viruses'),
    ('4.3.1.9a', 'Drugs from plants and microorganisms: digitalis, aspirin, penicillin'),
    ('4.3.1.9b', 'Testing new drugs: preclinical tests, clinical trials, placebos, double blind trials')])
s.card('Monoclonal antibodies', [
    ('4.3.2.1', '[H] How monoclonal antibodies are made from hybridoma cells'),
    ('4.3.2.2', '[H] Uses: pregnancy tests, diagnosis, research, treating cancer; side effects')])
s.card('Plant disease and defences', [
    ('4.3.3.1', 'Signs of plant disease and how to identify it; aphids; nitrate and magnesium deficiency'),
    ('4.3.3.2', 'Physical, chemical and mechanical plant defences')])

s.sec('Bioenergetics')
s.card('Photosynthesis', [
    ('4.4.1.1', 'The photosynthesis equation (word and symbol) and why it is endothermic'),
    ('4.4.1.3', 'Uses of the glucose made: respiration, starch, fat, cellulose, amino acids')])
s.card('Rate of photosynthesis', [
    ('4.4.1.2a', 'Limiting factors: temperature, light intensity, carbon dioxide, chlorophyll; reading graphs'),
    ('RP6', 'Required practical: effect of light intensity on the rate of photosynthesis'),
    ('4.4.1.2b', '[H] Inverse square law for light intensity; more than one limiting factor; costs in greenhouses')])
s.card('Respiration and metabolism', [
    ('4.4.2.1', 'Aerobic and anaerobic respiration in muscles, plants and yeast (fermentation); equations'),
    ('4.4.2.2', 'Response to exercise: heart rate, breathing, oxygen debt; [H] lactic acid taken to the liver'),
    ('4.4.2.3', 'Metabolism: reactions that build and break down molecules')])

s.sec('Homeostasis and response')
s.card('Homeostasis and the nervous system', [
    ('4.5.1', 'Homeostasis and control systems: receptors, coordination centres, effectors'),
    ('4.5.2.1a', 'Structure of the nervous system and how a reflex arc works'),
    ('RP7', 'Required practical: a factor affecting human reaction time')])
s.card('The brain and the eye', [
    ('4.5.2.2', 'Parts of the brain (cerebral cortex, cerebellum, medulla); how it is studied and why it is hard to treat'),
    ('4.5.2.3a', 'Structure of the eye and accommodation for near and far objects'),
    ('4.5.2.3b', 'Short and long sight and how they are corrected')])
s.card('Body temperature', [
    ('4.5.2.4', 'Thermoregulatory centre; sweating, vasodilation, vasoconstriction and shivering')])
s.card('Hormones and blood glucose', [
    ('4.5.3.1', 'The endocrine system: main glands and the hormones they release'),
    ('4.5.3.2a', 'Insulin and blood glucose; Type 1 and Type 2 diabetes and their treatment'),
    ('4.5.3.2b', '[H] Glucagon and negative feedback with insulin'),
    ('4.5.3.7', '[H] Adrenaline and thyroxine; negative feedback')])
s.card('Kidneys and water balance', [
    ('4.5.3.3a', 'Losing water, ions and urea; how the kidney filters blood and reabsorbs'),
    ('4.5.3.3b', '[H] ADH and controlling water in the blood'),
    ('4.5.3.3c', 'Kidney failure: dialysis compared with transplant')])
s.card('Hormones in reproduction', [
    ('4.5.3.4', 'Puberty hormones and the menstrual cycle (FSH, LH, oestrogen, progesterone); [H] how they interact'),
    ('4.5.3.5', 'Hormonal and non-hormonal contraception'),
    ('4.5.3.6', '[H] Hormones to treat infertility and IVF; pros and cons')])
s.card('Plant hormones', [
    ('4.5.4.1', 'Auxin, phototropism and gravitropism; gibberellins and ethene'),
    ('RP8', 'Required practical: effect of light or gravity on the growth of seedlings'),
    ('4.5.4.2', '[H] Uses: weed killers, rooting powder, ripening fruit, seedless fruit')])

s.sec('Inheritance, variation and evolution')
s.card('Reproduction and meiosis', [
    ('4.6.1.1', 'Sexual and asexual reproduction; gametes'),
    ('4.6.1.2', 'Meiosis and fertilisation'),
    ('4.6.1.3', 'Pros and cons of sexual and asexual reproduction; organisms that do both')])
s.card('DNA and protein synthesis', [
    ('4.6.1.4', 'DNA, genes and the genome; why the human genome matters'),
    ('4.6.1.5a', 'DNA structure: nucleotides, bases A, T, C, G, double helix'),
    ('4.6.1.5b', '[H] Protein synthesis on ribosomes; mutations and how they change proteins')])
s.card('Genetic inheritance', [
    ('4.6.1.6', 'Alleles, dominant, recessive, genotype, phenotype; Punnett squares and probabilities'),
    ('4.6.1.7', 'Polydactyly and cystic fibrosis; embryo screening and the ethics'),
    ('4.6.1.8', 'Sex chromosomes and sex determination')])
s.card('Variation, evolution and selective breeding', [
    ('4.6.2.1', 'Genetic and environmental variation; mutations'),
    ('4.6.2.2', 'Evolution by natural selection'),
    ('4.6.2.3', 'Selective breeding: method and risks')])
s.card('Genetic engineering and cloning', [
    ('4.6.2.4a', 'Genetic engineering: GM crops and gene therapy; benefits and concerns'),
    ('4.6.2.4b', '[H] How a gene is cut out and inserted using enzymes and vectors'),
    ('4.6.2.5', 'Cloning: tissue culture, cuttings, embryo transplants, adult cell cloning')])
s.card('Darwin, speciation and genetics history', [
    ('4.6.3.1', 'Darwin and Wallace; why the theory was slow to be accepted; Lamarck'),
    ('4.6.3.2', 'Speciation'),
    ('4.6.3.3', 'Mendel and how our understanding of genetics developed')])
s.card('Evidence for evolution', [
    ('4.6.3.4', 'Evidence for evolution'),
    ('4.6.3.5', 'Fossils and how they form; why the record is incomplete'),
    ('4.6.3.6', 'Causes of extinction'),
    ('4.6.3.7', 'Antibiotic resistant bacteria such as MRSA and how to slow resistance')])
s.card('Classification', [
    ('4.6.4', 'Linnaean classification, binomial names, three-domain system, evolutionary trees')])

s.sec('Ecology')
s.card('Communities and adaptations', [
    ('4.7.1.1', 'Ecosystems, interdependence, competition and stable communities'),
    ('4.7.1.2', 'Abiotic factors'),
    ('4.7.1.3', 'Biotic factors'),
    ('4.7.1.4', 'Structural, behavioural and functional adaptations; extremophiles')])
s.card('Food chains and sampling', [
    ('4.7.2.1a', 'Producers, consumers, predators and prey; predator-prey cycles'),
    ('RP9', 'Required practical: measure population size with quadrats and a transect'),
    ('4.7.2.1b', 'Mean, median and mode from field data; estimating population size')])
s.card('Cycles and decomposition', [
    ('4.7.2.2', 'The carbon cycle and the water cycle'),
    ('4.7.2.3', 'Decomposition: conditions, compost and biogas'),
    ('RP10', 'Required practical: effect of temperature on the rate of decay'),
    ('4.7.2.4', '[H] How environmental change affects where species live')])
s.card('Biodiversity and human impact', [
    ('4.7.3.1', 'Biodiversity and why it matters'),
    ('4.7.3.2', 'Waste and pollution of water, air and land'),
    ('4.7.3.3', 'Land use and peat bogs'),
    ('4.7.3.4', 'Deforestation')])
s.card('Global warming and conservation', [
    ('4.7.3.5', 'Global warming: causes and biological consequences'),
    ('4.7.3.6', 'Ways to maintain biodiversity: breeding programmes, habitats, hedgerows, recycling')])
s.card('Trophic levels and biomass', [
    ('4.7.4.1', 'Trophic levels; apex predators; decomposers'),
    ('4.7.4.2', 'Pyramids of biomass: draw and interpret'),
    ('4.7.4.3', 'Biomass lost between levels; efficiency calculations')])
s.card('Food production', [
    ('4.7.5.1', 'Food security and what threatens it'),
    ('4.7.5.2', 'Farming techniques and their ethics'),
    ('4.7.5.3', 'Sustainable fisheries: quotas and net size'),
    ('4.7.5.4', 'Biotechnology: mycoprotein and GM crops')])
s.save('bio8461.json')
