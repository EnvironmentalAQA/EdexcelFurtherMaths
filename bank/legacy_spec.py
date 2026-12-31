"""Old-specification papers that still test the current 9FM0 content.

The legacy Edexcel GCE Further Mathematics (examined to 2018) was built from modular papers.  The ones taken here
are FP1-FP3 (now mostly Core Pure, plus the FP1/FP2 options), S2 and S3 (Poisson, continuous distributions,
chi-squared, estimation: now Further Statistics), M1-M3 (momentum, work-energy, collisions, circular motion,
centres of mass: now Further Mechanics) and D1-D2.  Each question is matched to the 9FM0 topics and kept only if
most of its marks fit them; content 9FM0 does not have (simple harmonic motion, dimensional analysis, matchings,
the A level Mathematics parts of the applied papers) is left out.
"""
BOARD = "Edexcel"
SPEC = "9FM0"
OLD_SPEC = "Edexcel GCE Further Mathematics (modular, to 2018)"
LAYOUT = "edexcel"
MS_TABLE = True         # mark schemes are "Question number | Scheme | Marks" tables after pages of general guidance
SOURCES = [("pmtdir", f"a-level-maths-papers/{u.lower()}-edexcel", [(rf"/A-level/{u}/Papers-Edexcel/", u)])
           for u in ("FP1", "FP2", "FP3", "S2", "S3", "M1", "M2", "M3", "D1", "D2")]
UNITS = {
    "FP1": "Further Pure Mathematics FP1", "FP2": "Further Pure Mathematics FP2", "FP3": "Further Pure Mathematics FP3",
    "S2": "Statistics S2", "S3": "Statistics S3", "M1": "Mechanics M1", "M2": "Mechanics M2", "M3": "Mechanics M3",
    "D1": "Decision Mathematics D1", "D2": "Decision Mathematics D2",
}
OFFSPEC = [
    r"dimensions? of|dimensional analysis",
    r"alternating path|maximal matching|complete matching|matching improvement",
]
EXPECT_TOTAL = 75

# Each old unit maps onto known 9FM0 topic families; a question is only matched within its unit's families
_PURE = ["induction", "complex", "de-moivre", "matrices", "roots-polynomials", "series", "further-calculus", "vectors-planes", "polar", "hyperbolic", "de-", "fp1-", "fp2-"]
UNIT_TOPICS = {"FP1": _PURE, "FP2": _PURE, "FP3": _PURE, "S2": ["fs1-", "fs2-"], "S3": ["fs1-", "fs2-"],
               "M1": ["fm1-"], "M2": ["fm1-", "fm2-"], "M3": ["fm1-", "fm2-", "de-second-order"], "D1": ["d1-"], "D2": ["d2-", "d1-route"]}
REPLACE_KW = {"fp2-calculus-recurrence": [(r"reduction formula|(?-i:\bI ?_?n\b) ?=", 7), (r"arc length|length of the (curve|arc)|surface area", 7),
                                          (r"recurrence relation|u\s*n\s*\+\s*[12]", 6)]}
# The 9FM0 mechanics keywords lean on each option paper's context; the old M1/M2 papers also hold A level Maths mechanics
# (kinematics, statics, projectiles, moments), so only the strong further-mechanics terms count there
REPLACE_KW.update({
    "fm1-momentum": [("impulse", 6), ("momentum", 5), (r"\bN\s*s\b", 3), ("collid|collision", 2)],
    "fm1-work-energy": [("work[- ]energy principle", 7), (r"\bpower\b|\bkW\b|rate of working|driving force", 4), ("elastic string|elastic spring|modulus of elasticity|natural length", 7),
                        ("elastic (potential )?energy", 6), ("work done", 3), ("kinetic energy|potential energy", 2)],
    "fm1-collisions": [(r"coefficient of restitution|\be\b\s*[=,]", 7), ("restitution", 6), ("rebounds?|bounce", 3), ("oblique|smooth (vertical )?wall", 4),
                       ("loss of kinetic energy|kinetic energy lost", 4)],
    "fm2-circular": [("circular motion|moves? (with constant speed )?in a (horizontal |vertical )?circle|describes a (horizontal )?circle", 6),
                     ("angular speed|angular velocity", 5), ("conical pendulum|banked", 7), ("vertical circle|complete (the|a) circle|leaves the (surface|sphere)", 7)],
    "fm2-centres-mass": [("centre of mass", 8), ("lamina", 6), ("framework", 6), ("hangs freely|freely suspended|suspended from", 3), ("topple|tilt", 5)],
    "fm2-dynamics": [(r"v\s*d\s*v\s*/?\s*d\s*x", 7), ("simple harmonic", 6), ("variable force|force of magnitude [^.]{0,30}(x|t|v)\b", 5),
                     ("resistance [^.]{0,40}proportional", 5)],
})
KW_ONLY = {"M1", "M2", "S2"}   # A level Maths mechanics/statistics share their wording with FM1/FS1
