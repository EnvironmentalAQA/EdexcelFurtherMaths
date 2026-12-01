"""Further option questions (2026-12-01) for the thinner papers: FS2 regression, D1 CPA, D2 allocation, FM2 dynamics."""
from gen.model import Q, P, T

QUESTIONS = [
    Q("FS2-19", "fs2-regression", title="Regression, residuals and correlation from data", parts=[
        P(r"The table shows six pairs of values. Given $\sum x=36$, $\sum y=76$, $\sum x^2=258$, $\sum y^2=1128$ and $\sum xy=539$, find $S_{xx}$, $S_{yy}$ and $S_{xy}$", 2,
          [r"M1: $S_{xx}=258-\frac{36^2}{6}$", r"A1: $S_{xx}=42$, $S_{yy}=165.3$, $S_{xy}=83$"], d=1,
          figs=[T(["x", "2", "4", "5", "7", "8", "10"], [["y", "5", "9", "10", "15", "16", "21"]])]),
        P(r"Find the equation of the regression line of $y$ on $x$", 2, [r"M1: $b=\frac{83}{42}$ and $a=\bar{y}-b\bar{x}$", r"A1: $y=0.810+1.98x$"], d=2),
        P(r"Find the residual for $x=5$ and the residual sum of squares.", 3, [r"M1: $10-(0.810+1.976 \times 5)$", r"A1: $-0.690$", r"B1: $S_{yy}-\frac{S_{xy}^2}{S_{xx}}=1.31$"], d=3),
        P(r"Calculate the product moment correlation coefficient and comment on the suitability of the linear model.", 2,
          [r"B1: $r=0.996$", r"B1: Very strong positive linear correlation and small residuals with no clear pattern, so the model is suitable"], d=2),
    ]),
    Q("FS2-20", "fs2-regression", title="Spearman's rank correlation, two-tailed", parts=[
        P(r"Eight students' marks in two tests are shown. Calculate Spearman's rank correlation coefficient.", 3,
          [r"M1: Ranks both sets", r"A1: $\sum d^2=8$", r"A1: $r_s=1-\frac{6(8)}{8(63)}=0.905$"], d=2,
          figs=[T(["Student", "A", "B", "C", "D", "E", "F", "G", "H"], [["Test 1", "72", "65", "80", "58", "90", "61", "77", "84"], ["Test 2", "68", "70", "75", "55", "88", "60", "64", "81"]])]),
        P(r"Test, at the 5% level, whether there is any correlation between the rankings.", 4,
          [r"B1: $\mathrm{H}_0: \rho=0$, $\mathrm{H}_1: \rho \neq 0$", r"B1: Two-tailed critical value $0.7381$", r"M1: Compares $0.905$ with it",
           r"A1: Reject $\mathrm{H}_0$: evidence of (positive) correlation between the rankings"], d=3),
        P(r"Give one reason why Spearman's coefficient may be preferred to the PMCC here.", 1, [r"B1: The data need not be bivariate normal (or the relationship need not be linear)"], d=2),
    ]),
    Q("D1-20", "d1-cpa-lp", title="Critical path and floats", calc=False, parts=[
        P(r"The table shows the activities of a project. Find the earliest and latest start time of each activity and the minimum completion time.", 4,
          [r"M1: Forward pass", r"A1: Earliest starts: $C$ 3, $D$ 5, $E$ 7, $F$ 11, $G$ 16, $H$ 11; completion 19", r"M1: Backward pass", r"A1: Latest starts: $A$ 2, $B$ 0, $C$ 7, $D$ 5, $E$ 14, $F$ 11, $G$ 16, $H$ 15"], d=2,
          figs=[T(["Activity", "A", "B", "C", "D", "E", "F", "G", "H"], [["Duration (days)", "3", "5", "4", "6", "2", "5", "3", "4"], ["Preceded by", "–", "–", "A", "A, B", "C", "C, D", "E, F", "D"]])]),
        P(r"State the critical activities and the total float on each non-critical activity.", 3, [r"B1: $B$, $D$, $F$, $G$", r"M1: Float = latest start − earliest start", r"A1: $A$ 2, $C$ 4, $E$ 7, $H$ 4"], d=2),
        P(r"Find a lower bound for the number of workers needed to complete the project in the minimum time.", 2, [r"M1: $\frac{32}{19}$", r"A1: 2"], d=2),
    ]),
    Q("D2-24", "d2-transport-allocation", title="A 4 × 4 allocation", calc=False, parts=[
        P(r"Four workers $A$–$D$ are to be assigned to four jobs 1–4, one each. The table gives the times (hours). Use the Hungarian algorithm to find the assignment that minimises the total time.", 7,
          [r"M1: Reduces rows", r"A1: Row minima 8, 7, 9, 8 subtracted", r"M1: Reduces columns", r"M1: Covers zeros with lines; augments if fewer than 4",
           r"A1: A matrix with four independent zeros", r"A1: $A$–4, $B$–3, $C$–1, $D$–2", r"A1: 32 hours"], d=3,
          figs=[T(["", "Job 1", "Job 2", "Job 3", "Job 4"], [["A", "14", "9", "12", "8"], ["B", "11", "10", "7", "13"], ["C", "9", "12", "11", "10"], ["D", "13", "8", "10", "12"]])]),
        P(r"Worker $B$ can no longer do job 3. Explain how to modify the table.", 1, [r"B1: Replace that entry with a very large number"], d=2),
    ]),
    Q("FM2-21", "fm2-dynamics", title="An inverse-square force", calc=False, parts=[
        P(r"A particle of mass 2 kg moves along the positive $x$-axis under a single force of magnitude $\frac{8}{x^2}$ N directed away from $O$. It starts from rest at $x=1$. Find $v^2$ in terms of $x$", 3,
          [r"M1: $2v\frac{dv}{dx}=\frac{8}{x^2}$", r"M1: Integrates and uses $v=0$ at $x=1$", r"A1: $v^2=8\left(1-\frac{1}{x}\right)$"], d=3),
        P(r"Find the speed when $x=2$, and the speed the particle approaches as $x$ becomes large.", 2, [r"B1: $2$ m s$^{-1}$", r"B1: $2\sqrt{2}$ m s$^{-1}$"], d=3),
        P(r"Find the work done by the force as the particle moves from $x=1$ to $x=4$, and check it against the gain in kinetic energy.", 2,
          [r"M1: $\int_1^4 \frac{8}{x^2} \, dx$", r"A1: $6$ J $=\frac{1}{2}(2)(6)$, consistent with $v^2=6$ at $x=4$"], d=3),
    ]),
]
