"""Core Pure: roots of polynomials, series and Maclaurin series, further calculus, vectors (lines and planes)."""
from gen.model import Q, P

QUESTIONS = [
    # ------------------------------------------------------------------ roots of polynomials
    Q("ROO-01", "roots-polynomials", title="Symmetric functions of the roots of a cubic", calc=False, parts=[
        P(r"The roots of $2x^3-3x^2+4x-5=0$ are $\alpha$, $\beta$ and $\gamma$. Write down the values of $\alpha+\beta+\gamma$, $\alpha\beta+\beta\gamma+\gamma\alpha$ and $\alpha\beta\gamma$", 2,
          [r"B1: $\alpha+\beta+\gamma=\frac{3}{2}$", r"B1: $\alpha\beta+\beta\gamma+\gamma\alpha=2$ and $\alpha\beta\gamma=\frac{5}{2}$"], d=1),
        P(r"Find the value of $\alpha^2+\beta^2+\gamma^2$", 2, [r"M1: $(\alpha+\beta+\gamma)^2-2(\alpha\beta+\beta\gamma+\gamma\alpha)$", r"A1: $-\frac{7}{4}$"], d=2),
        P(r"Explain what your answer to (b) tells you about the roots.", 1, [r"B1: The sum of squares is negative, so the roots cannot all be real"], d=3),
        P(r"Find the value of $\dfrac{1}{\alpha}+\dfrac{1}{\beta}+\dfrac{1}{\gamma}$", 2, [r"M1: $\frac{\alpha\beta+\beta\gamma+\gamma\alpha}{\alpha\beta\gamma}$", r"A1: $\frac{4}{5}$"], d=2),
    ]),
    Q("ROO-02", "roots-polynomials", title="A linear transformation of the roots", calc=False, parts=[
        P(r"The roots of $x^3+3x^2-2x+7=0$ are $\alpha$, $\beta$ and $\gamma$. Find a cubic equation, with integer coefficients, whose roots are $(2\alpha-1)$, $(2\beta-1)$ and $(2\gamma-1)$", 4,
          [r"M1: Substitutes $x=\frac{w+1}{2}$ (or uses the sums of products of the new roots)", r"M1: Expands and clears fractions",
           r"A1: Two of the coefficients correct", r"A1: $w^3+9w^2+7w+55=0$"], d=3),
        P(r"Hence write down the value of $(2\alpha-1)(2\beta-1)(2\gamma-1)$", 1, [r"B1ft: $-55$"], d=2),
    ]),
    Q("ROO-03", "roots-polynomials", title="A quartic from two complex roots", also=["complex"], calc=False, parts=[
        P(r"$f(x)=x^4+px^3+qx^2+rx+s$, where $p$, $q$, $r$ and $s$ are real. Two roots of $f(x)=0$ are $1+2\mathrm{i}$ and $3-\mathrm{i}$. Write down the other two roots.", 1,
          [r"B1: $1-2\mathrm{i}$ and $3+\mathrm{i}$"], d=1),
        P(r"Find the values of $p$, $q$, $r$ and $s$", 4,
          [r"M1: One quadratic factor: $x^2-2x+5$", r"M1: The other: $x^2-6x+10$", r"M1: Multiplies the factors", r"A1: $p=-8$, $q=27$, $r=-50$, $s=50$"], d=3),
    ]),
    # ------------------------------------------------------------------ series
    Q("SER-01", "series", title="Standard results", calc=False, parts=[
        P(r"Show that $\displaystyle\sum_{r=1}^{n} r(r+2)=\frac{1}{6}n(n+1)(2n+7)$", 3,
          [r"M1: Uses $\sum r^2=\frac{1}{6}n(n+1)(2n+1)$ and $\sum r=\frac{1}{2}n(n+1)$", r"M1: Takes out $\frac{1}{6}n(n+1)$", r"A1*: $\frac{1}{6}n(n+1)(2n+7)$"], d=2),
        P(r"Hence find the value of $\displaystyle\sum_{r=10}^{20} r(r+2)$", 2, [r"M1: $S(20)-S(9)$", r"A1: $3290-375=2915$"], d=2),
    ]),
    Q("SER-02", "series", title="Method of differences", calc=False, parts=[
        P(r"Express $\dfrac{2}{(r+1)(r+3)}$ in partial fractions.", 1, [r"B1: $\frac{1}{r+1}-\frac{1}{r+3}$"], d=1),
        P(r"Hence show that $\displaystyle\sum_{r=1}^{n} \frac{2}{(r+1)(r+3)}=\frac{n(5n+13)}{6(n+2)(n+3)}$", 4,
          [r"M1: Writes out terms at the start and end to show cancelling", r"M1: Identifies the four terms that remain", r"A1: $\frac{1}{2}+\frac{1}{3}-\frac{1}{n+2}-\frac{1}{n+3}$",
           r"A1*: Single fraction, correctly simplified"], d=3),
        P(r"Find the limit of the sum as $n \to \infty$", 1, [r"B1: $\frac{5}{6}$"], d=2),
    ]),
    Q("SER-03", "series", title="A Maclaurin series", parts=[
        P(r"Show that the Maclaurin series of $\ln(\cos x)$, up to and including the term in $x^4$, is $-\frac{1}{2}x^2-\frac{1}{12}x^4$", 4,
          [r"M1: $f'(x)=-\tan x$", r"M1: Finds $f''$, $f'''$ and $f''''$, e.g. $f''=-\sec^2 x$, $f'''=-2\sec^2 x\tan x$", r"A1: $f''(0)=-1$, $f'''(0)=0$, $f''''(0)=-2$",
           r"A1*: Uses $\frac{f^{(n)}(0)}{n!}x^n$ to obtain the series"], d=3),
        P(r"Use the series to estimate $\displaystyle\int_0^{0.2} \ln(\cos x) \, dx$, to 3 significant figures.", 2, [r"M1: Integrates the series: $-\frac{x^3}{6}-\frac{x^5}{60}$", r"A1: $-0.00134$"], d=3),
        P(r"Write down the limit of $\dfrac{\ln(\cos x)}{x^2}$ as $x \to 0$", 1, [r"B1: $-\frac{1}{2}$"], d=3),
    ]),
    # ------------------------------------------------------------------ further calculus
    Q("FCA-01", "further-calculus", title="Volume of revolution by parts", parts=[
        P(r"The region $R$ is bounded by the curve $y=x\mathrm{e}^{\frac{1}{2}x}$, the $x$-axis and the line $x=1$. $R$ is rotated through $2\pi$ radians about the $x$-axis. "
          r"Show that the volume of the solid formed is $\pi(\mathrm{e}-2)$", 5,
          [r"M1: Volume $=\pi\int_0^1 x^2\mathrm{e}^x \, dx$", r"M1: Integration by parts twice", r"A1: $(x^2-2x+2)\mathrm{e}^x$",
           r"dM1: Applies the limits 0 and 1", r"A1*: $\pi(\mathrm{e}-2)$"], d=3),
    ]),
    Q("FCA-02", "further-calculus", title="An improper integral", calc=False, parts=[
        P(r"Explain why $\displaystyle\int_1^{\infty} \frac{1}{x(x+2)} \, dx$ is an improper integral.", 1, [r"B1: The upper limit is infinite"], d=1),
        P(r"Show that $\displaystyle\int_1^{\infty} \frac{1}{x(x+2)} \, dx=\frac{1}{2}\ln 3$", 4,
          [r"M1: $\frac{1}{2}\left(\frac{1}{x}-\frac{1}{x+2}\right)$", r"M1: $\frac{1}{2}\ln\left(\frac{x}{x+2}\right)$ evaluated from 1 to $t$",
           r"M1: Considers $t \to \infty$: $\ln\frac{t}{t+2} \to 0$", r"A1*: $\frac{1}{2}\ln 3$"], d=3),
    ]),
    Q("FCA-03", "further-calculus", title="Inverse trigonometric integrals", calc=False, parts=[
        P(r"Show that $\displaystyle\int_0^1 \frac{1}{\sqrt{4-x^2}} \, dx=\frac{\pi}{6}$", 2, [r"M1: $\arcsin\left(\frac{x}{2}\right)$", r"A1*: $\frac{\pi}{6}$"], d=2),
        P(r"Hence write down the mean value of $\dfrac{1}{\sqrt{4-x^2}}$ over the interval $[0, 1]$", 1, [r"B1ft: $\frac{\pi}{6}$"], d=2),
        P(r"Find the exact value of $\displaystyle\int_0^2 \frac{1}{4+x^2} \, dx$", 2, [r"M1: $\frac{1}{2}\arctan\left(\frac{x}{2}\right)$", r"A1: $\frac{\pi}{8}$"], d=2),
        P(r"By completing the square, find the exact value of $\displaystyle\int_{-2}^{1} \frac{1}{x^2+4x+13} \, dx$", 3,
          [r"M1: $(x+2)^2+9$", r"A1: $\frac{1}{3}\arctan\left(\frac{x+2}{3}\right)$", r"A1: $\frac{\pi}{12}$"], d=3),
    ]),
    Q("FCA-04", "further-calculus", title="Volumes about the y-axis and from parametric curves", calc=False, parts=[
        P(r"The region bounded by the curve $y=x^2+1$, the $y$-axis and the lines $y=1$ and $y=5$ is rotated through $2\pi$ about the $y$-axis. Find the exact volume of the solid formed.", 3,
          [r"M1: $x^2=y-1$", r"M1: $\pi\int_1^5 (y-1) \, dy$", r"A1: $8\pi$"], d=2),
        P(r"The curve with parametric equations $x=t^2$, $y=2t$, $0 \leq t \leq 2$, is rotated through $2\pi$ about the $x$-axis. Find the exact volume of the solid formed.", 3,
          [r"M1: $\frac{dx}{dt}=2t$", r"M1: $\pi\int_0^2 (2t)^2(2t) \, dt$", r"A1: $32\pi$"], d=3),
    ]),
    # ------------------------------------------------------------------ vectors
    Q("VEC-01", "vectors-planes", title="A plane through three points", parts=[
        P(r"The plane $\Pi$ contains the points $A(1, 0, 2)$, $B(3, 1, 1)$ and $C(2, -1, 4)$. Find a vector perpendicular to $\Pi$", 3,
          [r"M1: Two direction vectors, e.g. $\overrightarrow{AB}=\begin{pmatrix}2 \\ 1 \\ -1\end{pmatrix}$, $\overrightarrow{AC}=\begin{pmatrix}1 \\ -1 \\ 2\end{pmatrix}$",
           r"M1: Solves $\mathbf{n}.\overrightarrow{AB}=0$ and $\mathbf{n}.\overrightarrow{AC}=0$", r"A1: Any multiple of $\begin{pmatrix}1 \\ -5 \\ -3\end{pmatrix}$"], d=2),
        P(r"Find a Cartesian equation of $\Pi$", 2, [r"M1: $x-5y-3z=d$ with a point", r"A1: $x-5y-3z+5=0$"], d=2),
        P(r"Find the exact perpendicular distance from the point $(2, 3, -1)$ to $\Pi$", 2, [r"M1: $\frac{|2-15+3+5|}{\sqrt{35}}$", r"A1: $\frac{5}{\sqrt{35}}=\frac{\sqrt{35}}{7}$"], d=3),
    ]),
    Q("VEC-02", "vectors-planes", title="Skew lines", parts=[
        P(r"$l_1: \mathbf{r}=\begin{pmatrix}1 \\ 2 \\ -1\end{pmatrix}+\lambda\begin{pmatrix}2 \\ 1 \\ 3\end{pmatrix}$ and "
          r"$l_2: \mathbf{r}=\begin{pmatrix}4 \\ -1 \\ 1\end{pmatrix}+\mu\begin{pmatrix}1 \\ -2 \\ 1\end{pmatrix}$<br>Show that $l_1$ and $l_2$ do not meet.", 3,
          [r"M1: Equates components: $1+2\lambda=4+\mu$, $2+\lambda=-1-2\mu$, $-1+3\lambda=1+\mu$", r"M1: Solves two of them: $\lambda=-1$, $\mu=-5$",
           r"A1*: Shows the third is not satisfied ($1 \neq 9$) so the lines do not meet"], d=2),
        P(r"Find the acute angle between the directions of $l_1$ and $l_2$, to the nearest $0.1°$", 2, [r"M1: $\cos\theta=\frac{3}{\sqrt{14}\sqrt{6}}$", r"A1: $70.9°$"], d=2),
    ]),
    Q("VEC-03", "vectors-planes", title="A line meeting a plane", parts=[
        P(r"The line $l$ has equation $\mathbf{r}=\begin{pmatrix}2 \\ -1 \\ 3\end{pmatrix}+t\begin{pmatrix}1 \\ 2 \\ -2\end{pmatrix}$ and the plane $\Pi$ has equation $2x-y+z=4$<br>"
          r"Find the coordinates of the point where $l$ meets $\Pi$", 3,
          [r"M1: Substitutes the line into the plane", r"M1: $8-2t=4$ so $t=2$", r"A1: $(4, 3, -1)$"], d=2),
        P(r"Find the acute angle between $l$ and $\Pi$, to the nearest $0.1°$", 3,
          [r"M1: $\frac{|\mathbf{n}.\mathbf{d}|}{|\mathbf{n}||\mathbf{d}|}=\frac{2}{3\sqrt{6}}$", r"M1: Uses $\sin$ (or $90°$ minus the angle with the normal)", r"A1: $15.8°$"], d=3),
    ]),
    Q("VEC-04", "vectors-planes", title="Two planes", parts=[
        P(r"The planes $\Pi_1: x+y+z=6$ and $\Pi_2: 2x-y+z=3$ meet in the line $l$. Find the acute angle between the planes, to the nearest $0.1°$", 2,
          [r"M1: $\cos\theta=\frac{2}{\sqrt{3}\sqrt{6}}$", r"A1: $61.9°$"], d=2),
        P(r"Find a vector equation of $l$", 3,
          [r"M1: A common point, e.g. $z=0$ gives $(3, 3, 0)$", r"M1: A direction perpendicular to both normals", r"A1: $\mathbf{r}=\begin{pmatrix}3 \\ 3 \\ 0\end{pmatrix}+\lambda\begin{pmatrix}2 \\ 1 \\ -3\end{pmatrix}$ or equivalent"], d=3),
    ]),
]
