"""Revision notes and quick checks for Core Pure.  Quick checks are written with the correct option first;
build.py spreads the answer letters evenly."""
from gen.model import Note, M

NOTES = [
    Note("induction", [
        ("The structure of every induction proof", [
            r"<b>Basis</b>: show the statement is true for the first value (usually $n=1$), working out both sides.",
            r"<b>Assumption</b>: assume it is true for $n=k$.",
            r"<b>Inductive step</b>: use the assumption to show it is true for $n=k+1$ – end with the statement written in terms of $k+1$.",
            r"<b>Conclusion</b>: “If true for $n=k$ then true for $n=k+1$; as it is true for $n=1$, it is true for all positive integers $n$.” This sentence carries a mark.",
        ]),
        ("The four types", [
            r"<b>Sums</b>: add the $(k+1)$th term to the assumed sum and factorise – take out common factors before expanding.",
            r"<b>Divisibility</b>: consider $f(k+1)-f(k)$ (or $f(k+1)-af(k)$) and show it is a multiple of the divisor.",
            r"<b>Matrices</b>: write $\mathbf{M}^{k+1}=\mathbf{M}^k\mathbf{M}$ using the assumed form.",
            r"<b>Recurrences and inequalities</b>: substitute the assumed formula into the recurrence; for inequalities, chain inequalities carefully.",
        ]),
    ], keys=[(r"Sum step", r"$S_{k+1}=S_k+u_{k+1}$"), (r"Divisibility step", r"$f(k+1)=f(k)+[f(k+1)-f(k)]$"), (r"Matrix step", r"$\mathbf{M}^{k+1}=\mathbf{M}^k\mathbf{M}$")],
         examples=[(r"Prove that $4^n-1$ is divisible by 3 for all positive integers $n$.",
                    [r"$n=1$: $4-1=3$, divisible by 3.", r"Assume $4^k-1=3m$.", r"$4^{k+1}-1=4(4^k)-1=4(3m+1)-1=12m+3=3(4m+1)$.",
                     r"So true for $n=k+1$; true for $n=1$, so true for all positive integers $n$."])],
         mistakes=[r"Missing or vague conclusion – it is worth a mark on its own.", r"Writing the target expression and working backwards from it.", r"Not checking both sides in the basis."]),
    Note("complex", [
        ("Arithmetic", [
            r"$\mathrm{i}^2=-1$. Add and multiply as with brackets; divide by multiplying top and bottom by the conjugate of the denominator.",
            r"For $z=a+b\mathrm{i}$, $z^*=a-b\mathrm{i}$, $zz^*=a^2+b^2=|z|^2$.",
            r"Equate real and imaginary parts to solve equations such as $z+3z^*=12-6\mathrm{i}$.",
            r"Polynomials with <b>real</b> coefficients have non-real roots in conjugate pairs; a conjugate pair gives a real quadratic factor $z^2-2\mathrm{Re}(\alpha)z+|\alpha|^2$.",
        ]),
        ("Modulus, argument and loci", [
            r"$|z|=\sqrt{a^2+b^2}$; $\arg z$ is measured from the positive real axis, $-\pi<\arg z \leq \pi$ – draw the point to get the quadrant right.",
            r"$|zw|=|z||w|$, $\arg(zw)=\arg z+\arg w$; for division subtract arguments.",
            r"$|z-a|=r$: circle centre $a$ radius $r$. $|z-a|=|z-b|$: perpendicular bisector of $a$ and $b$. $\arg(z-a)=\theta$: half-line from $a$ (open end at $a$).",
        ]),
    ], keys=[(r"Conjugate", r"$zz^*=|z|^2$"), (r"Modulus–argument form", r"$z=r(\cos\theta+\mathrm{i}\sin\theta)$"), (r"Circle locus", r"$|z-a|=r$")],
         examples=[(r"Find the square roots of $5+12\mathrm{i}$.",
                    [r"$(a+b\mathrm{i})^2=5+12\mathrm{i}$: $a^2-b^2=5$, $2ab=12$.", r"$a^2-\frac{36}{a^2}=5$, so $a^4-5a^2-36=0$, $a^2=9$.", r"$\pm(3+2\mathrm{i})$."])],
         mistakes=[r"Wrong quadrant for the argument (use a sketch).", r"Including the end point of an $\arg$ half-line.", r"Forgetting the conjugate root when coefficients are real."]),
    Note("de-moivre", [
        ("De Moivre's theorem and exponential form", [
            r"$(\cos\theta+\mathrm{i}\sin\theta)^n=\cos n\theta+\mathrm{i}\sin n\theta$; in exponential form $(r\mathrm{e}^{\mathrm{i}\theta})^n=r^n\mathrm{e}^{\mathrm{i}n\theta}$.",
            r"Multiple angles: expand $(c+\mathrm{i}s)^n$ by the binomial theorem and equate real or imaginary parts.",
            r"Powers: with $z=\mathrm{e}^{\mathrm{i}\theta}$, $z^n+z^{-n}=2\cos n\theta$ and $z^n-z^{-n}=2\mathrm{i}\sin n\theta$; expand $\left(z+\frac{1}{z}\right)^n$ and pair terms.",
        ]),
        ("Roots", [
            r"To solve $z^n=w$: write $w=R\mathrm{e}^{\mathrm{i}\phi}$; then $z=R^{\frac{1}{n}}\mathrm{e}^{\mathrm{i}\frac{\phi+2k\pi}{n}}$ for $k=0, 1, \ldots, n-1$ (adjust into the required range).",
            r"The $n$ roots lie on a circle and form a regular $n$-gon; the $n$th roots of unity sum to 0.",
        ]),
    ], keys=[(r"De Moivre", r"$(\cos\theta+\mathrm{i}\sin\theta)^n=\cos n\theta+\mathrm{i}\sin n\theta$"), (r"Euler", r"$\mathrm{e}^{\mathrm{i}\theta}=\cos\theta+\mathrm{i}\sin\theta$"),
                (r"Cos from $z$", r"$2\cos n\theta=z^n+z^{-n}$")],
         examples=[(r"Solve $z^3=8\mathrm{i}$.", [r"$8\mathrm{i}=8\mathrm{e}^{\frac{\pi}{2}\mathrm{i}}$.", r"$z=2\mathrm{e}^{\mathrm{i}\left(\frac{\pi}{6}+\frac{2k\pi}{3}\right)}$.",
                                                  r"$2\mathrm{e}^{\frac{\pi}{6}\mathrm{i}}$, $2\mathrm{e}^{\frac{5\pi}{6}\mathrm{i}}$, $2\mathrm{e}^{-\frac{\pi}{2}\mathrm{i}}$."])],
         mistakes=[r"Giving only one root, or arguments outside the range asked for.", r"Dividing the modulus by $n$ instead of taking the $n$th root."]),
    Note("matrices", [
        ("Algebra", [
            r"Multiply rows by columns; matrix multiplication is not commutative ($\mathbf{AB} \neq \mathbf{BA}$ in general) but is associative.",
            r"$\det\begin{pmatrix}a & b \\ c & d\end{pmatrix}=ad-bc$; inverse $\frac{1}{ad-bc}\begin{pmatrix}d & -b \\ -c & a\end{pmatrix}$. Singular means $\det=0$.",
            r"3 × 3 inverse: matrix of minors → cofactors (sign pattern) → transpose → divide by the determinant. $(\mathbf{AB})^{-1}=\mathbf{B}^{-1}\mathbf{A}^{-1}$.",
        ]),
        ("Transformations", [
            r"The columns are the images of the unit vectors. $\mathbf{QR}$ means R first, then Q.",
            r"$|\det|$ is the area (volume) scale factor; a negative determinant reverses orientation.",
            r"Invariant point: $\mathbf{Mx}=\mathbf{x}$. Invariant line: every point maps to a point on the same line (not necessarily itself) – substitute $(x, mx+c)$.",
            r"Three planes: unique point if $\det \neq 0$; otherwise a sheaf (common line), a triangular prism, or parallel planes – check consistency.",
        ]),
    ], keys=[(r"2 × 2 determinant", r"$ad-bc$"), (r"Inverse of a product", r"$(\mathbf{AB})^{-1}=\mathbf{B}^{-1}\mathbf{A}^{-1}$"), (r"Area scale factor", r"$|\det \mathbf{M}|$")],
         mistakes=[r"Multiplying transformations in the wrong order.", r"Forgetting the sign pattern of cofactors.", r"Confusing a line of invariant points with an invariant line."]),
    Note("roots-polynomials", [
        ("Roots and coefficients", [
            r"Quadratic $az^2+bz+c$: $\alpha+\beta=-\frac{b}{a}$, $\alpha\beta=\frac{c}{a}$.",
            r"Cubic $az^3+bz^2+cz+d$: $\sum\alpha=-\frac{b}{a}$, $\sum\alpha\beta=\frac{c}{a}$, $\alpha\beta\gamma=-\frac{d}{a}$.",
            r"Quartic: $\sum\alpha=-\frac{b}{a}$, $\sum\alpha\beta=\frac{c}{a}$, $\sum\alpha\beta\gamma=-\frac{d}{a}$, $\alpha\beta\gamma\delta=\frac{e}{a}$.",
            r"$\sum\alpha^2=\left(\sum\alpha\right)^2-2\sum\alpha\beta$; $\sum\frac{1}{\alpha}=\frac{\sum\alpha\beta}{\alpha\beta\gamma}$.",
        ]),
        ("Transformed equations", [
            r"For roots $2\alpha-1$ etc., substitute $x=\frac{w+1}{2}$ into the original equation and clear fractions.",
            r"Alternatively find the new sum, pair-sum and product and build the equation $w^3-(\mathrm{sum})w^2+(\mathrm{pairs})w-(\mathrm{product})=0$.",
        ]),
    ], keys=[(r"Cubic", r"$\alpha\beta\gamma=-\frac{d}{a}$"), (r"Sum of squares", r"$\left(\sum\alpha\right)^2-2\sum\alpha\beta$")],
         mistakes=[r"Sign errors: the signs alternate, starting with $-\frac{b}{a}$.", r"Forgetting to divide by the leading coefficient."]),
    Note("series", [
        ("Standard results", [
            r"$\sum_{r=1}^n r=\frac{1}{2}n(n+1)$, $\sum r^2=\frac{1}{6}n(n+1)(2n+1)$, $\sum r^3=\frac{1}{4}n^2(n+1)^2$.",
            r"Sum from $r=a$ to $b$: $S(b)-S(a-1)$. Factorise early.",
        ]),
        ("Method of differences and Maclaurin series", [
            r"Write the term as $f(r)-f(r+k)$ (often via partial fractions); list the first and last few terms and see what is left.",
            r"$f(x)=f(0)+f'(0)x+\frac{f''(0)}{2!}x^2+\ldots$; know the series for $\mathrm{e}^x$, $\ln(1+x)$, $\sin x$, $\cos x$, $(1+x)^n$ and their ranges of validity.",
            r"Combine known series by substitution and multiplication; use them for limits and approximate integrals.",
        ]),
    ], keys=[(r"$\sum r^2$", r"$\frac{1}{6}n(n+1)(2n+1)$"), (r"$\ln(1+x)$", r"$x-\frac{x^2}{2}+\frac{x^3}{3}-\ldots$, $-1<x \leq 1$")],
         mistakes=[r"Using $S(b)-S(a)$ instead of $S(b)-S(a-1)$.", r"Missing a surviving term in a method of differences."]),
    Note("further-calculus", [
        ("Integration", [
            r"Improper integrals: replace the infinite limit (or the point where the integrand is undefined) by $t$ and take the limit.",
            r"Mean value of $f$ on $[a, b]$: $\frac{1}{b-a}\int_a^b f(x) \, dx$.",
            r"$\int \frac{1}{a^2+x^2} \, dx=\frac{1}{a}\arctan\frac{x}{a}$, $\int \frac{1}{\sqrt{a^2-x^2}} \, dx=\arcsin\frac{x}{a}$ – complete the square first if needed.",
        ]),
        ("Volumes of revolution", [
            r"About the $x$-axis: $\pi\int y^2 \, dx$; about the $y$-axis: $\pi\int x^2 \, dy$.",
            r"Parametric: $\pi\int y^2\frac{dx}{dt} \, dt$ with limits in $t$.",
        ]),
    ], keys=[(r"Volume", r"$\pi\int y^2 \, dx$"), (r"arctan integral", r"$\frac{1}{a}\arctan\frac{x}{a}$")],
         mistakes=[r"Forgetting $\pi$ or squaring the wrong variable.", r"Not showing the limiting process for an improper integral."]),
    Note("vectors-planes", [
        ("Lines and planes", [
            r"Line: $\mathbf{r}=\mathbf{a}+\lambda\mathbf{b}$. Plane: $\mathbf{r}.\mathbf{n}=\mathbf{a}.\mathbf{n}$ or $ax+by+cz=d$ with normal $\begin{pmatrix}a \\ b \\ c\end{pmatrix}$.",
            r"Angle between lines: $\cos\theta=\frac{|\mathbf{b}_1.\mathbf{b}_2|}{|\mathbf{b}_1||\mathbf{b}_2|}$; line and plane: $\sin\theta=\frac{|\mathbf{b}.\mathbf{n}|}{|\mathbf{b}||\mathbf{n}|}$; two planes: angle between normals.",
            r"Line meets plane: substitute the line into the plane's Cartesian equation.",
        ]),
        ("Distances", [
            r"Point $(x_1, y_1, z_1)$ to plane $ax+by+cz=d$: $\frac{|ax_1+by_1+cz_1-d|}{\sqrt{a^2+b^2+c^2}}$.",
            r"Skew lines: not parallel and do not meet – show the three component equations are inconsistent.",
        ]),
    ], keys=[(r"Point–plane distance", r"$\frac{|ax_1+by_1+cz_1-d|}{\sqrt{a^2+b^2+c^2}}$"), (r"Line–plane angle", r"$\sin\theta=\frac{|\mathbf{b}.\mathbf{n}|}{|\mathbf{b}||\mathbf{n}|}$")],
         mistakes=[r"Using $\cos$ instead of $\sin$ for the angle between a line and a plane.", r"Checking only two of three equations when testing for intersection."]),
    Note("polar", [
        ("Curves", [
            r"$x=r\cos\theta$, $y=r\sin\theta$, $r^2=x^2+y^2$. In this course $r \geq 0$.",
            r"Sketch by tabulating $r$ for key angles; $r=a(1+\cos\theta)$ is a cardioid, $r=a\cos\theta$ a circle.",
        ]),
        ("Area and tangents", [
            r"Area $=\frac{1}{2}\int_\alpha^\beta r^2 \, d\theta$; use double-angle identities for $\sin^2$ and $\cos^2$.",
            r"Tangent parallel to the initial line: $\frac{d}{d\theta}(r\sin\theta)=0$; perpendicular: $\frac{d}{d\theta}(r\cos\theta)=0$.",
        ]),
    ], keys=[(r"Area", r"$\frac{1}{2}\int r^2 \, d\theta$"), (r"Parallel tangent", r"$\frac{dy}{d\theta}=0$")],
         mistakes=[r"Forgetting the $\frac{1}{2}$.", r"Wrong limits: find intersections by solving the two equations."]),
    Note("hyperbolic", [
        ("Definitions", [
            r"$\sinh x=\frac{1}{2}(\mathrm{e}^x-\mathrm{e}^{-x})$, $\cosh x=\frac{1}{2}(\mathrm{e}^x+\mathrm{e}^{-x})$, $\tanh x=\frac{\sinh x}{\cosh x}$.",
            r"$\cosh^2 x-\sinh^2 x=1$; Osborn's rule: change $\cos$ to $\cosh$ and $\sin$ to $\sinh$, but change the sign of any product of two sinh terms.",
            r"$\mathrm{arsinh}\,x=\ln\left(x+\sqrt{x^2+1}\right)$, $\mathrm{arcosh}\,x=\ln\left(x+\sqrt{x^2-1}\right)$ ($x \geq 1$), $\mathrm{artanh}\,x=\frac{1}{2}\ln\frac{1+x}{1-x}$.",
        ]),
        ("Calculus", [
            r"$\frac{d}{dx}\sinh x=\cosh x$, $\frac{d}{dx}\cosh x=\sinh x$, $\frac{d}{dx}\tanh x=\mathrm{sech}^2 x$.",
            r"$\int \frac{1}{\sqrt{x^2+a^2}} \, dx=\mathrm{arsinh}\frac{x}{a}$, $\int \frac{1}{\sqrt{x^2-a^2}} \, dx=\mathrm{arcosh}\frac{x}{a}$.",
            r"Solve equations by writing in exponentials and forming a quadratic in $\mathrm{e}^x$.",
        ]),
    ], keys=[(r"Identity", r"$\cosh^2 x-\sinh^2 x=1$"), (r"arsinh", r"$\ln\left(x+\sqrt{x^2+1}\right)$")],
         mistakes=[r"Using $\cos^2+\sin^2=1$ by habit.", r"Not rejecting impossible values such as $\mathrm{e}^x<0$."]),
    Note("de-first-order", [
        ("Integrating factor", [
            r"Write in the form $\frac{dy}{dx}+P(x)y=Q(x)$ (divide through first if needed).",
            r"Integrating factor $I=\mathrm{e}^{\int P \, dx}$; then $\frac{d}{dx}(Iy)=IQ$, so $Iy=\int IQ \, dx$ – include the constant before dividing.",
        ]),
        ("Modelling", [
            r"Rate of change = rate in − rate out. For mixing problems, concentration = amount ÷ current volume.",
            r"Interpret the solution: long-term behaviour, when the model breaks down, whether it is realistic.",
        ]),
    ], keys=[(r"Integrating factor", r"$\mathrm{e}^{\int P(x) \, dx}$")],
         mistakes=[r"Not putting the equation in standard form before finding $P(x)$.", r"Adding the constant after dividing by $I$."]),
    Note("de-second-order", [
        ("Constant coefficients", [
            r"$a\ddot{y}+b\dot{y}+cy=f(x)$: auxiliary equation $am^2+bm+c=0$.",
            r"Distinct real roots: $A\mathrm{e}^{m_1x}+B\mathrm{e}^{m_2x}$; repeated: $(A+Bx)\mathrm{e}^{mx}$; complex $p \pm q\mathrm{i}$: $\mathrm{e}^{px}(A\cos qx+B\sin qx)$.",
            r"Particular integral: try the same form as $f(x)$ (polynomial, exponential, $\lambda\cos+\mu\sin$); multiply by $x$ if it is already in the CF.",
            r"General solution = CF + PI; use the conditions only after adding them.",
        ]),
        ("Applications", [
            r"SHM: $\ddot{x}=-\omega^2x$. Damped: complex roots with negative real part (light damping), repeated (critical), real negative (heavy).",
            r"Coupled equations: differentiate one, substitute the other to get a single second-order equation.",
        ]),
    ], keys=[(r"Complex roots", r"$\mathrm{e}^{px}(A\cos qx+B\sin qx)$"), (r"Repeated root", r"$(A+Bx)\mathrm{e}^{mx}$")],
         mistakes=[r"Applying initial conditions to the CF before adding the PI.", r"Choosing a PI that is already part of the CF."]),
]

