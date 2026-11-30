"""Pearson Edexcel A level Further Mathematics (9FM0) topic tree, from the specification (Issue 3).

Papers (75 marks, 1 h 30 min each): 9FM0/01 Core Pure Mathematics 1 and 9FM0/02 Core Pure Mathematics 2 (any Core Pure
content); two option papers from 3A Further Pure 1, 3B Further Statistics 1, 3C Further Mechanics 1, 3D Decision 1,
4A Further Pure 2, 4B Further Statistics 2, 4C Further Mechanics 2, 4D Decision 2.

`kw` are (regex, weight) pairs used only to sort the real Edexcel questions into topics (gen/pastidx.py).
"""

SECTIONS = [
    {"n": 1, "name": "Core Pure Mathematics", "short": "Core Pure", "papers": (1, 2), "group": "Core Pure", "code": ("01", "02")},
    {"n": 2, "name": "Further Pure Mathematics 1", "short": "FP1", "papers": (3,), "group": "Options", "code": ("3A",)},
    {"n": 3, "name": "Further Statistics 1", "short": "FS1", "papers": (3,), "group": "Options", "code": ("3B",)},
    {"n": 4, "name": "Further Mechanics 1", "short": "FM1", "papers": (3,), "group": "Options", "code": ("3C",)},
    {"n": 5, "name": "Decision Mathematics 1", "short": "D1", "papers": (3,), "group": "Options", "code": ("3D",)},
    {"n": 6, "name": "Further Pure Mathematics 2", "short": "FP2", "papers": (4,), "group": "Options", "code": ("4A",)},
    {"n": 7, "name": "Further Statistics 2", "short": "FS2", "papers": (4,), "group": "Options", "code": ("4B",)},
    {"n": 8, "name": "Further Mechanics 2", "short": "FM2", "papers": (4,), "group": "Options", "code": ("4C",)},
    {"n": 9, "name": "Decision Mathematics 2", "short": "D2", "papers": (4,), "group": "Options", "code": ("4D",)},
]
MODULES = SECTIONS
OPTION_SEC = {"3A": 2, "3B": 3, "3C": 4, "3D": 5, "4A": 6, "4B": 7, "4C": 8, "4D": 9}
OPTION_NAME = {"3A": "Further Pure 1", "3B": "Further Statistics 1", "3C": "Further Mechanics 1", "3D": "Decision 1",
               "4A": "Further Pure 2", "4B": "Further Statistics 2", "4C": "Further Mechanics 2", "4D": "Decision 2"}

