from mk import Subj
s = Subj('phys8463', 'Physics', 'AQA GCSE 8463',
         'https://www.aqa.org.uk/subjects/physics/gcse/physics-8463/specification',
         icon='phys', papers=[['Paper 1', '2027-05-25'], ['Paper 2', '2027-06-18']],
         past='https://www.aqa.org.uk/subjects/physics/gcse/physics-8463/assessment-resources',
         qual=('AQA GCSE Physics', '8463', 'aqa-gcse-physics'))

s.sec('Energy')
s.card('Energy stores and calculations', [
    ('4.1.1.1', 'Energy stores and systems; how energy is transferred between stores'),
    ('4.1.1.2', 'Kinetic energy ½mv², elastic potential energy ½ke², gravitational potential energy mgh'),
    ('4.1.1.3', 'Specific heat capacity: ΔE = mcΔθ'),
    ('RP1', 'Required practical: measure the specific heat capacity of a material')])
s.card('Power, efficiency and insulation', [
    ('4.1.1.4', 'Power as energy transferred per second; P = E/t and P = W/t'),
    ('4.1.2.1', 'Conservation of energy; wasted energy and how to reduce it; thermal conductivity'),
    ('4.1.2.2', 'Efficiency as a decimal or percentage; [H] ways to increase it'),
    ('RP2', 'Required practical: effectiveness of different materials as thermal insulators')])
s.card('Energy resources', [
    ('4.1.3a', 'Renewable and non-renewable resources: fossil fuels, nuclear, biofuel, wind, hydro, geothermal, tidal, waves, solar'),
    ('4.1.3b', 'Reliability, environmental impact and the trends in how we use them')])

s.sec('Electricity')
s.card('Current, charge and resistance', [
    ('4.2.1.1', 'Circuit symbols'),
    ('4.2.1.2', 'Charge and current: Q = It'),
    ('4.2.1.3', 'V = IR'),
    ('RP3', 'Required practical: resistance of a wire with length, and of resistors in series and parallel')])
s.card('I-V characteristics and components', [
    ('4.2.1.4a', 'Ohmic conductors, filament lamps and diodes: I-V graphs'),
    ('4.2.1.4b', 'Thermistors and LDRs and their uses in circuits'),
    ('RP4', 'Required practical: I-V characteristics of a resistor, lamp and diode')])
s.card('Series and parallel circuits', [
    ('4.2.2a', 'Rules for current, potential difference and resistance in series and parallel'),
    ('4.2.2b', 'Total resistance in series; why adding resistors in parallel lowers it')])
s.card('Mains electricity and power', [
    ('4.2.3.1', 'Direct and alternating potential difference; UK mains 230 V, 50 Hz'),
    ('4.2.3.2', 'Three-core cable: live, neutral and earth wires and safety'),
    ('4.2.4.1', 'Power: P = VI and P = I²R'),
    ('4.2.4.2', 'Energy transferred by appliances: E = Pt and E = QV'),
    ('4.2.4.3', 'The National Grid: step-up and step-down transformers and why')])
s.card('Static electricity', [
    ('4.2.5.1', 'Charging by friction; attraction and repulsion; sparks'),
    ('4.2.5.2', 'Electric fields around charged objects')])

s.sec('Particle model of matter')
s.card('Density and changes of state', [
    ('4.3.1.1', 'Density ρ = m/V and the particle model of solids, liquids and gases'),
    ('RP5', 'Required practical: density of regular and irregular solids and liquids'),
    ('4.3.1.2', 'Changes of state are physical changes; mass is conserved')])
s.card('Internal energy and latent heat', [
    ('4.3.2.1', 'Internal energy: kinetic and potential energy of the particles'),
    ('4.3.2.2', 'Temperature change and specific heat capacity'),
    ('4.3.2.3', 'Specific latent heat of fusion and vaporisation: E = mL; heating and cooling graphs')])
s.card('Gas pressure', [
    ('4.3.3.1', 'Particle motion in gases; temperature and average kinetic energy'),
    ('4.3.3.2', 'Pressure and volume at constant temperature: pV = constant'),
    ('4.3.3.3', '[H] Doing work on a gas raises its temperature (bicycle pump)')])

s.sec('Atomic structure')
s.card('Atoms and isotopes', [
    ('4.4.1.1', 'Structure and size of the atom; electrons moving between energy levels'),
    ('4.4.1.2', 'Mass number, atomic number and isotopes; ions'),
    ('4.4.1.3', 'How the model of the atom developed: plum pudding, alpha scattering, Bohr, Chadwick')])
s.card('Radioactive decay', [
    ('4.4.2.1', 'Alpha, beta, gamma and neutron emission: penetration and ionising power; activity in becquerels'),
    ('4.4.2.2', 'Nuclear equations for alpha and beta decay'),
    ('4.4.2.3', 'Half-life and random decay; [H] net decline as a ratio'),
    ('4.4.2.4', 'Contamination and irradiation; why results are peer reviewed')])
s.card('Uses and hazards of radiation', [
    ('4.4.3.1', 'Background radiation: sources and dose in sieverts'),
    ('4.4.3.2', 'Why half-life matters for the hazard'),
    ('4.4.3.3', 'Medical uses: exploring and treating the body; weighing risks')])
s.card('Fission and fusion', [
    ('4.4.4.1', 'Nuclear fission and chain reactions in a reactor'),
    ('4.4.4.2', 'Nuclear fusion')])