MCQS = [
    M("Q-IND-1", "induction", r"In a proof by induction of a divisibility result, which expression is usually considered?", [r"$f(k+1)-f(k)$", r"$f(k)-f(1)$", r"$f(k+1)+f(1)$", r"$f(2k)$"], "A", 1,
      r"Showing $f(k+1)-f(k)$ is a multiple lets you conclude about $f(k+1)$."),
    M("Q-IND-2", "induction", r"Which step is <b>not</b> part of a proof by induction?", [r"Checking $n=2$ and $n=3$ only", r"Showing true for $n=1$", r"Assuming true for $n=k$", r"Writing a conclusion"], "A", 1,
      r"Checking examples proves nothing in general."),
    M("Q-IND-3", "induction", r"$\mathbf{M}^{k+1}$ is best written as", [r"$\mathbf{M}^k\mathbf{M}$", r"$\mathbf{M}^k+\mathbf{M}$", r"$(k+1)\mathbf{M}$", r"$\mathbf{M}^k\mathbf{M}^{-1}$"], "A", 1, r"Index law for matrices."),
    M("Q-CPX-1", "complex", r"$\frac{1}{\mathrm{i}}=$", [r"$-\mathrm{i}$", r"$\mathrm{i}$", r"$1$", r"$-1$"], "A", 1, r"Multiply top and bottom by $\mathrm{i}$."),
    M("Q-CPX-2", "complex", r"The argument of $-1-\mathrm{i}$ is", [r"$-\frac{3\pi}{4}$", r"$\frac{\pi}{4}$", r"$\frac{3\pi}{4}$", r"$-\frac{\pi}{4}$"], "A", 2, r"Third quadrant."),
    M("Q-CPX-3", "complex", r"The locus $|z-2|=|z+2\mathrm{i}|$ is", [r"a straight line", r"a circle", r"a half-line", r"a single point"], "A", 2, r"Perpendicular bisector of $2$ and $-2\mathrm{i}$."),
    M("Q-DMV-1", "de-moivre", r"$(\cos\frac{\pi}{6}+\mathrm{i}\sin\frac{\pi}{6})^6=$", [r"$-1$", r"$1$", r"$\mathrm{i}$", r"$6$"], "A", 1, r"$\cos\pi+\mathrm{i}\sin\pi$."),
    M("Q-DMV-2", "de-moivre", r"How many distinct solutions has $z^5=1$?", [r"5", r"1", r"2", r"10"], "A", 1, r"An equation $z^n=w$ ($w \neq 0$) has $n$ roots."),
    M("Q-DMV-3", "de-moivre", r"With $z=\mathrm{e}^{\mathrm{i}\theta}$, $z^3-z^{-3}=$", [r"$2\mathrm{i}\sin 3\theta$", r"$2\cos 3\theta$", r"$2\sin 3\theta$", r"$2\mathrm{i}\cos 3\theta$"], "A", 2, r"$\mathrm{e}^{3\mathrm{i}\theta}-\mathrm{e}^{-3\mathrm{i}\theta}$."),
    M("Q-MAT-1", "matrices", r"$\det\begin{pmatrix}3 & 2 \\ 4 & 1\end{pmatrix}=$", [r"$-5$", r"$5$", r"$11$", r"$-11$"], "A", 1, r"$3-8$."),
    M("Q-MAT-2", "matrices", r"A transformation has determinant $-3$. It", [r"triples areas and reverses orientation", r"divides areas by 3", r"is a rotation", r"has no inverse"], "A", 2, r"$|\det|$ is the scale factor; negative reverses."),
    M("Q-MAT-3", "matrices", r"$(\mathbf{AB})^{-1}=$", [r"$\mathbf{B}^{-1}\mathbf{A}^{-1}$", r"$\mathbf{A}^{-1}\mathbf{B}^{-1}$", r"$\mathbf{BA}$", r"$\mathbf{A}^{-1}\mathbf{B}$"], "A", 1, r"Reverse the order."),
    M("Q-ROO-1", "roots-polynomials", r"The roots of $2x^3+5x^2-x+4=0$ have product", [r"$-2$", r"$2$", r"$4$", r"$-\frac{1}{2}$"], "A", 1, r"$-\frac{d}{a}=-\frac{4}{2}$."),
    M("Q-ROO-2", "roots-polynomials", r"If $\alpha+\beta+\gamma=3$ and $\alpha\beta+\beta\gamma+\gamma\alpha=4$ then $\alpha^2+\beta^2+\gamma^2=$", [r"$1$", r"$17$", r"$9$", r"$-1$"], "A", 2, r"$9-8$."),
    M("Q-ROO-3", "roots-polynomials", r"To get an equation with roots $3\alpha$, $3\beta$, $3\gamma$, substitute", [r"$x=\frac{w}{3}$", r"$x=3w$", r"$x=w+3$", r"$x=w-3$"], "A", 2, r"$w=3x$."),
    M("Q-SER-1", "series", r"$\sum_{r=1}^{10} r^3=$", [r"$3025$", r"$385$", r"$55$", r"$1000$"], "A", 1, r"$\frac{1}{4}(100)(121)$."),
    M("Q-SER-2", "series", r"The Maclaurin series of $\mathrm{e}^{2x}$ begins", [r"$1+2x+2x^2$", r"$1+2x+x^2$", r"$2+2x+x^2$", r"$1+x+\frac{x^2}{2}$"], "A", 1, r"$1+(2x)+\frac{(2x)^2}{2}$."),
    M("Q-SER-3", "series", r"$\sum_{r=5}^{n} f(r)=$", [r"$S(n)-S(4)$", r"$S(n)-S(5)$", r"$S(n)-S(6)$", r"$S(n-4)$"], "A", 2, r"Remove the first four terms."),
    M("Q-FCA-1", "further-calculus", r"$\int \frac{1}{9+x^2} \, dx=$", [r"$\frac{1}{3}\arctan\frac{x}{3}+c$", r"$\arctan\frac{x}{3}+c$", r"$\frac{1}{9}\arctan x+c$", r"$\arcsin\frac{x}{3}+c$"], "A", 1, r"Standard result with $a=3$."),
    M("Q-FCA-2", "further-calculus", r"The mean value of $x^2$ on $[0, 3]$ is", [r"$3$", r"$9$", r"$1$", r"$4.5$"], "A", 2, r"$\frac{1}{3}\int_0^3 x^2 \, dx=3$."),
    M("Q-FCA-3", "further-calculus", r"The volume formed by rotating $y=f(x)$ about the $x$-axis is", [r"$\pi\int y^2 \, dx$", r"$2\pi\int y \, dx$", r"$\pi\int x^2 \, dy$", r"$\int \pi y \, dx$"], "A", 1, r"Sum of discs."),
    M("Q-VEC-1", "vectors-planes", r"A normal to the plane $2x-y+3z=7$ is", [r"$\begin{pmatrix}2 \\ -1 \\ 3\end{pmatrix}$", r"$\begin{pmatrix}2 \\ 1 \\ 3\end{pmatrix}$", r"$\begin{pmatrix}7 \\ 0 \\ 0\end{pmatrix}$", r"$\begin{pmatrix}1 \\ 2 \\ 0\end{pmatrix}$"], "A", 1, r"Coefficients of $x$, $y$, $z$."),
    M("Q-VEC-2", "vectors-planes", r"The distance from the origin to $x+2y+2z=9$ is", [r"$3$", r"$9$", r"$1$", r"$\frac{9}{5}$"], "A", 1, r"$\frac{9}{\sqrt{1+4+4}}$."),
    M("Q-VEC-3", "vectors-planes", r"Two lines in 3D that are not parallel and do not meet are", [r"skew", r"perpendicular", r"coincident", r"coplanar"], "A", 1, r"Definition."),
    M("Q-POL-1", "polar", r"The area enclosed by a polar curve is", [r"$\frac{1}{2}\int r^2 \, d\theta$", r"$\int r \, d\theta$", r"$\pi\int r^2 \, d\theta$", r"$\int r^2 \, d\theta$"], "A", 1, r"Sector area $\frac{1}{2}r^2\delta\theta$."),
    M("Q-POL-2", "polar", r"$r=4\cos\theta$ is", [r"a circle of radius 2", r"a circle of radius 4", r"a cardioid", r"a spiral"], "A", 2, r"$x^2+y^2=4x$."),
    M("Q-POL-3", "polar", r"Tangents parallel to the initial line occur where", [r"$\frac{d}{d\theta}(r\sin\theta)=0$", r"$\frac{dr}{d\theta}=0$", r"$\frac{d}{d\theta}(r\cos\theta)=0$", r"$r=0$"], "A", 2, r"$y$ is stationary."),
    M("Q-HYP-1", "hyperbolic", r"$\cosh 0=$", [r"$1$", r"$0$", r"$\mathrm{e}$", r"undefined"], "A", 1, r"$\frac{1}{2}(1+1)$."),
    M("Q-HYP-2", "hyperbolic", r"$\frac{d}{dx}(\cosh x)=$", [r"$\sinh x$", r"$-\sinh x$", r"$\cosh x$", r"$\mathrm{sech}^2 x$"], "A", 1, r"No sign change, unlike $\cos$."),
    M("Q-HYP-3", "hyperbolic", r"$\int \frac{1}{\sqrt{x^2+16}} \, dx=$", [r"$\mathrm{arsinh}\frac{x}{4}+c$", r"$\mathrm{arcosh}\frac{x}{4}+c$", r"$\frac{1}{4}\arctan\frac{x}{4}+c$", r"$\arcsin\frac{x}{4}+c$"], "A", 2, r"Standard result."),
    M("Q-DEF-1", "de-first-order", r"The integrating factor for $\frac{dy}{dx}+\frac{3}{x}y=x$ ($x>0$) is", [r"$x^3$", r"$\mathrm{e}^{3x}$", r"$3\ln x$", r"$\frac{1}{x^3}$"], "A", 1, r"$\mathrm{e}^{3\ln x}$."),
    M("Q-DEF-2", "de-first-order", r"For $\frac{dy}{dx}-2y=\mathrm{e}^x$ the integrating factor is", [r"$\mathrm{e}^{-2x}$", r"$\mathrm{e}^{2x}$", r"$\mathrm{e}^x$", r"$-2x$"], "A", 2, r"$P=-2$."),
    M("Q-DEF-3", "de-first-order", r"After multiplying by the integrating factor $I$, the left side becomes", [r"$\frac{d}{dx}(Iy)$", r"$I\frac{dy}{dx}$", r"$\frac{dI}{dx}y$", r"$Iy^2$"], "A", 1, r"Product rule in reverse."),
    M("Q-DES-1", "de-second-order", r"The complementary function of $\ddot{y}+9y=0$ is", [r"$A\cos 3x+B\sin 3x$", r"$A\mathrm{e}^{3x}+B\mathrm{e}^{-3x}$", r"$(A+Bx)\mathrm{e}^{3x}$", r"$A\cos 9x+B\sin 9x$"], "A", 1, r"$m=\pm 3\mathrm{i}$."),
    M("Q-DES-2", "de-second-order", r"$\ddot{y}-4\dot{y}+4y=0$ has auxiliary roots", [r"$2$ (repeated)", r"$\pm 2$", r"$2 \pm \mathrm{i}$", r"$4$ and $1$"], "A", 1, r"$(m-2)^2=0$."),
    M("Q-DES-3", "de-second-order", r"For $\ddot{y}-y=\mathrm{e}^x$, the PI should be tried as", [r"$kx\mathrm{e}^x$", r"$k\mathrm{e}^x$", r"$kx^2\mathrm{e}^x$", r"$k$"], "A", 3, r"$\mathrm{e}^x$ is already in the CF."),
]

