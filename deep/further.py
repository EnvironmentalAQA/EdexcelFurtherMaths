"""A* deep dives for Edexcel A-level Further Maths (9FM0): matrices, complex roots, Kruskal, induction, polar."""
import math
from _svg import *

O, U = (300, 250), 55


def P(x, y):
    return O[0] + x * U, O[1] - y * U


def poly(pts):
    return " ".join(f"{P(x, y)[0]:.1f},{P(x, y)[1]:.1f}" for x, y in pts)


SQ = [(0, 0), (1, 0), (1, 1), (0, 1)]


def image(m):
    (a, b), (c, d) = m
    return [(a * x + b * y, c * x + d * y) for x, y in SQ]


MATS = [
    ("1", None, ""),
    ("2", ((2, 1), (0, 1)), "A = (2 1; 0 1): stretch and shear, det A = 2"),
    ("3", ((0, -1), (1, 0)), "rotation 90° anticlockwise, det = 1"),
    ("4", ((0, 1), (1, 0)), "reflection in y = x, det = −1"),
    ("5", ((1, 2), (2, 4)), "singular, det = 0: the square collapses to a line"),
]


def _morph(step, m, label):
    if m is None:
        return g(text(600, 40, "unit square, area 1", 15, weight="700", fill=C["blue"]), only=step)
    img = image(m)
    return g(f'<polygon points="{poly(SQ)}" fill="#f08c00" fill-opacity=".35" stroke="#f08c00" stroke-width="3">'
             f'<animate attributeName="points" values="{poly(SQ)};{poly(img)};{poly(img)};{poly(SQ)}" keyTimes="0;0.4;0.8;1" dur="4s" repeatCount="indefinite"/></polygon>',
             text(600, 40, label, 14, weight="700", fill=C["orange"]), only=step)


GRID = "".join(line(*P(i, -4), *P(i, 4), "ink", 0.5 if i else 1.5, arrow=False, opacity=".35" if i else "1") for i in range(-4, 6)) + \
       "".join(line(*P(-4, j), *P(5.5, j), "ink", 0.5 if j else 1.5, arrow=False, opacity=".35" if j else "1") for j in range(-4, 5))
MAT = svg(820, 480,
    GRID,
    f'<polygon points="{poly(SQ)}" fill="#3b82f6" fill-opacity=".25" stroke="#3b82f6" stroke-width="2"/>',
    *[_morph(s, m, lab) for s, m, lab in MATS],
)
MAT_CAPS = [
    "The unit square has vertices (0,0), (1,0), (1,1), (0,1). The columns of a matrix are the images of (1,0) and (0,1).",
    "A = \\(\\begin{pmatrix}2&1\\\\0&1\\end{pmatrix}\\) sends (1,0) → (2,0) and (0,1) → (1,1). Area scale factor = |det A| = 2.",
    "\\(\\begin{pmatrix}0&-1\\\\1&0\\end{pmatrix}\\): rotation by 90° anticlockwise about O. Determinant 1: area and orientation preserved.",
    "\\(\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}\\): reflection in y = x. Determinant −1: area preserved, <b>orientation reversed</b> (the vertices now run clockwise).",
    "\\(\\begin{pmatrix}1&2\\\\2&4\\end{pmatrix}\\) has det 0: every point maps onto the line y = 2x, so it has no inverse.",
]

# ---------------------------------------------------------------- roots of unity
RC, RR = (260, 210), 150
ROOTS = svg(820, 420,
    line(60, RC[1], 470, RC[1], "ink", 1.5), line(RC[0], 400, RC[0], 20, "ink", 1.5), text(470, RC[1] + 16, "Re", 13), text(RC[0] + 16, 24, "Im", 13),
    f'<circle cx="{RC[0]}" cy="{RC[1]}" r="{RR}" fill="none" stroke="#6b7280" stroke-dasharray="4 4"/>',
    f'<polygon points="{" ".join(f"{RC[0] + RR * math.cos(2 * math.pi * k / 5):.1f},{RC[1] - RR * math.sin(2 * math.pi * k / 5):.1f}" for k in range(5))}" fill="#7c3aed" fill-opacity=".12" stroke="#7c3aed" stroke-width="2"/>',
    *[circle(RC[0] + RR * math.cos(2 * math.pi * k / 5), RC[1] - RR * math.sin(2 * math.pi * k / 5), 7, "purple", fo=1) for k in range(5)],
    *[text(RC[0] + (RR + 34) * math.cos(2 * math.pi * k / 5), RC[1] - (RR + 24) * math.sin(2 * math.pi * k / 5), (f"e^({2 * k}πi/5)" if k > 1 else "e^(2πi/5)") if k else "1", 13, weight="700") for k in range(5)],
    text(620, 120, "z⁵ = 1", 20, weight="700", fill=C["purple"]),
    text(620, 160, "5 roots, equally spaced", 13), text(620, 182, "on the unit circle,", 13), text(620, 204, "2π/5 apart; they form", 13),
    text(620, 226, "a regular pentagon", 13), text(620, 266, "sum of roots = 0", 14, weight="700", fill=C["green"]),
)