s.sec('Forces')
s.card('Forces and resultants', [
    ('4.5.1.1', 'Scalars and vectors'),
    ('4.5.1.2', 'Contact and non-contact forces'),
    ('4.5.1.3', 'Weight W = mg; centre of mass'),
    ('4.5.1.4', 'Resultant forces; [H] free body and scale vector diagrams, resolving forces')])
s.card('Work done and elasticity', [
    ('4.5.2', 'Work done W = Fs; work against friction heats things up'),
    ('4.5.3a', 'Elastic and inelastic deformation; F = ke and the limit of proportionality'),
    ('4.5.3b', 'Elastic potential energy stored in a spring'),
    ('RP6', 'Required practical: force and extension of a spring')])
s.card('Moments, levers and gears', [
    ('4.5.4', 'Moments M = Fd; balancing; levers and gears as force multipliers')])
s.card('Pressure in fluids', [
    ('4.5.5.1.1', 'Pressure p = F/A acting at right angles to a surface'),
    ('4.5.5.1.2', '[H] p = hρg; upthrust and why things float or sink'),
    ('4.5.5.2', 'Atmospheric pressure and how it changes with height')])
s.card('Describing motion', [
    ('4.5.6.1.1', 'Distance and displacement; speed, typical speeds and velocity (4.5.6.1.2, 4.5.6.1.3)'),
    ('4.5.6.1.4', 'Distance-time graphs; speed from the gradient; [H] tangents'),
    ('4.5.6.1.5', 'Acceleration a = Δv/t; velocity-time graphs and area as distance; v² − u² = 2as')])
s.card('Newton\'s laws', [
    ('4.5.6.2.1', 'First law; [H] inertia'),
    ('4.5.6.2.2', 'Second law F = ma; [H] inertial mass'),
    ('RP7', 'Required practical: effect of force and of mass on acceleration'),
    ('4.5.6.2.3', 'Third law')])
s.card('Stopping distances', [
    ('4.5.6.3.1', 'Stopping distance = thinking distance + braking distance'),
    ('4.5.6.3.2', 'Reaction time and what affects it'),
    ('4.5.6.3.3', 'Factors affecting braking distance; [H] braking force and work done (4.5.6.3.4)')])
s.card('Momentum', [
    ('4.5.7.1', '[H] Momentum p = mv'),
    ('4.5.7.2', '[H] Conservation of momentum in collisions and explosions'),
    ('4.5.7.3', '[H] F = mΔv/Δt; safety features that increase the time of impact')])

s.sec('Waves')
s.card('Wave properties', [
    ('4.6.1.1', 'Transverse and longitudinal waves'),
    ('4.6.1.2', 'Amplitude, wavelength, frequency, period; v = fλ'),
    ('RP8', 'Required practical: measure the speed, frequency and wavelength of waves in a ripple tank and on a string')])
s.card('Reflection, sound and detection', [
    ('4.6.1.3', 'Reflection, transmission and absorption; ray diagrams'),
    ('4.6.1.4', '[H] Sound in solids and the ear; human hearing range'),
    ('4.6.1.5', '[H] Ultrasound, echo sounding and seismic waves (P and S) for exploring the Earth')])
s.card('Electromagnetic waves', [
    ('4.6.2.1', 'The electromagnetic spectrum in order of wavelength and frequency'),
    ('4.6.2.2', 'Refraction and wave front diagrams [H]'),
    ('RP9', 'Required practical: reflection and refraction of light by different substances'),
    ('4.6.2.3', 'Radio waves and circuits [H]; hazards of UV, X-rays and gamma rays'),
    ('4.6.2.4', 'Uses of each part of the spectrum')])
s.card('Lenses and visible light', [
    ('4.6.2.5', 'Convex and concave lenses, ray diagrams, real and virtual images; magnification'),
    ('4.6.2.6', 'Colour, filters, and specular and diffuse reflection')])
s.card('Black body radiation', [
    ('4.6.3.1', 'All objects emit and absorb infrared; hotter objects emit more'),
    ('RP10', 'Required practical: how the type of surface affects infrared absorbed or emitted'),
    ('4.6.3.2', 'Perfect black bodies; [H] balance of radiation and the Earth\'s temperature')])

s.sec('Magnetism and electromagnetism')
s.card('Magnets and electromagnets', [
    ('4.7.1.1', 'Poles; permanent and induced magnets'),
    ('4.7.1.2', 'Magnetic fields, field lines and the compass'),
    ('4.7.2.1', 'Field around a wire and a solenoid; electromagnets and their uses')])
s.card('The motor effect', [
    ('4.7.2.2', '[H] Fleming\'s left-hand rule and F = BIl'),
    ('4.7.2.3', '[H] How an electric motor works'),
    ('4.7.2.4', '[H] Loudspeakers and headphones')])
s.card('Induction and transformers', [
    ('4.7.3.1', '[H] Induced potential and what affects it'),
    ('4.7.3.2', '[H] Alternators and dynamos; output graphs'),
    ('4.7.3.3', '[H] Microphones'),
    ('4.7.3.4', '[H] Transformers: turns ratio and Vs × Is = Vp × Ip')])

s.sec('Space physics')
s.card('The solar system and stars', [
    ('4.8.1.1', 'Our solar system and how it formed'),
    ('4.8.1.2', 'Life cycle of a star depending on its size; how elements are made')])
s.card('Orbits and red-shift', [
    ('4.8.1.3', 'Gravity and circular orbits; [H] speed and orbit radius'),
    ('4.8.2', 'Red-shift, the expanding universe and the Big Bang; dark matter and dark energy')])
s.save('phys8463.json')