FORMULAE = [
    ("In the formulae booklet", "Given to you in <i>Mathematical Formulae and Statistical Tables</i> for Further Mathematics – know where to find them.", [
        (r"Summations", r"$\sum r^2=\frac{1}{6}n(n+1)(2n+1)$, $\sum r^3=\frac{1}{4}n^2(n+1)^2$", "Core Pure"),
        (r"Maclaurin series", r"$\mathrm{e}^x$, $\ln(1+x)$, $\sin x$, $\cos x$, $(1+x)^n$ with ranges of validity", "Core Pure"),
        (r"Complex numbers", r"$\left\{r(\cos\theta+\mathrm{i}\sin\theta)\right\}^n=r^n(\cos n\theta+\mathrm{i}\sin n\theta)$; roots of $z^n=1$", "Core Pure"),
        (r"Polar area", r"$\frac{1}{2}\int r^2 \, d\theta$", "Core Pure"),
        (r"Matrix transformations", r"Rotation through $\theta$ about $O$; reflection in $y=(\tan\theta)x$", "Core Pure"),
        (r"Hyperbolic functions", r"$\mathrm{arsinh}$, $\mathrm{arcosh}$, $\mathrm{artanh}$ in log form; $\cosh^2 x-\sinh^2 x=1$", "Core Pure"),
        (r"Integrals", r"$\int \frac{1}{a^2+x^2}$, $\int \frac{1}{\sqrt{a^2-x^2}}$, $\int \frac{1}{\sqrt{x^2 \pm a^2}}$", "Core Pure"),
        (r"Vectors", r"Distance from a point to a plane; vector product and scalar triple product (Further Pure 1)", "Core Pure / FP1"),
        (r"Conics", r"Standard forms, parametric forms, eccentricity, foci and directrices", "FP1"),
        (r"Arc length and surface area", r"Cartesian, parametric and polar forms", "FP2"),
        (r"Distributions", r"Poisson, geometric, negative binomial mean and variance; pgfs", "FS1"),
        (r"Statistical tables", r"Poisson cumulative, $\chi^2$, PMCC and Spearman critical values, $t$ and $F$ tables", "FS1 / FS2"),
        (r"Mechanics", r"Centres of mass of standard shapes (semicircle $\frac{4r}{3\pi}$, hemisphere $\frac{3r}{8}$, cone $\frac{h}{4}$)", "FM2"),
        (r"Circular motion", r"$v=r\omega$; $a=r\omega^2=\frac{v^2}{r}$ towards the centre", "FM2"),
    ]),
    ("Learn these", "Not in the booklet: you must know them.", [
        (r"Roots of polynomials", r"$\sum\alpha=-\frac{b}{a}$, $\sum\alpha\beta=\frac{c}{a}$, $\alpha\beta\gamma=-\frac{d}{a}$", "Core Pure"),
        (r"Volume of revolution", r"$\pi\int y^2 \, dx$, $\pi\int x^2 \, dy$", "Core Pure"),
        (r"Integrating factor", r"$\mathrm{e}^{\int P \, dx}$", "Core Pure"),
        (r"Second-order DEs", r"CF forms for real, repeated and complex roots", "Core Pure"),
        (r"Matrices", r"$2 \times 2$ inverse; $|\det|$ is the scale factor", "Core Pure"),
        (r"t-formulae", r"$\sin x=\frac{2t}{1+t^2}$, $\cos x=\frac{1-t^2}{1+t^2}$", "FP1"),
        (r"Numerical methods", r"Simpson's rule; Euler and midpoint formulae", "FP1"),
        (r"Restitution", r"Speed of separation $=e \times$ speed of approach", "FM1"),
        (r"Elastic strings", r"$T=\frac{\lambda x}{l}$, EPE $=\frac{\lambda x^2}{2l}$", "FM1"),
        (r"Expectation algebra", r"$\mathrm{E}(aX+b)=a\mathrm{E}(X)+b$, $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$", "FS1"),
    ]),
]
