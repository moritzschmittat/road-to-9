from mk import Subj
s = Subj('addm6993', 'Additional Maths', 'OCR FSMQ 6993',
         'https://www.ocr.org.uk/Images/457916-specification-from-2018-.pdf',
         icon='fm', papers=[['Paper 1', '2027-06-18']],
         past='https://www.ocr.org.uk/qualifications/past-paper-finder/',
         qual=('OCR Level 3 FSMQ Additional Maths', '6993', 'ocr-fsmq-additional-maths'))
s.k_ = 'maths'

s.sec('Algebra')
s.card('Algebraic manipulation and polynomials', [
    ('AL1', 'Vocabulary: constant, coefficient, expression, equation, identity, polynomial'),
    ('AL2', 'Simplify algebraic fractions and expressions with square roots'),
    ('AL3', 'Add, subtract, multiply and divide polynomials'),
    ('AL4', 'Find linear factors using the factor theorem')])
s.card('Completing the square and solving equations', [
    ('AL5', 'Complete the square of a quadratic'),
    ('AL6', 'Set up and solve linear, quadratic and cubic equations, and simultaneous equations')])
s.card('Inequalities', [
    ('AL7', 'Manipulate inequalities'),
    ('AL8', 'Solve linear and quadratic inequalities and show the solution'),
    ('AL9', 'Shade regions for linear inequalities in two variables')])
s.card('Recurrence relationships', [
    ('AL10', 'Notation of recurrence relationships; generate terms'),
    ('AL11', 'Model with recurrence relationships, such as compound interest')])

s.sec('Enumeration')
s.card('Binomial expansion and counting', [
    ('EN1', 'Expand (a + b)ⁿ for positive whole n'),
    ('EN2', 'Tree diagrams, two-way tables, Venn diagrams and the binomial distribution to count outcomes'),
    ('EN3', 'Product rule for counting; n!')])
s.card('Permutations, combinations and probability', [
    ('EN4', 'Permutations, ⁿPr'),
    ('EN5', 'Combinations, ⁿCr'),
    ('EN6', 'Counting problems, including probability')])

s.sec('Coordinate geometry')
s.card('Lines and circles', [
    ('CG1', 'Distance between two points'),
    ('CG2', 'Mid-point of a line segment'),
    ('CG3', 'Equation of a circle (x − a)² + (y − b)² = r²')])
s.card('Graphs, tangents and normals', [
    ('CG4', 'Sketch and plot linear, polynomial, trig and exponential functions'),
    ('CG5', 'Gradient, intercept, tangent and normal in coordinate problems')])
s.card('Linear programming', [
    ('CG6', 'Write real situations as linear inequalities'),
    ('CG7', 'Use their graphs to maximise or minimise'),
    ('CG8', 'Objective functions in two variables')])

s.sec('Pythagoras and trigonometry')
s.card('Trig ratios, sine and cosine rules', [
    ('PT1', 'sin, cos and tan of any angle (degrees) and their graphs'),
    ('PT2', 'Sine and cosine rules, including the ambiguous case')])
s.card('Trig identities and equations', [
    ('PT3', 'tan θ = sin θ / cos θ'),
    ('PT4', 'sin² θ + cos² θ = 1'),
    ('PT5', 'Solve trig equations in a given interval')])
s.card('Trigonometry in 3D', [
    ('PT6', 'Pythagoras and trigonometry in 2D and 3D problems, such as the angle of greatest slope')])

s.sec('Calculus')
s.card('Differentiation', [
    ('CA1', 'Differentiate kxⁿ and sums of such terms'),
    ('CA2', 'The gradient function as a rate of change'),
    ('CA3', 'Gradient of a curve equals gradient of the tangent'),
    ('CA4', 'Equations of tangents and normals')])
s.card('Stationary points and curve sketching', [
    ('CA5', 'Find stationary points'),
    ('CA6', 'Decide their nature'),
    ('CA7', 'Sketch curves with known stationary points')])
s.card('Integration and areas', [
    ('CA8', 'Integrate kxⁿ and sums of such terms'),
    ('CA9', 'Integration as the reverse of differentiation; find a curve from its gradient'),
    ('CA10', 'Indefinite and definite integrals; constant of integration'),
    ('CA11', 'Evaluate definite integrals'),
    ('CA12', 'Area between a curve and the x-axis; between two curves (CA13)')])
s.card('Kinematics', [
    ('CA14', 'Differentiate and integrate with respect to time for displacement, velocity and acceleration'),
    ('CA15', 'Constant acceleration formulae as a special case')])

s.sec('Numerical methods')
s.card('Solving equations numerically', [
    ('NM1', 'Change of sign to locate roots'),
    ('NM2', 'Simple iteration'),
    ('NM3', 'When these methods fail')])
s.card('Numerical gradients and areas', [
    ('NM4', 'Chords to estimate the gradient of a tangent; improving the estimate (NM5)'),
    ('NM6', 'Rectangles to estimate area under a curve'),
    ('NM7', 'Trapezium rule'),
    ('NM8', 'Over or under estimate?'),
    ('NM9', 'Numerical methods in context')])

s.sec('Exponentials and logarithms')
s.card('Exponentials and logarithms', [
    ('EL1', 'The function kaˣ and its graph'),
    ('EL2', 'logₐx as the inverse of aˣ'),
    ('EL3', 'Laws of logarithms')])
s.card('Using logs: linear form and growth', [
    ('EL4', 'Turn y = kaˣ and y = kxⁿ into straight lines'),
    ('EL5', 'Estimate k and a, or k and n, from the graph'),
    ('EL6', 'Solve aˣ = b'),
    ('EL7', 'Exponential growth and decay problems')])
s.save('addm6993.json')
