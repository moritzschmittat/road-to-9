from mk import Subj
s = Subj('maths1ma1', 'Maths', 'Edexcel GCSE 1MA1',
         'https://qualifications.pearson.com/content/dam/pdf/GCSE/mathematics/2015/specification-and-sample-assesment/gcse-maths-2015-specification.pdf',
         icon='maths', papers=[['Paper 1H (non-calculator)', '2027-05-14'], ['Paper 2H (calculator)', '2027-05-27'], ['Paper 3H (calculator)', '2027-06-14']],
         past='https://qualifications.pearson.com/en/qualifications/edexcel-gcses/mathematics-2015.coursematerials.html',
         qual=('Edexcel GCSE Maths', '1MA1', 'edexcel-gcse-maths'))
s.k_ = 'maths'

s.sec('Number')
s.card('Ordering and the four operations', [
    ('N1', 'Order integers, decimals and fractions; use =, ≠, <, >, ≤, ≥'),
    ('N2', 'Written methods with integers, decimals and fractions, positive and negative'),
    ('N3', 'Inverse operations and order of operations')])
s.card('Primes, factors and listing', [
    ('N4', 'Primes, factors, multiples, HCF and LCM; prime factorisation'),
    ('N5', 'Systematic listing and the product rule for counting')])
s.card('Powers, roots and indices', [
    ('N6', 'Squares, cubes and roots; know the common ones'),
    ('N7', 'Integer and fractional indices'),
    ('N9', 'Standard form: calculate and interpret')])
s.card('Fractions, decimals and surds', [
    ('N8', 'Exact calculations with fractions, surds and π; simplify surds and rationalise denominators'),
    ('N10', 'Terminating decimals and fractions; change recurring decimals to fractions'),
    ('N11', 'Fractions in ratio problems'),
    ('N12', 'Fractions and percentages as operators')])
s.card('Estimation, rounding and bounds', [
    ('N13', 'Standard units of measure'),
    ('N14', 'Estimate answers and check with approximation'),
    ('N15', 'Round to decimal places and significant figures; truncation; error intervals'),
    ('N16', 'Upper and lower bounds in calculations')])

s.sec('Algebra')
s.card('Expressions and expanding', [
    ('A1', 'Algebraic notation and manipulation; index laws in algebra'),
    ('A3', 'Expressions, equations, formulae, identities, terms and factors'),
    ('A4a', 'Collect like terms, expand brackets including products of two or more binomials')])
s.card('Factorising and algebraic fractions', [
    ('A4b', 'Factorise, including quadratics and the difference of two squares'),
    ('A4c', 'Simplify algebraic fractions and do all four operations with them')])
s.card('Formulae, identities and proof', [
    ('A2', 'Substitute into formulae'),
    ('A5', 'Rearrange formulae, including where the subject appears twice'),
    ('A6', 'Equations versus identities; algebraic proof')])
s.card('Functions', [
    ('A7', 'Functions, inverse functions and composite functions')])
s.card('Straight-line graphs', [
    ('A8', 'Coordinates in four quadrants'),
    ('A9', 'y = mx + c; parallel and perpendicular lines; equation from two points'),
    ('A10', 'Gradients and intercepts')])
s.card('Quadratic and other graphs', [
    ('A11', 'Roots, intercepts and turning points of quadratics; completing the square to find the turning point'),
    ('A12', 'Recognise and sketch linear, quadratic, cubic, reciprocal, exponential and trig graphs'),
    ('A13', 'Translations and reflections of graphs')])
s.card('Real-life graphs and gradients', [
    ('A14', 'Graphs of real situations, including distance-time and velocity-time'),
    ('A15', 'Gradients at a point and areas under graphs, and what they mean'),
    ('A16', 'Equation of a circle centred at the origin; tangent to a circle at a point')])
s.card('Linear equations and inequalities', [
    ('A17', 'Solve linear equations, including unknowns on both sides'),
    ('A21', 'Form equations from situations and solve them'),
    ('A22', 'Linear inequalities on number lines and graphs; quadratic inequalities')])
s.card('Quadratic equations', [
    ('A18', 'Solve quadratics by factorising, completing the square and the formula')])
s.card('Simultaneous equations and iteration', [
    ('A19', 'Simultaneous equations: linear and linear, linear and quadratic; graphically too'),
    ('A20', 'Approximate solutions using iteration')])
s.card('Sequences', [
    ('A23', 'Term-to-term and position-to-term rules'),
    ('A24', 'Special sequences: triangular, square, cube, Fibonacci-type, geometric, surd'),
    ('A25', 'nth term of linear and quadratic sequences')])