# ---------------------------------------------------------------- Kruskal
KN = {"A": (100, 110), "B": (330, 60), "C": (560, 110), "D": (120, 330), "E": (340, 340), "F": (570, 300)}
KE = [("C", "F", 2), ("B", "E", 3), ("A", "D", 4), ("A", "B", 5), ("E", "F", 5), ("B", "D", 6), ("B", "C", 7), ("C", "E", 8), ("D", "E", 9)]
ADD = {("C", "F"): 2, ("B", "E"): 3, ("A", "D"): 4, ("A", "B"): 5, ("E", "F"): 6}
REJ = {("B", "D"): 7, ("B", "C"): 8, ("C", "E"): 8, ("D", "E"): 8}


def _kedge(a, b, w):
    (x1, y1), (x2, y2) = KN[a], KN[b]
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    out = line(x1, y1, x2, y2, "ink", 2, arrow=False)
    if (a, b) in ADD:
        out += g(line(x1, y1, x2, y2, "green", 7, arrow=False, opacity=".7"), s=str(ADD[(a, b)]))
    if (a, b) in REJ:
        out += g(line(x1, y1, x2, y2, "red", 4, arrow=False, dash="6 5"), text(mx + 16, my - 14, "✗", 18, weight="700", fill=C["red"]), s=str(REJ[(a, b)]))
    return out + f'<rect x="{mx - 12}" y="{my - 11}" width="24" height="22" rx="5" fill="var(--card,#fff)"/>' + text(mx, my, str(w), 14, weight="700")


KR = svg(760, 400,
    *[_kedge(a, b, w) for a, b, w in KE],
    *[circle(x, y, 22, "blue", n, 16, fo=.15) for n, (x, y) in KN.items()],
    g(text(380, 390, "MST weight = 2 + 3 + 4 + 5 + 5 = 19", 16, weight="700", fill=C["green"]), s="8"),
)
KR_CAPS = [
    "Kruskal's algorithm: list the arcs in <b>ascending order of weight</b>: CF 2, BE 3, AD 4, AB 5, EF 5, BD 6, BC 7, CE 8, DE 9.",
    "Add the smallest arc, <b>CF (2)</b>.", "Add <b>BE (3)</b>: no cycle.", "Add <b>AD (4)</b>.",
    "Add <b>AB (5)</b>. (AB and EF tie; either order is fine, but state the order you used.)", "Add <b>EF (5)</b>. Now 5 arcs connect all 6 vertices.",
    "<b>Reject BD (6)</b>: B and D are already connected (B–A–D), so it would form a cycle.",
    "BC, CE and DE would also form cycles. The tree has n − 1 = 5 arcs: total weight <b>19</b>.",
]

# ---------------------------------------------------------------- polar cardioid
PC = (330, 200)
CARD = "M" + " L".join(f"{PC[0] + 60 * 2 * (1 + math.cos(t)) * math.cos(t):.1f},{PC[1] - 60 * 2 * (1 + math.cos(t)) * math.sin(t):.1f}" for t in [2 * math.pi * i / 200 for i in range(201)])
POL = svg(820, 400,
    line(60, PC[1], 640, PC[1], "ink", 1.5), text(640, PC[1] + 16, "initial line", 12, "end", cls="mu"),
    path(CARD, "blue", 3, fill="#3b82f6", fill_opacity=".12"),
    circle(*PC, 5, "ink", fo=1), text(PC[0] - 10, PC[1] + 18, "O (pole)", 12, "end"),
    line(PC[0], PC[1], PC[0] + 120 * (1 + math.cos(1)) * math.cos(1), PC[1] - 120 * (1 + math.cos(1)) * math.sin(1), "orange", 2.5),
    text(PC[0] + 70, PC[1] - 40, "r", 16, weight="700", fill=C["orange"]), text(PC[0] + 34, PC[1] - 10, "θ", 15, weight="700", fill=C["orange"]),
    text(700, 120, "r = 2(1 + cos θ)", 17, weight="700", fill=C["blue"]),
    text(700, 160, "area = ½∫ r² dθ", 15, weight="700"), text(700, 190, "= ½ × ∫ 4(1 + cos θ)² dθ, θ: 0 → 2π", 12),
    text(700, 220, "= 6π", 16, weight="700", fill=C["green"]),
)