PAPERS = {
    1: {"code": "9FM0/01", "name": "Paper 1", "long": "Core Pure Mathematics 1", "marks": 75, "time": "1 hour 30 minutes", "minutes": 90,
        "sections": (1,), "layout": "Any Core Pure content. About 9 questions; calculator allowed."},
    2: {"code": "9FM0/02", "name": "Paper 2", "long": "Core Pure Mathematics 2", "marks": 75, "time": "1 hour 30 minutes", "minutes": 90,
        "sections": (1,), "layout": "Any Core Pure content. About 9 questions; calculator allowed."},
    3: {"code": "9FM0/3A–3D", "name": "Paper 3", "long": "Option 1: Further Pure 1, Further Statistics 1, Further Mechanics 1 or Decision 1", "marks": 75,
        "time": "1 hour 30 minutes", "minutes": 90, "sections": (2, 3, 4, 5), "layout": "One option paper, about 7–8 questions."},
    4: {"code": "9FM0/4A–4D", "name": "Paper 4", "long": "Option 2: Further Pure 2, Further Statistics 2, Further Mechanics 2 or Decision 2", "marks": 75,
        "time": "1 hour 30 minutes", "minutes": 90, "sections": (6, 7, 8, 9), "layout": "One option paper, about 7–8 questions."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]

# (code, slug, name, section, summary, keywords)
_T = [
    # ------------------------------------------------------------------ Core Pure
    ("CP1", "induction", "Proof by induction", 1,
     "Proof by mathematical induction for sums of series, divisibility results, matrix powers and inequalities/recurrence results.",
     [(r"induction", 8), (r"for all (positive )?integers|n\s*∈\s*ℤ\+|for all n\s*[≥⩾]", 3), (r"divisible by", 4), (r"prove that", 1)]),
    ("CP2", "complex", "Complex numbers", 1,
     "Arithmetic of complex numbers; complex conjugates and roots of polynomials with real coefficients; the Argand diagram; modulus and argument; "
     "loci and regions in the Argand diagram.",
     [(r"complex number", 4), (r"argand", 6), (r"\bz\s*\*|conjugate", 4), (r"\|z\s*[−+-]", 4), (r"arg\s*\(?z", 4), (r"\blocus|loci", 4), (r"\bi\b", 0.5), (r"real and imaginary", 3)]),
    ("CP2.6", "de-moivre", "De Moivre's theorem and exponential form", 1,
     "Exponential form re^(iθ); multiplying and dividing in modulus–argument form; de Moivre's theorem; using it for trigonometric identities and "
     "sums of series; nth roots of complex numbers and of unity, and their geometry.",
     [(r"de moivre", 8), (r"e\s*i\s*θ|re\s*iθ|exponential form", 5), (r"roots of unity|nth roots|fifth roots|cube roots of", 6), (r"cos\s*\d\s*θ\s*=|sin\s*\d\s*θ\s*=|cos\s*n\s*θ", 4)]),
    ("CP3", "matrices", "Matrices", 1,
     "Matrix addition and multiplication; determinants and inverses of 2 × 2 and 3 × 3 matrices; linear transformations in 2D and 3D, invariant points "
     "and lines; solving systems of three linear equations and their geometric interpretation.",
     [(r"matri(x|ces)", 5), (r"determinant|det\s*\(", 5), (r"invariant", 6), (r"transformation", 3), (r"singular|non-singular", 5), (r"inverse", 1.5), (r"enlargement|rotation|reflection|shear|stretch", 2)]),
    ("CP4", "roots-polynomials", "Roots of polynomials", 1,
     "Relationships between the roots and coefficients of quadratic, cubic and quartic equations; forming equations whose roots are related to "
     "those of a given equation by a linear or reciprocal transformation.",
     [(r"roots? (of the )?equation", 2), (r"α\s*\+\s*β|αβ|α\s*,\s*β\s*(and|,)\s*γ", 6), (r"\bα\b|\bβ\b|\bγ\b", 1.5), (r"whose roots are", 6), (r"cubic equation|quartic", 3)]),
    ("CP4.2", "series", "Series and Maclaurin series", 1,
     "Sums of series using standard results for Σr, Σr², Σr³; the method of differences; Maclaurin series and their use in approximation and limits.",
     [(r"method of differences", 8), (r"maclaurin", 8), (r"Σ|∑|sum of the series|r\s*=\s*1", 3), (r"ascending powers of x|series expansion", 3), (r"limit", 1.5)]),
    ("CP5", "further-calculus", "Further calculus", 1,
     "Improper integrals; mean value of a function; volumes of revolution about the x- and y-axes (including parametric curves); integrating with partial "
     "fractions and inverse trigonometric functions (arcsin, arctan forms).",
     [(r"rotated through 2 ?π|rotated (through|about)|about the [xy] ?-axis|vertical cross-section", 4), (r"volume of revolution|rotated .*(2π|360°|through 2π)|solid (generated|formed)", 6), (r"improper", 7), (r"mean value", 7), (r"arctan|arcsin|tan\s*[−-]\s*1|sin\s*[−-]\s*1", 3),
      (r"∫|integral", 1.5), (r"partial fraction", 2)]),
    ("CP6", "vectors-planes", "Vectors: lines and planes", 1,
     "Vector and Cartesian equations of lines and planes; the scalar product; angles between lines and planes; intersections of lines and planes; "
     "shortest distances between points, lines and planes.",
     [(r"\bplane\b|planes", 5), (r"\bline\s*l\s*\d|equation of (the )?line", 3), (r"r\s*\.\s*n|r\s*=", 3), (r"scalar product", 4), (r"shortest distance|perpendicular distance", 4),
      (r"skew", 6), (r"\bi\s*[+−-]|\bj\b|\bk\b", 1), (r"acute angle between", 3)]),
    ("CP7", "polar", "Polar coordinates", 1,
     "Polar coordinates and conversion to Cartesian form; sketching polar curves (r = a cos θ, cardioids, spirals); areas enclosed by polar curves; "
     "tangents parallel and perpendicular to the initial line.",
     [(r"polar", 8), (r"initial line", 7), (r"\br\s*=\s*\d*\s*(a\s*)?\(?\s*\d*\s*[+−-]?\s*\d*\s*(cos|sin)\s*θ", 4), (r"cardioid", 7), (r"pole\b", 4)]),
    ("CP8", "hyperbolic", "Hyperbolic functions", 1,
     "Definitions and graphs of sinh, cosh and tanh and their inverses (logarithmic forms); hyperbolic identities; differentiating and integrating "
     "hyperbolic functions; integrals giving arsinh, arcosh forms.",
     [(r"sinh|cosh|tanh", 7), (r"arsinh|arcosh|artanh", 8), (r"hyperbolic", 7)]),
    ("CP9", "de-first-order", "First-order differential equations", 1,
     "First-order linear differential equations solved with an integrating factor; general and particular solutions; modelling with differential "
     "equations and interpreting solutions.",
     [(r"integrating factor", 8), (r"differential equation", 3), (r"d\s*y\s*/?\s*d\s*x\s*\+\s*.*y\s*=", 3), (r"general solution|particular solution", 2), (r"model", 1)]),
    ("CP9.4", "de-second-order", "Second-order differential equations", 1,
     "Second-order linear differential equations with constant coefficients: auxiliary equation, complementary function, particular integral; "
     "simple harmonic motion, damped and forced oscillations; coupled first-order systems (e.g. predator–prey).",
     [(r"\bd 2 [a-zθ]\b", 7), (r"pendulum|spring|diving board|oscillat|bungee", 3), (r"population of [^.]{0,40} into a population|predator", 5), (r"d\s*2\s*[yx]\s*/?\s*d\s*[tx]\s*2|second order", 5), (r"auxiliary equation|complementary function|particular integral", 8), (r"simple harmonic|damped|damping", 6),
      (r"coupled|predator|prey|two populations", 5), (r"d\s*x\s*/?\s*d\s*t\s*=.*d\s*y\s*/?\s*d\s*t", 3)]),
    # ------------------------------------------------------------------ FP1
    ("FP1.1", "fp1-vectors-conics", "Vector product and conic sections", 2,
     "The vector (cross) product, areas of triangles and parallelograms, volumes of tetrahedra and the scalar triple product; parabolas, ellipses, hyperbolas "
     "and rectangular hyperbolas in Cartesian and parametric form, foci, directrices and eccentricity; tangents and normals; loci.",
     [(r"vector product|cross product|×", 3), (r"tetrahedron|parallelepiped|triple product", 6), (r"parabola|ellipse|hyperbola", 6), (r"directrix|focus|foci|eccentricity", 6), (r"tangent|normal", 1.5)]),
    ("FP1.4", "fp1-inequalities-t", "Inequalities and the t-formulae", 2,
     "Algebraic inequalities including those with rational functions and modulus; the t-substitution t = tan(x/2) for trigonometric equations and integrals.",
     [(r"inequalit", 5), (r"t\s*=\s*tan|tan\s*\(?\s*x\s*/\s*2|t-formula|t-substitution", 8), (r"set of values|solve the inequality", 4), (r"\|", 1)]),
    ("FP1.6", "fp1-taylor-numerical", "Taylor series, calculus methods and numerical methods", 2,
     "Taylor series about x = a; limits with L'Hospital's rule; Weierstrass substitution in integration; numerical solution of differential equations "
     "(Euler, midpoint and Simpson's rule); reducible differential equations by substitution.",
     [(r"taylor", 8), (r"l'?h[oô]pital|l'?hospital", 8), (r"euler|midpoint|simpson", 6), (r"substitution .* differential equation|reduce", 3), (r"limit", 2)]),
    # ------------------------------------------------------------------ FS1
    ("FS1.1", "fs1-distributions", "Discrete distributions and generating functions", 3,
     "Discrete random variables: expectation and variance, E(aX + b); Poisson, binomial, geometric and negative binomial distributions; Poisson approximation "
     "to the binomial; probability generating functions and their use.",
     [(r"poisson|po\s*\(", 5), (r"geometric|negative binomial", 6), (r"generating function|g\s*x\s*\(\s*t\s*\)", 7), (r"e\s*\(\s*x\s*\)|var\s*\(", 2), (r"probability distribution", 2)]),
    ("FS1.4", "fs1-hypothesis", "Hypothesis tests and quality of tests", 3,
     "Hypothesis tests for the mean of a Poisson distribution and the parameter of a geometric distribution; critical regions; Type I and Type II errors, "
     "size and power of a test, power functions.",
     [(r"hypothes", 3), (r"type i|type ii", 8), (r"power of the test|power function|size of the test", 8), (r"critical region", 4), (r"significance", 1)]),
    ("FS1.6", "fs1-chi-clt", "Chi-squared tests and the central limit theorem", 3,
     "χ² goodness-of-fit tests for discrete and continuous distributions, contingency tables, degrees of freedom and pooling; the central limit theorem "
     "for the distribution of the sample mean.",
     [(r"χ\s*2|chi[- ]squared|goodness of fit|contingency", 8), (r"degrees of freedom", 6), (r"central limit", 8), (r"expected frequenc", 5), (r"sample mean", 2)]),
    # ------------------------------------------------------------------ FM1
    ("FM1.1", "fm1-momentum", "Momentum and impulse", 4,
     "Momentum and impulse in one and two dimensions; the impulse–momentum principle; conservation of linear momentum; impulse as a vector.",
     [(r"impulse", 6), (r"momentum", 5), (r"\bi\s*[+−-].*j|N\s*s", 1.5), (r"collid|collision", 2)]),
    ("FM1.2", "fm1-work-energy", "Work, energy, power and elastic strings", 4,
     "Work done by forces, kinetic and potential energy, the work–energy principle, power and driving force; Hooke's law for elastic strings and springs, "
     "elastic potential energy and problems combining them.",
     [(r"work[- ]energy principle", 7), (r"power|kW|driving force|resistance to motion", 3), (r"elastic string|elastic spring|modulus of elasticity|natural length", 7),
      (r"elastic (potential )?energy", 6), (r"work done", 3)]),
    ("FM1.4", "fm1-collisions", "Elastic collisions", 4,
     "Newton's law of restitution and the coefficient of restitution e; direct collisions between spheres and with walls; loss of kinetic energy; "
     "successive collisions; oblique collisions with a smooth plane and between smooth spheres.",
     [(r"coefficient of restitution|\be\b\s*[=,]", 7), (r"restitution", 6), (r"rebounds?|bounce", 3), (r"oblique|smooth (vertical )?wall|smooth plane", 4), (r"sphere", 2),
      (r"loss of kinetic energy|kinetic energy lost", 4)]),
    # ------------------------------------------------------------------ D1
    ("D1.1", "d1-algorithms-graphs", "Algorithms and graphs", 5,
     "Algorithms: bubble sort, quick sort, bin packing (first-fit, first-fit decreasing, full bins), orders of algorithms; graph theory terms; "
     "minimum spanning trees (Kruskal, Prim, matrix form); shortest paths (Dijkstra, Floyd).",
     [(r"bubble sort|quick ?sort|bin packing|first[- ]fit", 7), (r"kruskal|prim'?s?\b|minimum spanning tree", 8), (r"dijkstra|floyd", 8), (r"algorithm", 2),
      (r"order of the algorithm|time complexity", 5), (r"planar|eulerian|semi-eulerian|vertices|arcs", 3)]),
    ("D1.4", "d1-route", "Route inspection and the travelling salesperson", 5,
     "Route inspection (Chinese postman) for networks with odd vertices; the travelling salesperson problem: upper bounds by nearest neighbour and "
     "minimum spanning tree shortcuts, lower bounds by deleting a vertex.",
     [(r"route|returns? to (the )?start|inspect", 3), (r"route inspection|chinese postman", 9), (r"travelling salesperson|tour", 7), (r"nearest neighbour", 8), (r"upper bound|lower bound", 5), (r"odd vertices|repeated arcs", 6)]),
    ("D1.6", "d1-cpa-lp", "Critical path analysis and linear programming", 5,
     "Activity networks, early and late event times, critical activities, float, Gantt (cascade) charts, resource histograms and scheduling; formulating linear "
     "programming problems, graphical solution, the simplex algorithm and integer solutions.",
     [(r"critical path|critical activit|activity network|float|gantt|cascade|precedence table", 7), (r"linear programming|objective|feasible region|constraint", 6),
      (r"simplex|tableau|pivot|slack variable", 7), (r"workers|scheduling", 3)]),
    # ------------------------------------------------------------------ FP2
    ("FP2.1", "fp2-number-groups", "Number theory and groups", 6,
     "Number theory: Euclid's algorithm, Bezout, modular arithmetic, Fermat's little theorem, divisibility tests, combinatorics; groups: axioms, Cayley tables, "
     "orders of elements, cyclic groups, subgroups, Lagrange's theorem, isomorphism.",
     [(r"\bgroup\b|subgroup|cayley|isomorphi|lagrange|identity element|order of (the )?element", 7), (r"modulo|mod\s*\d|congruen", 6), (r"euclid|bezout|fermat|highest common factor|hcf", 6),
      (r"divisib", 2), (r"combinations|arrangements", 2)]),
    ("FP2.3", "fp2-complex-matrices", "Further complex numbers and matrix algebra", 6,
     "Loci and regions in the Argand diagram; transformations of the complex plane w = f(z); eigenvalues and eigenvectors of 2 × 2 and 3 × 3 matrices, "
     "diagonalisation, the Cayley–Hamilton theorem.",
     [(r"eigen", 8), (r"diagonal", 6), (r"cayley[- ]hamilton", 8), (r"w\s*=\s*.*z|transformation .* z-plane|maps? .* (onto|to) .* w", 6), (r"argand|locus", 3)]),
    ("FP2.5", "fp2-calculus-recurrence", "Further calculus and recurrence relations", 6,
     "Reduction formulae; arc lengths and areas of surfaces of revolution; first- and second-order recurrence relations, homogeneous and particular solutions.",
     [(r"reduction formula|i\s*n\s*=|\bi_?n\b", 7), (r"arc length|length of the (curve|arc)|surface area", 7), (r"recurrence relation|u\s*n\s*\+\s*[12]", 6)]),
    # ------------------------------------------------------------------ FS2
    ("FS2.1", "fs2-regression", "Regression and correlation", 7,
     "Least squares regression lines and residuals; product moment correlation coefficient and Spearman's rank correlation coefficient, with hypothesis tests.",
     [(r"regression|least squares|residual", 7), (r"spearman|rank correlation", 8), (r"product moment correlation", 6), (r"s\s*xy|s\s*xx", 4)]),
    ("FS2.3", "fs2-continuous", "Continuous distributions", 7,
     "Continuous random variables: probability density and cumulative distribution functions, mode, median, quartiles, expectation and variance; the continuous "
     "uniform distribution; linear combinations of independent normal random variables.",
     [(r"probability density function|cumulative distribution function|f\s*\(\s*x\s*\)\s*=", 6), (r"continuous uniform|rectangular distribution", 7), (r"linear combination|independent normal", 6),
      (r"median|quartile|mode", 2), (r"e\s*\(\s*x\s*2", 3)]),
    ("FS2.5", "fs2-estimation", "Estimation, confidence intervals and t-tests", 7,
     "Unbiased estimators of mean and variance; confidence intervals for the mean of a normal distribution and for differences of means; Student's t-distribution "
     "and paired / two-sample t-tests; F-tests for variances.",
     [(r"confidence interval", 8), (r"unbiased estimat", 7), (r"t-test|t distribution|student", 7), (r"paired|two[- ]sample", 4), (r"f[- ]test|f distribution|variances", 4)]),
    # ------------------------------------------------------------------ FM2
    ("FM2.1", "fm2-circular", "Motion in a circle", 8,
     "Angular speed; horizontal circular motion (conical pendulum, banked tracks); motion in a vertical circle, conditions to complete the circle and leaving the surface.",
     [(r"circular|circle", 3), (r"angular speed|angular velocity", 5), (r"conical pendulum|banked", 7), (r"vertical circle|complete (the|a) circle|leaves the (surface|sphere)", 7), (r"rad\s*s", 3)]),
    ("FM2.2", "fm2-centres-mass", "Centres of mass", 8,
     "Centres of mass of particles, uniform rods, laminas (standard shapes and composite figures), frameworks and solids of revolution by integration; "
     "equilibrium of suspended and tilting bodies.",
     [(r"centre of mass", 8), (r"lamina", 6), (r"framework", 6), (r"suspended|hangs freely|in equilibrium", 3), (r"topple|tilt", 5), (r"hemisphere|cone|solid", 3)]),
    ("FM2.4", "fm2-dynamics", "Further dynamics and kinematics", 8,
     "Motion in a straight line with variable force (forces depending on time, displacement or velocity), using v dv/dx; simple harmonic motion and elastic strings; "
     "damped motion.",
     [(r"v\s*d\s*v\s*/?\s*d\s*x", 7), (r"simple harmonic", 6), (r"variable force|force of magnitude .*(x|t|v)", 5), (r"resistance .* proportional", 5), (r"at time t", 2)]),
    # ------------------------------------------------------------------ D2
    ("D2.1", "d2-transport-allocation", "Transportation and allocation", 9,
     "Transportation problems: north-west corner method, shadow costs, improvement indices, stepping-stone; allocation (assignment) by the Hungarian algorithm; "
     "formulating as linear programmes.",
     [(r"transportation|north[- ]west corner|stepping[- ]stone|shadow cost|improvement indic", 8), (r"hungarian|allocation|assignment", 7)]),
    ("D2.3", "d2-flows", "Flows in networks", 9,
     "Networks with capacities, cuts and the maximum flow–minimum cut theorem; labelling procedure, flow augmentation; supersources and supersinks; lower capacities.",
     [(r"source|sink", 3), (r"\bflow\b|flows", 4), (r"\bcut\b|cuts", 4), (r"max(imum)?[- ]flow|min(imum)?[- ]cut", 8), (r"supersource|supersink", 8), (r"capacit", 4), (r"augment", 6)]),
    ("D2.5", "d2-games-dp", "Game theory, dynamic programming and decision analysis", 9,
     "Two-person zero-sum games: play-safe strategies, stable solutions, dominance, mixed strategies (graphical method and simplex formulation); dynamic programming "
     "(stage, state, action; minimax and maximin); recurrence relations and decision trees.",
     [(r"game|pay-?off|play[- ]safe|zero[- ]sum|dominan", 7), (r"dynamic programming|stage|state", 6), (r"minimax|maximin", 6), (r"decision tree|expected monetary value|emv", 6)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "group": s["group"],
                   "summary": summary, "kw": kw, "papers": s["papers"], "order": i, "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
CORE = [t["slug"] for t in TOPICS if t["module"] == 1]