s.sec('Ratio, proportion and rates of change')
s.card('Units, scales and ratio', [
    ('R1', 'Convert between units, including area, volume and compound units'),
    ('R2', 'Scale factors, scale diagrams and maps'),
    ('R3', 'One quantity as a fraction of another'),
    ('R4', 'Ratio notation and simplest form'),
    ('R5', 'Share in a ratio; part:part and part:whole')])
s.card('Ratio, fractions and proportion', [
    ('R6', 'Express a relationship as a ratio or fraction'),
    ('R7', 'Proportion as equal ratios'),
    ('R8', 'Ratios linked to fractions and linear functions'),
    ('R12', 'Compare lengths, areas and volumes using ratio; similar shapes')])
s.card('Percentages and growth', [
    ('R9', 'Percentages: change, reverse percentages, simple interest'),
    ('R16', 'Growth and decay, compound interest, iterative processes')])
s.card('Direct and inverse proportion', [
    ('R10', 'Direct and inverse proportion, including graphs'),
    ('R13', 'Inverse proportion as proportional to 1/x; construct equations')])
s.card('Compound units and rates of change', [
    ('R11', 'Speed, density, pressure, rates of pay, unit pricing'),
    ('R14', 'Gradient as a rate of change'),
    ('R15', 'Gradient at a point on a curve as an instantaneous rate')])

s.sec('Geometry and measures')
s.card('Angles and polygons', [
    ('G1', 'Notation and vocabulary of shapes'),
    ('G3', 'Angle facts: at a point, on a line, vertically opposite, parallel lines, polygons'),
    ('G4', 'Properties of triangles, quadrilaterals and other polygons')])
s.card('Constructions and loci', [
    ('G2', 'Ruler and compass constructions; loci'),
    ('G15', 'Measure lines and angles; bearings')])
s.card('Congruence and similarity', [
    ('G5', 'Congruent triangles: SSS, SAS, ASA, RHS'),
    ('G6', 'Use angle facts, congruence and similarity in proofs'),
    ('G7', 'Congruent and similar shapes'),
    ('G19', 'Similarity: lengths, areas and volumes in similar shapes')])
s.card('Transformations', [
    ('G7b', 'Rotation, reflection, translation and enlargement (including fractional and negative scale factors)'),
    ('G8', 'Combinations of transformations')])
s.card('Circles and circle theorems', [
    ('G9', 'Circle vocabulary: radius, chord, tangent, arc, sector, segment'),
    ('G10', 'Circle theorems: apply and prove them')])
s.card('3D shapes, plans and elevations', [
    ('G11', 'Geometry problems on coordinate axes'),
    ('G12', 'Faces, edges and vertices of 3D shapes'),
    ('G13', 'Plans and elevations'),
    ('G14', 'Units of measure')])
s.card('Area and volume', [
    ('G16', 'Area of triangles, parallelograms, trapezia; volume of prisms'),
    ('G17', 'Circles; surface area and volume of spheres, pyramids, cones and composite solids'),
    ('G18', 'Arc length and area of a sector')])
s.card('Pythagoras and right-angled trigonometry', [
    ('G20a', 'Pythagoras in 2D and 3D'),
    ('G20b', 'sin, cos and tan in right-angled triangles, in 2D and 3D'),
    ('G21', 'Exact values of sin, cos and tan for key angles')])
s.card('Sine rule, cosine rule and area', [
    ('G22', 'Sine rule and cosine rule'),
    ('G23', 'Area = ½ab sin C')])
s.card('Vectors', [
    ('G24', 'Translations as column vectors'),
    ('G25', 'Add, subtract and multiply vectors; vector arguments and proof')])

s.sec('Probability')
s.card('Probability basics', [
    ('P1', 'Frequency of outcomes; relative frequency'),
    ('P2', 'Randomness, fairness and equally likely outcomes'),
    ('P3', 'Expected frequency'),
    ('P4', 'Probabilities add up to 1'),
    ('P5', 'Larger samples get closer to theoretical probability')])
s.card('Combined events and conditional probability', [
    ('P6', 'Venn diagrams, tables and grids; sets notation'),
    ('P7', 'Sample spaces for combined experiments'),
    ('P8', 'Independent and dependent events; tree diagrams'),
    ('P9', 'Conditional probability from trees, Venn diagrams and tables')])

s.sec('Statistics')
s.card('Sampling and charts', [
    ('S1', 'Samples and populations; limits of sampling'),
    ('S2', 'Tables, charts and diagrams, including time series'),
    ('S3', 'Histograms with unequal class widths; cumulative frequency graphs')])
s.card('Averages, spread and scatter graphs', [
    ('S4', 'Compare distributions using averages, range, quartiles, box plots'),
    ('S5', 'Apply statistics to describe a population'),
    ('S6', 'Scatter graphs, correlation, lines of best fit, interpolation and extrapolation')])
s.save('maths1ma1.json')