DEEP = [
    dict(topic="matrices", title="Matrices as transformations, animated",
         intro="Treat every 2×2 matrix as a <b>picture</b>: its columns are the images of the unit vectors, and its determinant is the area scale factor.",
         blocks=[
             ("anim", "The unit square under four matrices", MAT, MAT_CAPS),
             ("steps", [
                 ("Find a matrix from a transformation", "Write down the images of (1, 0) and (0, 1) and put them in as columns."),
                 ("Combined transformations", "BA means <b>A first, then B</b> (the matrix nearest the vector acts first)."),
                 ("Invariant lines", "Solve \\(M\\binom{x}{mx+c} = \\binom{X}{mX+c}\\). Lines of invariant points (every point fixed) are different from invariant lines (each point maps to a point on the same line)."),
                 ("Inverse", "\\(A^{-1} = \\frac{1}{\\det A}\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}\\); \\((AB)^{-1} = B^{-1}A^{-1}\\)."),
             ]),
             ("model", "Find the invariant lines through the origin of \\(M = \\begin{pmatrix}3&1\\\\2&2\\end{pmatrix}\\).", 4, [
                 "Let y = mx: \\(\\begin{pmatrix}3&1\\\\2&2\\end{pmatrix}\\binom{x}{mx} = \\binom{(3+m)x}{(2+2m)x}\\).",
                 "Invariant if \\((2 + 2m)x = m(3 + m)x\\).",
                 "\\(m^2 + m - 2 = 0 \\Rightarrow (m + 2)(m - 1) = 0\\).",
                 "Invariant lines: y = x and y = −2x.",
             ]),
             ("pitfalls", ["Multiplying in the wrong order for a combined transformation.", "Saying a negative determinant means area decreases (it means orientation is reversed).", "Confusing invariant lines with lines of invariant points."]),
             ("check", [("A shape of area 5 is transformed by a matrix with determinant −3. What is the area of the image?", "15 (area scale factor |det| = 3; the minus sign means the image is reflected).")]),
         ]),
    dict(topic="de-moivre", title="Roots of unity and nth roots",
         intro="Every nth-root question becomes a picture: <b>n points equally spaced on a circle</b>. Draw it to check your answers.",
         blocks=[
             ("fig", ROOTS, "The fifth roots of unity form a regular pentagon on the unit circle."),
             ("steps", [
                 ("Write w in exponential form", "E.g. \\(z^3 = 8i = 8e^{i\\pi/2}\\)."),
                 ("Add multiples of 2π", "\\(z^3 = 8e^{i(\\pi/2 + 2k\\pi)}\\)."),
                 ("Take the nth root", "\\(z = 2e^{i(\\pi/6 + 2k\\pi/3)}\\), k = 0, 1, 2: arguments π/6, 5π/6, −π/2 (give in −π < θ ≤ π)."),
                 ("Check", "The roots have the same modulus and arguments 2π/3 apart: an equilateral triangle."),
             ]),
             ("model", "Use de Moivre's theorem to show that \\(\\cos 3\\theta = 4\\cos^3\\theta - 3\\cos\\theta\\).", 4, [
                 "\\(\\cos 3\\theta + i\\sin 3\\theta = (\\cos\\theta + i\\sin\\theta)^3\\).",
                 "Expand: \\(c^3 + 3ic^2s - 3cs^2 - is^3\\), where c = cos θ, s = sin θ.",
                 "Equate real parts: \\(\\cos 3\\theta = c^3 - 3cs^2\\).",
                 "\\(= c^3 - 3c(1 - c^2) = 4c^3 - 3c\\).",
             ]),
             ("pitfalls", ["Giving only the principal root.", "Leaving arguments outside the required range.", "Forgetting that the sum of the nth roots of unity is 0 (useful for 'show that' parts)."]),
         ]),
    dict(topic="d1-algorithms-graphs", title="Kruskal's algorithm, edge by edge",
         intro="Decision maths marks are for <b>showing the order</b> in which arcs are considered and <b>explicitly rejecting</b> those that form cycles.",
         blocks=[
             ("anim", "Finding a minimum spanning tree with Kruskal", KR, KR_CAPS),
             ("table", ["", "Kruskal", "Prim"], [
                 ["Starts from", "The arc list sorted by weight", "Any vertex"],
                 ["Each step", "Add the shortest arc that does not form a cycle", "Add the shortest arc joining a new vertex to the tree"],
                 ["Tree during the algorithm", "May be disconnected", "Always connected"],
                 ["Works from a matrix?", "Awkward", "Yes: the standard table method"],
             ]),
             ("tip", "Write the full sorted list first and tick or cross each arc as you go. A <b>correct tree with no visible order</b> usually loses the method marks."),
             ("check", [("Why must a spanning tree on n vertices have n − 1 arcs?", "It connects all n vertices with no cycles; each new arc adds exactly one new vertex after the first.")]),
         ]),
    dict(topic="induction", title="Proof by induction: the four-part frame",
         intro="Induction proofs are marked on the <b>structure</b>: basis, assumption, inductive step <b>showing the target form</b>, and a full conclusion.",
         blocks=[
             ("model", "Prove by induction that \\(\\sum_{r=1}^{n} r^2 = \\frac{1}{6}n(n+1)(2n+1)\\) for all \\(n \\in \\mathbb{Z}^+\\).", 6, [
                 "Basis: n = 1: LHS = 1, RHS = \\(\\frac16(1)(2)(3) = 1\\). True for n = 1.",
                 "Assume true for n = k: \\(\\sum_{r=1}^{k} r^2 = \\frac16k(k+1)(2k+1)\\).",
                 "Then \\(\\sum_{r=1}^{k+1} r^2 = \\frac16k(k+1)(2k+1) + (k+1)^2\\)",
                 "\\(= \\frac16(k+1)[k(2k+1) + 6(k+1)] = \\frac16(k+1)(2k^2 + 7k + 6)\\)",
                 "\\(= \\frac16(k+1)(k+2)(2k+3) = \\frac16(k+1)((k+1)+1)(2(k+1)+1)\\), the formula with n = k + 1.",
                 "If true for n = k then true for n = k + 1; true for n = 1, so true for all \\(n \\in \\mathbb{Z}^+\\) by mathematical induction.",
             ], "The last line must contain all three ideas: true for n = 1, the k → k + 1 implication, and 'for all positive integers n'."),
             ("model", "Prove by induction that \\(f(n) = 2^{2n} - 1\\) is divisible by 3 for all \\(n \\in \\mathbb{Z}^+\\).", 5, [
                 "n = 1: f(1) = 3, divisible by 3.",
                 "Assume f(k) = 3m for some integer m.",
                 "f(k + 1) − f(k) = \\(2^{2k+2} - 2^{2k} = 3 \\times 2^{2k}\\).",
                 "So f(k + 1) = 3m + 3 × 2²ᵏ = 3(m + 2²ᵏ), divisible by 3.",
                 "True for n = 1 and true for k ⇒ true for k + 1, so true for all positive integers n.",
             ]),
             ("pitfalls", ["Writing 'assume true for n = k' and then using n.", "Not showing the result in the required form for k + 1.", "A conclusion that omits 'for all positive integers'."]),
         ]),
    dict(topic="polar", title="Polar curves and areas",
         intro="Sketch first: knowing the shape tells you the limits and catches sign errors.",
         blocks=[
             ("fig", POL, "The cardioid r = 2(1 + cos θ): r is greatest (4) at θ = 0 and zero at θ = π."),
             ("steps", [
                 ("Area", "\\(A = \\frac12\\int_\\alpha^\\beta r^2\\,d\\theta\\). Use \\(\\cos^2\\theta = \\frac12(1 + \\cos 2\\theta)\\) to integrate."),
                 ("Worked", "\\(\\frac12\\int_0^{2\\pi} 4(1 + 2\\cos\\theta + \\cos^2\\theta)\\,d\\theta = 2\\left[\\theta + 2\\sin\\theta + \\frac{\\theta}{2} + \\frac{\\sin 2\\theta}{4}\\right]_0^{2\\pi} = 2(3\\pi) = 6\\pi\\)."),
                 ("Tangents", "Parallel to the initial line: \\(\\frac{d}{d\\theta}(r\\sin\\theta) = 0\\). Perpendicular: \\(\\frac{d}{d\\theta}(r\\cos\\theta) = 0\\)."),
             ]),
             ("pitfalls", ["Forgetting the ½.", "Integrating over a range where r < 0 (Edexcel takes r ≥ 0).", "Mixing up the conditions for parallel and perpendicular tangents."]),
         ]),
]
