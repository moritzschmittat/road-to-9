from mk import Subj
# AQA GCSE Design and Technology 8552. Checked against AQA's specification pages on 13 Dec 2026: specification at a glance,
# 3.1 core technical principles, 3.2 specialist technical principles, 3.3 designing and making principles.
# Written paper 8552/W: 15 June 2027, afternoon, 2 hours (AQA exam dates page and timetable v1.3). NEA 8552/C deadline 7 May 2027.
s = Subj('dt8552', 'Design and Technology', 'AQA GCSE 8552',
         'https://www.aqa.org.uk/subjects/design-and-technology/gcse/design-and-technology-8552/specification',
         icon='dt', papers=[['Paper 1: Written exam', '2027-06-15']],
         past='https://www.aqa.org.uk/subjects/design-and-technology/gcse/design-and-technology-8552',
         qual=('AQA GCSE Design and Technology', '8552', 'aqa-gcse-design-and-technology'))
s.d['note'] = 'The plan covers the written exam (50%). The NEA design and make task (the other 50%) is done in school and due by 7 May 2027.'

s.sec('Core technical principles (Section A)')
s.card('New and emerging technologies', [
    ('3.1.1a', 'Industry and enterprise: automation, robotics, crowd funding, virtual marketing, co-operatives, fair trade'),
    ('3.1.1b', 'Sustainability, people, culture, society and the environment: finite and non-finite resources, waste, technology push and market pull'),
    ('3.1.1c', 'Production techniques and systems: CAD, CAM, flexible manufacturing systems, just in time, lean manufacturing'),
    ('3.1.1d', 'Critical evaluation: planned obsolescence, design for maintenance, ethics and the environment')])
s.card('Energy generation and storage', [
    ('3.1.2a', 'Fossil fuels, nuclear power and renewables (wind, solar, tidal, hydro-electric, biomass): for and against'),
    ('3.1.2b', 'Energy storage: kinetic pumped storage, alkaline and rechargeable batteries')])
s.card('Developments in new materials', [
    ('3.1.3a', 'Modern materials: graphene, metal foams, titanium, coated metals, LCDs, nanomaterials'),
    ('3.1.3b', 'Smart materials: shape memory alloys, thermochromic and photochromic pigments'),
    ('3.1.3c', 'Composites (GRP, CRP) and technical textiles (conductive and fire resistant fabrics, Kevlar, microfibres)')])
s.card('Systems approach to designing', [
    ('3.1.4', 'Inputs (light, temperature and pressure sensors, switches), processes (microcontrollers as counters, timers, decision makers) and outputs (buzzers, speakers, lamps)')])
s.card('Mechanical devices', [
    ('3.1.5a', 'Types of movement: linear, rotary, reciprocating, oscillating'),
    ('3.1.5b', 'Levers (first, second and third order), linkages (bell cranks, push/pull), cams and followers, gear trains, pulleys and belts')])
s.card('Material categories', [
    ('3.1.6.1a', 'Papers and boards; natural and manufactured timbers (hardwoods, softwoods, MDF, plywood, chipboard)'),
    ('3.1.6.1b', 'Metals: ferrous, non-ferrous and alloys'),
    ('3.1.6.1c', 'Polymers: thermoforming and thermosetting; textiles: natural, synthetic, blended, woven, non-woven, knitted')])
s.card('Material properties', [
    ('3.1.6.2a', 'Physical properties: absorbency, density, fusibility, electrical and thermal conductivity'),
    ('3.1.6.2b', 'Working properties: strength, hardness, toughness, malleability, ductility and elasticity')])

s.sec('Specialist technical principles (Section B)')
s.card('Choosing materials and components', [
    ('3.2.1', 'Choose by function, aesthetics, environment, availability, cost, and social, cultural and ethical factors')])
s.card('Forces and stresses', [
    ('3.2.2', 'Tension, compression, bending, torsion and shear; reinforcing, stiffening or making materials more flexible (lamination, folding, webbing, interfacing)')])
s.card('Ecological and social footprint', [
    ('3.2.3a', 'Deforestation, mining, farming, carbon from manufacture, product miles'),
    ('3.2.3b', 'The six Rs: reduce, refuse, re-use, repair, recycle, rethink; safe working conditions and pollution')])
s.card('Sources and origins', [
    ('3.2.4', 'Where your specialist material comes from and how it is processed (e.g. wood into paper, crude oil into polymers); life cycle and recycling')])
s.card('Using and working with materials', [
    ('3.2.5a', 'How the properties of your specialist material suit commercial products'),
    ('3.2.5b', 'Modifying properties: e.g. seasoning, annealing, additives, UV stabilisers, flame retardants, anodising'),
    ('3.2.5c', 'Shaping and forming: cutting, drilling, sanding, sewing, soldering and the like')])
s.card('Stock forms, types and sizes', [
    ('3.2.6', 'Sheets, rods, planks, yarns and standard components; how they are sold; calculating quantities and nesting to cut waste')])
s.card('Scales of production', [
    ('3.2.7', 'Prototype (one-off), batch, mass and continuous production, and why each suits its volume')])
s.card('Specialist techniques and processes', [
    ('3.2.8a', 'Production aids (templates, jigs, patterns, reference points) and tolerances'),
    ('3.2.8b', 'Wasting, addition and deforming processes; commercial processes such as offset lithography, routing, injection moulding, pick and place'),
    ('3.2.8c', 'Quality control: measurable checks such as registration marks and dimensional gauges')])
s.card('Surface treatments and finishes', [
    ('3.2.9', 'Preparing and applying finishes for function and looks, e.g. printing, galvanising, powder coating, PCB lacquer; preventing corrosion and oxidation')])

s.sec('Designing and making principles (Section C)')
s.card('Investigation and the design brief', [
    ('3.3.1a', 'Primary and secondary data: market research, interviews, focus groups, product analysis, ergonomics, anthropometric data and percentiles'),
    ('3.3.1b', 'Writing a design brief and a design and manufacturing specification; modifying a brief')])
s.card('Environmental, social and economic challenge', [
    ('3.3.2', 'How deforestation, CO2 and global warming, and fair trade create opportunities and limits for designers')])
s.card('The work of others', [
    ('3.3.3', 'At least two designers and two companies from AQA\'s list: their work and influence')])
s.card('Design strategies and communication', [
    ('3.3.4', 'Collaboration, user-centred design, systems approach, iterative design, avoiding design fixation'),
    ('3.3.5', 'Sketching, 2D and 3D drawing, exploded views, working drawings to scale, modelling, CAD')])
s.card('Prototypes, materials and tolerances', [
    ('3.3.6', 'Developing and evaluating prototypes that meet the brief and could be marketed'),
    ('3.3.7', 'Choosing materials and components by function, cost and availability'),
    ('3.3.8', 'Working to tolerances and why they matter')])
s.card('Material management, tools and finishes', [
    ('3.3.9', 'Cutting efficiently (nesting, seam and joint allowances); marking out with reference points, templates, jigs and patterns'),
    ('3.3.10', 'Choosing and safely using hand tools, machines and digital design and manufacture'),
    ('3.3.11', 'Adding, removing, deforming and reforming material; surface treatments and finishes')])

s.sec('Exam skills', k='skill')
s.card('Maths and science in D&T', [
    ('X1', 'At least 15% of the marks use maths (percentages, ratios, areas, scale, costs, reading graphs) and 10% use science')])
s.card('Timed paper (2 hours)', [
    ('X2', 'Section A 20 marks (multiple choice and short answers), Section B 30 marks, Section C 50 marks with extended answers')])
s.save('dt8552.json')
