"""More Core Pure practice questions (added 2026-12-09): four per Core Pure topic, the bank's thinnest area. Every
answer was checked with sympy."""
from gen.model import Q, P

QUESTIONS = [
    # ------------------------------------------------------------------ induction
    Q("IND-21", "induction", title="Induction: sum of cubes", calc=False, parts=[
        P(r"Prove by induction that, for all positive integers $n$, $$\sum_{r=1}^{n} r^3=\frac{1}{4}n^2(n+1)^2$$", 5,
          [r"B1: $n=1$: LHS $=1$, RHS $=\frac{1}{4}(1)(4)=1$", r"M1: Assumes true for $n=k$ and adds $(k+1)^3$",
           r"M1: Takes out the factor $\frac{1}{4}(k+1)^2$: $\frac{1}{4}(k+1)^2(k^2+4k+4)$", r"A1: $\frac{1}{4}(k+1)^2(k+2)^2$, the result with $n=k+1$",
           r"A1*: Complete conclusion"], d=2),
    ]),
    Q("IND-22", "induction", title="Induction: divisibility by 4", calc=False, parts=[
        P(r"Prove by induction that $3^{2n}+11$ is divisible by 4 for all positive integers $n$", 5,
          [r"B1: $n=1$: $9+11=20$, divisible by 4", r"M1: Considers $f(k+1)-f(k)$", r"A1: $f(k+1)-f(k)=9^{k+1}-9^k=8 \times 9^k$",
           r"M1: $f(k+1)=f(k)+8 \times 9^k$, a sum of multiples of 4", r"A1*: Complete conclusion"], d=3),
    ]),
    Q("IND-23", "induction", title="Induction: repeated derivatives", calc=False, parts=[
        P(r"Given $y=x\mathrm{e}^x$, prove by induction that $\dfrac{d^ny}{dx^n}=(x+n)\mathrm{e}^x$ for all positive integers $n$", 5,
          [r"B1: $n=1$: $\frac{dy}{dx}=\mathrm{e}^x+x\mathrm{e}^x=(x+1)\mathrm{e}^x$", r"M1: Assumes for $n=k$ and differentiates $(x+k)\mathrm{e}^x$",
           r"A1: $\mathrm{e}^x+(x+k)\mathrm{e}^x$", r"A1: $=(x+k+1)\mathrm{e}^x$", r"A1*: Complete conclusion"], d=3),
    ]),
    Q("IND-24", "induction", title="Induction: an upper triangular matrix", also=["matrices"], calc=False, parts=[
        P(r"$\mathbf{A}=\begin{pmatrix}2 & 1 \\ 0 & 1\end{pmatrix}$. Prove by induction that $\mathbf{A}^n=\begin{pmatrix}2^n & 2^n-1 \\ 0 & 1\end{pmatrix}$ for all positive integers $n$", 4,
          [r"B1: $n=1$ gives $\mathbf{A}$", r"M1: Multiplies $\mathbf{A}^k\mathbf{A}$ using the assumed form", r"A1: $\begin{pmatrix}2^{k+1} & 2^k+2^k-1 \\ 0 & 1\end{pmatrix}=\begin{pmatrix}2^{k+1} & 2^{k+1}-1 \\ 0 & 1\end{pmatrix}$",
           r"A1*: Complete conclusion"], d=2),
        P(r"Hence find $\mathbf{A}^{10}$", 1, [r"B1: $\begin{pmatrix}1024 & 1023 \\ 0 & 1\end{pmatrix}$"], d=1),
    ]),
    # ------------------------------------------------------------------ complex numbers
    Q("CPX-21", "complex", title="Division, modulus and argument", calc=False, parts=[
        P(r"Express $z=\dfrac{3+4\mathrm{i}}{1-2\mathrm{i}}$ in the form $a+b\mathrm{i}$", 3, [r"M1: Multiplies by $\frac{1+2\mathrm{i}}{1+2\mathrm{i}}$", r"A1: Numerator $-5+10\mathrm{i}$", r"A1: $z=-1+2\mathrm{i}$"], d=1),
        P(r"Find $|z|$ and $\arg z$, giving the argument in radians to 3 significant figures.", 3, [r"B1: $|z|=\sqrt{5}$", r"M1: $\arg z=\pi-\arctan 2$", r"A1: $2.03$"], d=2),
        P(r"Show $z$ and $z^*$ on an Argand diagram.", 2, [r"B1: $z$ at $(-1, 2)$", r"B1: $z^*$ at $(-1, -2)$, reflected in the real axis"], d=1, draw=8),
    ]),
    Q("CPX-22", "complex", title="Roots of a cubic", calc=False, also=["roots-polynomials"], parts=[
        P(r"Given that $1+2\mathrm{i}$ is a root of $z^3-5z^2+11z-15=0$, find the other two roots.", 5,
          [r"B1: $1-2\mathrm{i}$ is a root (real coefficients)", r"M1: Forms the quadratic factor $(z-1)^2+4$", r"A1: $z^2-2z+5$",
           r"M1: Divides or compares coefficients: $(z^2-2z+5)(z-3)$", r"A1: $z=3$"], d=2),
        P(r"Show the three roots on an Argand diagram.", 1, [r"B1: Points $(1, 2)$, $(1, -2)$ and $(3, 0)$ plotted"], d=1, draw=6),
    ]),
    Q("CPX-23", "complex", title="Loci in the Argand diagram", parts=[
        P(r"Sketch, on the same Argand diagram, the loci $|z-3-4\mathrm{i}|=5$ and $\arg(z-1)=\frac{\pi}{4}$", 4,
          [r"B1: Circle with centre $(3, 4)$", r"B1: Radius 5, passing through the origin", r"B1: Half-line from $(1, 0)$", r"B1: At angle $\frac{\pi}{4}$, with $(1, 0)$ excluded"], d=2, draw=10),
        P(r"Find the complex number represented by the point where the loci meet, giving real and imaginary parts to 3 significant figures.", 4,
          [r"M1: Half-line is $y=x-1$, $x>1$", r"M1: Substitutes: $(x-3)^2+(x-5)^2=25$", r"A1: $2x^2-16x+9=0$, so $x=4 \pm \frac{\sqrt{46}}{2}$", r"A1: Rejects $x<1$: $z=7.39+6.39\mathrm{i}$"], d=3),
    ]),
    Q("CPX-24", "complex", title="Square roots and quadratics", calc=False, parts=[
        P(r"Find the square roots of $5-12\mathrm{i}$", 4,
          [r"M1: $(a+b\mathrm{i})^2=5-12\mathrm{i}$ gives $a^2-b^2=5$ and $2ab=-12$", r"M1: Eliminates to a quadratic in $a^2$", r"A1: $a=\pm 3$", r"A1: $3-2\mathrm{i}$ and $-3+2\mathrm{i}$"], d=3),
        P(r"Solve $z^2+2z+5=0$", 2, [r"M1: Completes the square or uses the formula", r"A1: $z=-1 \pm 2\mathrm{i}$"], d=1),
    ]),
    # ------------------------------------------------------------------ de Moivre
    Q("DMV-21", "de-moivre", title="Powers in exponential form", calc=False, parts=[
        P(r"Express $z=1+\sqrt{3}\mathrm{i}$ in the form $r\mathrm{e}^{\mathrm{i}\theta}$", 2, [r"B1: $r=2$", r"B1: $\theta=\frac{\pi}{3}$"], d=1),
        P(r"Hence show that $z^6$ is real and find its value.", 2, [r"M1: $z^6=2^6\mathrm{e}^{2\pi\mathrm{i}}$", r"A1: $64$"], d=2),
        P(r"Find $z^5$ in the form $a+b\mathrm{i}$, where $a$ and $b$ are exact.", 2, [r"M1: $32\mathrm{e}^{\frac{5\pi}{3}\mathrm{i}}$", r"A1: $16-16\sqrt{3}\mathrm{i}$"], d=2),
    ]),
    Q("DMV-22", "de-moivre", title="Cube roots", calc=False, parts=[
        P(r"Solve $z^3=8\mathrm{i}$, giving your answers in the form $a+b\mathrm{i}$", 5,
          [r"M1: $8\mathrm{i}=8\mathrm{e}^{\frac{\pi}{2}\mathrm{i}}$", r"M1: $z=2\mathrm{e}^{\mathrm{i}\left(\frac{\pi}{6}+\frac{2k\pi}{3}\right)}$", r"A1: $\sqrt{3}+\mathrm{i}$", r"A1: $-\sqrt{3}+\mathrm{i}$", r"A1: $-2\mathrm{i}$"], d=3),
        P(r"The roots are the vertices of a triangle. State the shape of the triangle and find its area.", 2, [r"B1: Equilateral", r"B1: $3\sqrt{3}$"], d=3),
    ]),
    Q("DMV-23", "de-moivre", title="Multiple angles and powers", calc=False, parts=[
        P(r"Use de Moivre's theorem to show that $\sin 3\theta \equiv 3\sin\theta-4\sin^3\theta$", 4,
          [r"M1: $(\cos\theta+\mathrm{i}\sin\theta)^3$ expanded", r"M1: Takes the imaginary part: $3\cos^2\theta\sin\theta-\sin^3\theta$", r"M1: Uses $\cos^2\theta=1-\sin^2\theta$", r"A1*: $3\sin\theta-4\sin^3\theta$"], d=3),
        P(r"Using $z+\dfrac{1}{z}=2\cos\theta$, show that $\cos^4\theta \equiv \frac{1}{8}(\cos 4\theta+4\cos 2\theta+3)$", 4,
          [r"M1: $\left(z+\frac{1}{z}\right)^4$ expanded", r"A1: $z^4+\frac{1}{z^4}+4\left(z^2+\frac{1}{z^2}\right)+6$", r"M1: Replaces with $2\cos 4\theta$ and $2\cos 2\theta$", r"A1*: Correct result"], d=4),
        P(r"Hence find the exact value of $\displaystyle\int_0^{\frac{\pi}{2}} \cos^4\theta\,d\theta$", 2, [r"M1: $\frac{1}{8}\left[\frac{1}{4}\sin 4\theta+2\sin 2\theta+3\theta\right]$", r"A1: $\frac{3\pi}{16}$"], d=3),
    ]),
    Q("DMV-24", "de-moivre", title="Roots of unity", calc=False, parts=[
        P(r"Let $\omega=\mathrm{e}^{\frac{2\pi\mathrm{i}}{5}}$. Show that $1+\omega+\omega^2+\omega^3+\omega^4=0$", 2,
          [r"M1: Geometric series: $\frac{\omega^5-1}{\omega-1}$", r"A1*: $\omega^5=1$ and $\omega \neq 1$, so the sum is 0"], d=3),
        P(r"Hence show that $\cos\frac{2\pi}{5}+\cos\frac{4\pi}{5}=-\frac{1}{2}$", 3,
          [r"M1: Takes real parts", r"M1: Uses $\cos\frac{8\pi}{5}=\cos\frac{2\pi}{5}$ and $\cos\frac{6\pi}{5}=\cos\frac{4\pi}{5}$", r"A1*: $1+2\left(\cos\frac{2\pi}{5}+\cos\frac{4\pi}{5}\right)=0$"], d=4),
    ]),
    # ------------------------------------------------------------------ matrices
    Q("MAT-21", "matrices", title="Inverse, area and invariant lines", calc=False, parts=[
        P(r"$\mathbf{M}=\begin{pmatrix}2 & 1 \\ 3 & 4\end{pmatrix}$. Find $\mathbf{M}^{-1}$", 2, [r"B1: $\det\mathbf{M}=5$", r"B1: $\frac{1}{5}\begin{pmatrix}4 & -1 \\ -3 & 2\end{pmatrix}$"], d=1),
        P(r"A triangle of area 3 cm$^2$ is transformed by $\mathbf{M}$. Find the area of its image.", 1, [r"B1: $15$ cm$^2$"], d=1),
        P(r"Find the equations of the invariant lines through the origin under $\mathbf{M}$.", 4,
          [r"M1: Image of $(x, mx)$ is $(2x+mx, 3x+4mx)$", r"M1: $3+4m=m(2+m)$", r"A1: $m^2-2m-3=0$", r"A1: $y=3x$ and $y=-x$"], d=3),
    ]),
    Q("MAT-22", "matrices", title="A 3 × 3 matrix", calc=False, parts=[
        P(r"$\mathbf{A}=\begin{pmatrix}1 & k & 0 \\ 2 & 1 & 3 \\ k & 0 & 1\end{pmatrix}$. Show that $\mathbf{A}$ is non-singular for all real values of $k$.", 3,
          [r"M1: Finds the determinant", r"A1: $3k^2-2k+1$", r"A1*: Discriminant $4-12<0$, so never zero"], d=3),
        P(r"Find $\mathbf{A}^{-1}$ when $k=1$", 4,
          [r"M1: Determinant 2", r"M1: Matrix of cofactors", r"A1: Transpose (adjugate) correct", r"A1: $\frac{1}{2}\begin{pmatrix}1 & -1 & 3 \\ 1 & 1 & -3 \\ -1 & 1 & -1\end{pmatrix}$"], d=3),
    ]),
    Q("MAT-23", "matrices", title="Combining transformations", calc=False, parts=[
        P(r"Write down the matrix $\mathbf{P}$ for a rotation of $90°$ anticlockwise about the origin and the matrix $\mathbf{Q}$ for a reflection in $y=x$.", 2,
          [r"B1: $\mathbf{P}=\begin{pmatrix}0 & -1 \\ 1 & 0\end{pmatrix}$", r"B1: $\mathbf{Q}=\begin{pmatrix}0 & 1 \\ 1 & 0\end{pmatrix}$"], d=1),
        P(r"Find the matrix for the rotation followed by the reflection and describe the single transformation it represents.", 3,
          [r"M1: $\mathbf{QP}$ (correct order)", r"A1: $\begin{pmatrix}1 & 0 \\ 0 & -1\end{pmatrix}$", r"A1: Reflection in the $x$-axis"], d=2),
        P(r"Write down the matrix for a rotation of $180°$ about the $z$-axis in three dimensions.", 1, [r"B1: $\begin{pmatrix}-1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 1\end{pmatrix}$"], d=2),
    ]),
    Q("MAT-24", "matrices", title="Three planes", parts=[
        P(r"Solve the equations $x+y+z=6$, $2x-y+z=3$, $x+2y-z=2$ and interpret the solution geometrically.", 4,
          [r"M1: Uses an inverse matrix or elimination", r"A1: Two values correct", r"A1: $x=1$, $y=2$, $z=3$", r"B1: The three planes meet at the single point $(1, 2, 3)$"], d=2),
        P(r"Describe the possible arrangements of three planes when the matrix of coefficients is singular.", 2,
          [r"B1: Consistent: a sheaf (planes share a common line)", r"B1: Inconsistent: e.g. a prism, or two or three parallel planes"], d=2),
    ]),
    # ------------------------------------------------------------------ roots of polynomials
    Q("ROO-21", "roots-polynomials", title="Symmetric functions of roots", calc=False, parts=[
        P(r"The roots of $2x^3-3x^2+4x-5=0$ are $\alpha$, $\beta$ and $\gamma$. Write down $\sum\alpha$, $\sum\alpha\beta$ and $\alpha\beta\gamma$.", 2, [r"B1: $\frac{3}{2}$ and $2$", r"B1: $\frac{5}{2}$"], d=1),
        P(r"Find $\alpha^2+\beta^2+\gamma^2$ and explain what it tells you about the roots.", 3, [r"M1: $(\sum\alpha)^2-2\sum\alpha\beta$", r"A1: $-\frac{7}{4}$", r"B1: Negative, so not all roots are real"], d=2),
        P(r"Find $\dfrac{1}{\alpha}+\dfrac{1}{\beta}+\dfrac{1}{\gamma}$", 2, [r"M1: $\frac{\sum\alpha\beta}{\alpha\beta\gamma}$", r"A1: $\frac{4}{5}$"], d=2),
    ]),
    Q("ROO-22", "roots-polynomials", title="Transforming roots", calc=False, parts=[
        P(r"The roots of $2x^3-3x^2+4x-5=0$ are $\alpha$, $\beta$ and $\gamma$. Find a cubic equation with integer coefficients whose roots are $2\alpha$, $2\beta$ and $2\gamma$.", 3,
          [r"M1: Substitutes $x=\frac{w}{2}$", r"A1: $\frac{w^3}{4}-\frac{3w^2}{4}+2w-5=0$", r"A1: $w^3-3w^2+8w-20=0$"], d=2),
        P(r"Find a cubic equation whose roots are $\alpha+1$, $\beta+1$ and $\gamma+1$.", 3,
          [r"M1: Substitutes $x=w-1$", r"A1: Expands correctly", r"A1: $2w^3-9w^2+16w-14=0$"], d=3),
    ]),
    Q("ROO-23", "roots-polynomials", title="A quartic with complex roots", calc=False, parts=[
        P(r"$f(x)=x^4-2x^3+ax^2+bx+10$, where $a$ and $b$ are real. Given that $1+2\mathrm{i}$ is a root and the other two roots are purely imaginary, find the roots and the values of $a$ and $b$.", 6,
          [r"B1: $1-2\mathrm{i}$ is a root", r"M1: Sum of roots gives the other two roots summing to 0", r"M1: Product of roots: $5 \times (\text{product of others})=10$", r"A1: $\pm\sqrt{2}\mathrm{i}$",
           r"M1: $f(x)=(x^2-2x+5)(x^2+2)$", r"A1: $a=7$, $b=-4$"], d=4),
    ]),
    Q("ROO-24", "roots-polynomials", title="Sums of powers of roots", calc=False, parts=[
        P(r"The roots of $x^3-4x+1=0$ are $\alpha$, $\beta$ and $\gamma$. Find $\alpha^2+\beta^2+\gamma^2$", 2, [r"M1: $0^2-2(-4)$", r"A1: $8$"], d=2),
        P(r"By using $\alpha^3=4\alpha-1$, find $\alpha^3+\beta^3+\gamma^3$", 2, [r"M1: $4\sum\alpha-3$", r"A1: $-3$"], d=3),
        P(r"Find $\alpha^4+\beta^4+\gamma^4$", 2, [r"M1: $\alpha^4=4\alpha^2-\alpha$, so $4\sum\alpha^2-\sum\alpha$", r"A1: $32$"], d=4),
    ]),
    # ------------------------------------------------------------------ series
    Q("SER-21", "series", title="Standard results", calc=False, parts=[
        P(r"Show that $\displaystyle\sum_{r=1}^{n} r(r+2)=\frac{1}{6}n(n+1)(2n+7)$", 4,
          [r"M1: Splits into $\sum r^2+2\sum r$", r"M1: Uses the standard results", r"M1: Takes out $\frac{1}{6}n(n+1)$", r"A1*: $\frac{1}{6}n(n+1)(2n+7)$"], d=2),
        P(r"Hence find $\displaystyle\sum_{r=11}^{20} r(r+2)$", 2, [r"M1: $f(20)-f(10)$", r"A1: $3290-495=2795$"], d=2),
    ]),
    Q("SER-22", "series", title="Method of differences", calc=False, parts=[
        P(r"Express $\dfrac{1}{r(r+2)}$ in partial fractions.", 1, [r"B1: $\frac{1}{2r}-\frac{1}{2(r+2)}$"], d=1),
        P(r"Hence show that $\displaystyle\sum_{r=1}^{n}\frac{1}{r(r+2)}=\frac{n(3n+5)}{4(n+1)(n+2)}$", 5,
          [r"M1: Lists terms to show cancellation", r"A1: Remaining terms $\frac{1}{2}\left(1+\frac{1}{2}-\frac{1}{n+1}-\frac{1}{n+2}\right)$", r"M1: Common denominator", r"A1: Correct combined numerator", r"A1*: Correct result"], d=3),
        P(r"State the limit of the sum as $n \to \infty$", 1, [r"B1: $\frac{3}{4}$"], d=2),
    ]),
    Q("SER-23", "series", title="Maclaurin series", calc=False, parts=[
        P(r"Find the Maclaurin series of $\mathrm{e}^x\cos x$ up to and including the term in $x^3$", 4,
          [r"M1: Multiplies the series for $\mathrm{e}^x$ and $\cos x$ (or differentiates repeatedly)", r"A1: $1+x$", r"A1: The $x^2$ term is zero", r"A1: $-\frac{1}{3}x^3$"], d=3),
        P(r"Hence estimate $\displaystyle\int_0^{0.2}\mathrm{e}^x\cos x\,dx$ to 5 decimal places.", 2, [r"M1: Integrates the series term by term", r"A1: $0.21987$"], d=3),
    ]),
    Q("SER-24", "series", title="Sums of squares", calc=False, parts=[
        P(r"Find the least value of $n$ for which $\displaystyle\sum_{r=1}^{n} r^2>1000$", 3, [r"M1: $\frac{1}{6}n(n+1)(2n+1)>1000$", r"M1: Tries $n=13$ (819) and $n=14$ (1015)", r"A1: $n=14$"], d=2),
        P(r"Show that $\displaystyle\sum_{r=n+1}^{2n} r^2=\frac{1}{6}n(2n+1)(7n+1)$", 4,
          [r"M1: $\sum_{1}^{2n}-\sum_{1}^{n}$", r"A1: $\frac{1}{6}(2n)(2n+1)(4n+1)-\frac{1}{6}n(n+1)(2n+1)$", r"M1: Factorises $\frac{1}{6}n(2n+1)$", r"A1*: $\frac{1}{6}n(2n+1)(7n+1)$"], d=3),
    ]),
    # ------------------------------------------------------------------ further calculus
    Q("FCA-21", "further-calculus", title="Improper integrals and mean values", calc=False, parts=[
        P(r"Evaluate $\displaystyle\int_1^\infty \frac{1}{x^2}\,dx$, showing the limiting process.", 3, [r"M1: $\int_1^t x^{-2}\,dx=1-\frac{1}{t}$", r"M1: As $t \to \infty$, $\frac{1}{t} \to 0$", r"A1: $1$"], d=2),
        P(r"Explain why $\displaystyle\int_1^\infty \frac{1}{x}\,dx$ does not exist.", 1, [r"B1: $\ln t \to \infty$ as $t \to \infty$, so the integral diverges"], d=2),
        P(r"Find the mean value of $f(x)=\sin^2 x$ over the interval $[0, \pi]$", 2, [r"M1: $\frac{1}{\pi}\int_0^\pi \sin^2 x\,dx$", r"A1: $\frac{1}{2}$"], d=2),
    ]),
    Q("FCA-22", "further-calculus", title="Volumes of revolution", calc=False, parts=[
        P(r"The region between $y=\sin x$ and the $x$-axis for $0 \leq x \leq \pi$ is rotated through $2\pi$ about the $x$-axis. Find the exact volume generated.", 4,
          [r"M1: $\pi\int_0^\pi \sin^2 x\,dx$", r"M1: Uses $\sin^2 x=\frac{1}{2}(1-\cos 2x)$", r"A1: $\frac{\pi}{2}\left[x-\frac{1}{2}\sin 2x\right]_0^\pi$", r"A1: $\frac{\pi^2}{2}$"], d=2),
        P(r"The region bounded by $y=x^2$, the $y$-axis and the line $y=4$ is rotated through $2\pi$ about the $y$-axis. Find the exact volume.", 3, [r"M1: $\pi\int_0^4 x^2\,dy=\pi\int_0^4 y\,dy$", r"A1: $\pi\left[\frac{1}{2}y^2\right]_0^4$", r"A1: $8\pi$"], d=2),
    ]),
    Q("FCA-23", "further-calculus", title="Inverse trigonometric integrals", calc=False, parts=[
        P(r"Find the exact value of $\displaystyle\int_0^3 \frac{1}{x^2+9}\,dx$", 2, [r"M1: $\frac{1}{3}\arctan\frac{x}{3}$", r"A1: $\frac{\pi}{12}$"], d=2),
        P(r"Find $\displaystyle\int \frac{2x+3}{x^2+4}\,dx$", 3, [r"M1: Splits into $\frac{2x}{x^2+4}+\frac{3}{x^2+4}$", r"A1: $\ln(x^2+4)$", r"A1: $+\frac{3}{2}\arctan\frac{x}{2}+c$"], d=3),
        P(r"Find $\displaystyle\int \frac{1}{\sqrt{4-x^2}}\,dx$", 1, [r"B1: $\arcsin\frac{x}{2}+c$"], d=1),
    ]),
    Q("FCA-24", "further-calculus", title="Partial fractions with a quadratic factor", calc=False, parts=[
        P(r"Express $\dfrac{x+5}{(x+1)(x^2+4)}$ in partial fractions.", 3, [r"M1: $\frac{A}{x+1}+\frac{Bx+C}{x^2+4}$", r"A1: $A=\frac{4}{5}$", r"A1: $B=-\frac{4}{5}$, $C=\frac{9}{5}$"], d=3),
        P(r"Hence find the exact value of $\displaystyle\int_0^2 \frac{x+5}{(x+1)(x^2+4)}\,dx$", 4,
          [r"M1: Integrates to $\ln$ and $\arctan$ terms", r"A1: $\frac{4}{5}\ln(x+1)-\frac{2}{5}\ln(x^2+4)+\frac{9}{10}\arctan\frac{x}{2}$", r"M1: Applies limits", r"A1: $\frac{4}{5}\ln 3-\frac{2}{5}\ln 2+\frac{9\pi}{40}$"], d=4),
    ]),
    # ------------------------------------------------------------------ vectors: lines and planes
    Q("VEC-21", "vectors-planes", title="Line meets plane", calc=False, parts=[
        P(r"The line $l$ has equation $\mathbf{r}=\begin{pmatrix}1 \\ 2 \\ 3\end{pmatrix}+\lambda\begin{pmatrix}2 \\ -1 \\ 1\end{pmatrix}$ and the plane $\Pi$ has equation $\mathbf{r}\cdot\begin{pmatrix}1 \\ 1 \\ 2\end{pmatrix}=13$. Find the point where $l$ meets $\Pi$.", 3,
          [r"M1: $(1+2\lambda)+(2-\lambda)+2(3+\lambda)=13$", r"A1: $\lambda=\frac{4}{3}$", r"A1: $\left(\frac{11}{3}, \frac{2}{3}, \frac{13}{3}\right)$"], d=2),
        P(r"Find the acute angle between $l$ and $\Pi$.", 3, [r"M1: $\sin\theta=\frac{|\mathbf{d}\cdot\mathbf{n}|}{|\mathbf{d}||\mathbf{n}|}$", r"A1: $\frac{3}{6}$", r"A1: $30°$"], d=3),
    ]),
    Q("VEC-22", "vectors-planes", title="Plane through three points", parts=[
        P(r"Find a Cartesian equation of the plane through $A(1, 0, 2)$, $B(2, 1, 0)$ and $C(0, 3, 1)$.", 4,
          [r"M1: Finds $\overrightarrow{AB}=(1, 1, -2)$ and $\overrightarrow{AC}=(-1, 3, -1)$", r"M1: Cross product for a normal", r"A1: $(5, 3, 4)$", r"A1: $5x+3y+4z=13$"], d=2),
        P(r"Find the shortest distance from the point $(3, 3, 3)$ to the plane.", 2, [r"M1: $\frac{|15+9+12-13|}{\sqrt{50}}$", r"A1: $\frac{23\sqrt{2}}{10}=3.25$"], d=3),
    ]),
    Q("VEC-23", "vectors-planes", title="Skew lines", calc=False, parts=[
        P(r"Lines $l_1$: $\mathbf{r}=(\mathbf{i})+s(\mathbf{i}+\mathbf{j})$ and $l_2$: $\mathbf{r}=(\mathbf{j}+3\mathbf{k})+t(\mathbf{j}+\mathbf{k})$. Show that the lines do not intersect.", 3,
          [r"M1: Equates components: $1+s=0$, $s=1+t$, $0=3+t$", r"M1: Solves two equations", r"A1*: Third equation not satisfied, so the lines do not meet"], d=2),
        P(r"Find the shortest distance between the lines.", 4, [r"M1: Common perpendicular $(\mathbf{i}+\mathbf{j})\times(\mathbf{j}+\mathbf{k})=\mathbf{i}-\mathbf{j}+\mathbf{k}$", r"M1: Vector between points $-\mathbf{i}+\mathbf{j}+3\mathbf{k}$", r"M1: Projects onto the unit normal", r"A1: $\frac{1}{\sqrt{3}}$"], d=4),
    ]),
    Q("VEC-24", "vectors-planes", title="Two planes", parts=[
        P(r"Find the acute angle between the planes $x+2y-z=3$ and $2x-y+z=4$", 3, [r"M1: Uses the normals $(1, 2, -1)$ and $(2, -1, 1)$", r"M1: $\cos\theta=\frac{|-1|}{6}$", r"A1: $80.4°$"], d=2),
        P(r"Find a vector equation of the line of intersection of the planes.", 4,
          [r"M1: Direction is the cross product of the normals", r"A1: $(1, -3, -5)$", r"M1: Finds a common point, e.g. with $z=0$", r"A1: $\mathbf{r}=\begin{pmatrix}\frac{11}{5} \\ \frac{2}{5} \\ 0\end{pmatrix}+\lambda\begin{pmatrix}1 \\ -3 \\ -5\end{pmatrix}$"], d=3),
    ]),
    # ------------------------------------------------------------------ polar coordinates
    Q("POL-21", "polar", title="Area of a cardioid", calc=False, parts=[
        P(r"Sketch the curve $r=2+2\cos\theta$, $0 \leq \theta<2\pi$", 2, [r"B1: Cardioid shape with cusp at the pole", r"B1: Meets the initial line at $r=4$"], d=1, draw=8),
        P(r"Find the exact area enclosed by the curve.", 5,
          [r"M1: $\frac{1}{2}\int_0^{2\pi}(2+2\cos\theta)^2\,d\theta$", r"M1: Expands and uses $\cos^2\theta=\frac{1}{2}(1+\cos 2\theta)$", r"A1: $\int(6+8\cos\theta+2\cos 2\theta)\,d\theta \times \frac{1}{2}$", r"M1: Applies limits", r"A1: $6\pi$"], d=3),
    ]),
    Q("POL-22", "polar", title="A rose curve", calc=False, parts=[
        P(r"Find the area of one loop of the curve $r=3\sin 2\theta$", 4, [r"M1: $\frac{1}{2}\int_0^{\frac{\pi}{2}} 9\sin^2 2\theta\,d\theta$", r"M1: Uses $\sin^2 2\theta=\frac{1}{2}(1-\cos 4\theta)$", r"A1: $\frac{9}{4}\left[\theta-\frac{1}{4}\sin 4\theta\right]$", r"A1: $\frac{9\pi}{8}$"], d=3),
        P(r"Find the polar coordinates of the point on this loop furthest from the pole.", 2, [r"M1: $\sin 2\theta=1$", r"A1: $\left(3, \frac{\pi}{4}\right)$"], d=2),
    ]),
    Q("POL-23", "polar", title="Region inside two curves", calc=False, parts=[
        P(r"Find the polar coordinates of the points where $r=4\cos\theta$ meets $r=2$", 2, [r"M1: $\cos\theta=\frac{1}{2}$", r"A1: $\left(2, \pm\frac{\pi}{3}\right)$"], d=1),
        P(r"Find the exact area of the region inside both curves.", 6,
          [r"M1: Splits the region at $\theta=\frac{\pi}{3}$", r"M1: Circle part: $2 \times \frac{1}{2}\int_0^{\frac{\pi}{3}} 4\,d\theta$", r"A1: $\frac{4\pi}{3}$", r"M1: $2 \times \frac{1}{2}\int_{\frac{\pi}{3}}^{\frac{\pi}{2}} 16\cos^2\theta\,d\theta$",
           r"A1: $\frac{4\pi}{3}-2\sqrt{3}$", r"A1: Total $\frac{8\pi}{3}-2\sqrt{3}$"], d=4),
    ]),
    Q("POL-24", "polar", title="Polar and Cartesian forms", calc=False, parts=[
        P(r"Show that the curve $r=4\cos\theta$ is a circle and state its centre and radius.", 3, [r"M1: $r^2=4r\cos\theta$, so $x^2+y^2=4x$", r"A1: $(x-2)^2+y^2=4$", r"A1: Centre $(2, 0)$, radius 2"], d=2),
        P(r"Find a polar equation of the line $y=x+2$", 2, [r"M1: $r\sin\theta=r\cos\theta+2$", r"A1: $r=\frac{2}{\sin\theta-\cos\theta}$"], d=2),
    ]),
    # ------------------------------------------------------------------ hyperbolic functions
    Q("HYP-21", "hyperbolic", title="Hyperbolic equations", calc=False, parts=[
        P(r"Solve $3\cosh x-\sinh x=3$, giving exact answers.", 4,
          [r"M1: Uses exponential definitions", r"A1: $\mathrm{e}^x+2\mathrm{e}^{-x}=3$", r"M1: $\mathrm{e}^{2x}-3\mathrm{e}^x+2=0$", r"A1: $x=0$, $x=\ln 2$"], d=3),
        P(r"Solve $\cosh 2x=5\sinh x$, giving answers to 3 significant figures.", 4,
          [r"M1: $\cosh 2x=1+2\sinh^2 x$", r"A1: $2\sinh^2 x-5\sinh x+1=0$", r"M1: $\sinh x=\frac{5 \pm \sqrt{17}}{4}$", r"A1: $x=0.218$, $x=1.56$"], d=3),
    ]),
    Q("HYP-22", "hyperbolic", title="Identities and inverse functions", calc=False, parts=[
        P(r"Prove that $\cosh^2 x-\sinh^2 x \equiv 1$", 2, [r"M1: Uses exponential definitions and expands", r"A1*: $\frac{1}{4}(2+2)=1$"], d=1),
        P(r"Show that $\mathrm{arsinh}\,x=\ln\left(x+\sqrt{x^2+1}\right)$", 4,
          [r"M1: $y=\mathrm{arsinh}\,x$, so $x=\frac{1}{2}(\mathrm{e}^y-\mathrm{e}^{-y})$", r"M1: $\mathrm{e}^{2y}-2x\mathrm{e}^y-1=0$", r"A1: $\mathrm{e}^y=x \pm\sqrt{x^2+1}$", r"A1*: Rejects the negative root as $\mathrm{e}^y>0$"], d=3),
    ]),
    Q("HYP-23", "hyperbolic", title="Calculus with hyperbolic functions", calc=False, parts=[
        P(r"Find the exact value of $\displaystyle\int_0^2 \frac{1}{\sqrt{x^2+4}}\,dx$, giving your answer as a logarithm.", 3, [r"M1: $\mathrm{arsinh}\frac{x}{2}$", r"A1: $\mathrm{arsinh}\,1$", r"A1: $\ln(1+\sqrt{2})$"], d=2),
        P(r"Differentiate $y=\cosh^2 3x$", 2, [r"M1: Chain rule", r"A1: $6\cosh 3x\sinh 3x$ (or $3\sinh 6x$)"], d=2),
    ]),
    Q("HYP-24", "hyperbolic", title="Graphs of hyperbolic functions", calc=False, parts=[
        P(r"Sketch the graphs of $y=\sinh x$ and $y=\cosh x$ on the same axes.", 3, [r"B1: $\cosh x$: U-shape with minimum $(0, 1)$", r"B1: $\sinh x$: odd function through the origin", r"B1: Curves approach each other as $x \to \infty$"], d=1, draw=8),
        P(r"State the range of $y=\tanh x$ and its asymptotes.", 2, [r"B1: $-1<y<1$", r"B1: $y=1$ and $y=-1$"], d=1),
    ]),
    # ------------------------------------------------------------------ first-order differential equations
    Q("DEF-21", "de-first-order", title="Integrating factor", calc=False, parts=[
        P(r"Solve $\dfrac{dy}{dx}+\dfrac{2y}{x}=x$, $x>0$, given that $y=1$ when $x=1$", 5,
          [r"B1: Integrating factor $x^2$", r"M1: $\frac{d}{dx}(x^2y)=x^3$", r"A1: $x^2y=\frac{1}{4}x^4+c$", r"M1: Uses $(1, 1)$: $c=\frac{3}{4}$", r"A1: $y=\frac{x^2}{4}+\frac{3}{4x^2}$"], d=2),
    ]),
    Q("DEF-22", "de-first-order", title="Trigonometric integrating factor", calc=False, parts=[
        P(r"Solve $\dfrac{dy}{dx}+y\tan x=\cos x$, $0 \leq x<\frac{\pi}{2}$, given $y=2$ when $x=0$", 5,
          [r"M1: Integrating factor $\mathrm{e}^{\int\tan x\,dx}$", r"A1: $\sec x$", r"M1: $y\sec x=\int 1\,dx=x+c$", r"A1: $c=2$", r"A1: $y=(x+2)\cos x$"], d=3),
    ]),
    Q("DEF-23", "de-first-order", title="A mixing problem", parts=[
        P(r"A tank initially holds 100 litres of pure water. Salt solution containing 0.5 kg per litre flows in at 4 litres per minute and the well-mixed solution flows out at 3 litres per minute. Show that $x$ kg of salt in the tank after $t$ minutes satisfies $\dfrac{dx}{dt}=2-\dfrac{3x}{100+t}$", 3,
          [r"B1: Rate in $4 \times 0.5=2$", r"M1: Volume at time $t$ is $100+t$", r"A1*: Rate out $\frac{3x}{100+t}$"], d=3),
        P(r"Solve the equation and find the mass of salt after 20 minutes.", 6,
          [r"B1: Integrating factor $(100+t)^3$", r"M1: $x(100+t)^3=\int 2(100+t)^3\,dt$", r"A1: $x(100+t)^3=\frac{1}{2}(100+t)^4+c$", r"M1: $x=0$ at $t=0$: $c=-\frac{1}{2}(100)^4$",
           r"A1: $x=\frac{100+t}{2}-\frac{100^4}{2(100+t)^3}$", r"A1: $31.1$ kg"], d=4),
    ]),
    Q("DEF-24", "de-first-order", title="Rearranging to standard form", calc=False, parts=[
        P(r"Solve $(x+1)\dfrac{dy}{dx}-2y=(x+1)^4$, given that $y=1$ when $x=0$", 6,
          [r"M1: Divides by $x+1$: $\frac{dy}{dx}-\frac{2y}{x+1}=(x+1)^3$", r"A1: Integrating factor $(x+1)^{-2}$", r"M1: $\frac{y}{(x+1)^2}=\int(x+1)\,dx$", r"A1: $\frac{1}{2}(x+1)^2+c$", r"M1: Uses $y(0)=1$: $c=\frac{1}{2}$",
           r"A1: $y=\frac{1}{2}(x+1)^4+\frac{1}{2}(x+1)^2$"], d=3),
    ]),
    # ------------------------------------------------------------------ second-order differential equations
    Q("DES-21", "de-second-order", title="Distinct real roots", calc=False, parts=[
        P(r"Find the general solution of $\dfrac{d^2y}{dx^2}-5\dfrac{dy}{dx}+6y=12$", 4, [r"M1: Auxiliary equation $m^2-5m+6=0$", r"A1: CF $A\mathrm{e}^{2x}+B\mathrm{e}^{3x}$", r"B1: PI $y=2$", r"A1: $y=A\mathrm{e}^{2x}+B\mathrm{e}^{3x}+2$"], d=2),
        P(r"Find the particular solution with $y=1$ and $\dfrac{dy}{dx}=0$ when $x=0$", 3, [r"M1: $A+B=-1$ and $2A+3B=0$", r"A1: $A=-3$, $B=2$", r"A1: $y=2\mathrm{e}^{3x}-3\mathrm{e}^{2x}+2$"], d=2),
    ]),
    Q("DES-22", "de-second-order", title="Complex roots with a linear PI", calc=False, parts=[
        P(r"Find the solution of $\dfrac{d^2y}{dx^2}+4y=8x$ for which $y=0$ and $\dfrac{dy}{dx}=4$ when $x=0$", 6,
          [r"M1: $m=\pm 2\mathrm{i}$", r"A1: CF $A\cos 2x+B\sin 2x$", r"M1: PI $y=px+q$ substituted", r"A1: PI $2x$", r"M1: Uses both conditions", r"A1: $y=\sin 2x+2x$"], d=3),
    ]),
    Q("DES-23", "de-second-order", title="Damped oscillations", calc=False, parts=[
        P(r"Solve $\dfrac{d^2x}{dt^2}+2\dfrac{dx}{dt}+5x=10$, given $x=0$ and $\dfrac{dx}{dt}=0$ when $t=0$", 6,
          [r"M1: $m=-1 \pm 2\mathrm{i}$", r"A1: CF $\mathrm{e}^{-t}(A\cos 2t+B\sin 2t)$", r"B1: PI $2$", r"M1: Uses the initial conditions", r"A1: $A=-2$, $B=-1$", r"A1: $x=2-\mathrm{e}^{-t}(2\cos 2t+\sin 2t)$"], d=3),
        P(r"Describe the motion for large $t$ and state whether it is under-, critically or over-damped.", 2, [r"B1: Oscillations decay and $x \to 2$", r"B1: Under-damped (complex roots)"], d=2),
    ]),
    Q("DES-24", "de-second-order", title="Coupled first-order equations", parts=[
        P(r"Two variables satisfy $\dfrac{dx}{dt}=4x-2y$ and $\dfrac{dy}{dt}=3x-y$. Show that $\dfrac{d^2x}{dt^2}-3\dfrac{dx}{dt}+2x=0$", 4,
          [r"M1: Differentiates the first equation", r"M1: Substitutes for $\frac{dy}{dt}$", r"M1: Eliminates $y$ using $y=\frac{1}{2}\left(4x-\frac{dx}{dt}\right)$", r"A1*: Correct equation"], d=3),
        P(r"Given $x=10$ and $y=12$ when $t=0$, find $x$ and $y$ in terms of $t$", 5,
          [r"M1: $x=A\mathrm{e}^t+B\mathrm{e}^{2t}$", r"M1: $y=\frac{1}{2}(4x-\dot{x})$", r"A1: $y=\frac{3}{2}A\mathrm{e}^t+B\mathrm{e}^{2t}$", r"M1: $A+B=10$ and $\frac{3}{2}A+B=12$", r"A1: $x=4\mathrm{e}^t+6\mathrm{e}^{2t}$, $y=6\mathrm{e}^t+6\mathrm{e}^{2t}$"], d=4),
    ]),
]
