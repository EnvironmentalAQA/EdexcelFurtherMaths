"""Core Pure: proof by induction, complex numbers, de Moivre, matrices."""
from gen.model import Q, P

QUESTIONS = [
    # ------------------------------------------------------------------ induction
    Q("IND-01", "induction", title="Induction: sum of a series", calc=False, parts=[
        P(r"Prove by induction that, for all positive integers $n$, $$\sum_{r=1}^{n} r(r+1)=\frac{1}{3}n(n+1)(n+2)$$", 5,
          [r"B1: $n=1$: LHS $=2$, RHS $=\frac{1}{3}(1)(2)(3)=2$, so true for $n=1$",
           r"M1: Assumes true for $n=k$ and adds the $(k+1)$th term: $\frac{1}{3}k(k+1)(k+2)+(k+1)(k+2)$",
           r"M1: Takes out the factor $\frac{1}{3}(k+1)(k+2)$", r"A1: $\frac{1}{3}(k+1)(k+2)(k+3)$, the result with $n=k+1$",
           r"A1*: Complete conclusion: true for $n=1$; if true for $n=k$ then true for $n=k+1$; so true for all positive integers $n$"], d=2),
    ]),
    Q("IND-02", "induction", title="Induction: divisibility", calc=False, parts=[
        P(r"Prove by induction that, for all positive integers $n$, $f(n)=7^n+4^n+1$ is divisible by 6", 5,
          [r"B1: $f(1)=12$, which is divisible by 6", r"M1: Considers $f(k+1)-f(k)$ (or writes $f(k+1)$ in terms of $f(k)$)",
           r"A1: $f(k+1)-f(k)=6\times 7^k+3\times 4^k$", r"M1: Explains each term is a multiple of 6 ($4^k$ is even so $3\times 4^k$ is a multiple of 6)",
           r"A1*: So $f(k+1)$ is divisible by 6, with a full conclusion"], d=3),
    ]),
    Q("IND-03", "induction", title="Induction: powers of a matrix", also=["matrices"], calc=False, parts=[
        P(r"$\mathbf{M}=\begin{pmatrix}3 & -4 \\ 1 & -1\end{pmatrix}$<br>Prove by induction that, for all positive integers $n$, "
          r"$$\mathbf{M}^n=\begin{pmatrix}1+2n & -4n \\ n & 1-2n\end{pmatrix}$$", 5,
          [r"B1: $n=1$ gives $\begin{pmatrix}3 & -4 \\ 1 & -1\end{pmatrix}=\mathbf{M}$", r"M1: Forms $\mathbf{M}^k\mathbf{M}$ (or $\mathbf{M}\mathbf{M}^k$) with the assumed form",
           r"A1: One row correct: $(3+2k, \ -4-4k)$", r"A1: $\begin{pmatrix}1+2(k+1) & -4(k+1) \\ k+1 & 1-2(k+1)\end{pmatrix}$",
           r"A1*: Full conclusion"], d=3),
    ]),
    Q("IND-04", "induction", title="Induction: a recurrence relation", calc=False, parts=[
        P(r"A sequence is defined by $u_1=2$, $u_{n+1}=3u_n-2$. Prove by induction that $u_n=3^{n-1}+1$ for all positive integers $n$", 4,
          [r"B1: $n=1$: $3^0+1=2=u_1$", r"M1: Assumes $u_k=3^{k-1}+1$ and substitutes into $u_{k+1}=3u_k-2$",
           r"A1: $u_{k+1}=3^k+3-2=3^{(k+1)-1}+1$", r"A1*: Full conclusion"], d=2),
    ]),
    # ------------------------------------------------------------------ complex numbers
    Q("CPX-01", "complex", title="Roots of a cubic with real coefficients", also=["roots-polynomials"], calc=False, parts=[
        P(r"$f(z)=z^3-5z^2+17z-13$<br>Given that $2+3\mathrm{i}$ is a root of $f(z)=0$, write down another complex root.", 1, [r"B1: $2-3\mathrm{i}$"], d=1),
        P(r"Solve completely $f(z)=0$", 3,
          [r"M1: Forms the quadratic factor $(z-(2+3\mathrm{i}))(z-(2-3\mathrm{i}))=z^2-4z+13$", r"M1: Divides or compares coefficients to get the linear factor $(z-1)$",
           r"A1: $z=1$, $z=2 \pm 3\mathrm{i}$"], d=2),
        P(r"Show the roots of $f(z)=0$ on a single Argand diagram.", 2,
          [r"B1: $2 \pm 3\mathrm{i}$ plotted symmetrically about the real axis", r"B1: $1$ on the positive real axis, all three labelled"], d=1, draw=7),
    ]),
    Q("CPX-02", "complex", title="Division, modulus and argument", calc=False, parts=[
        P(r"$z=\dfrac{3+4\mathrm{i}}{1-2\mathrm{i}}$. Express $z$ in the form $a+b\mathrm{i}$, where $a$ and $b$ are real.", 2,
          [r"M1: Multiplies numerator and denominator by $1+2\mathrm{i}$", r"A1: $-1+2\mathrm{i}$"], d=1),
        P(r"Find the modulus of $z$, and its argument in radians to 3 significant figures.", 3,
          [r"B1: $|z|=\sqrt{5}$", r"M1: $\pi-\arctan 2$ (correct quadrant)", r"A1: $\arg z=2.03$"], d=2),
        P(r"Given that $z$ is a root of $z^2+pz+q=0$, where $p$ and $q$ are real, find $p$ and $q$", 2,
          [r"M1: Uses the other root $-1-2\mathrm{i}$ with sum and product (or substitutes)", r"A1: $p=2$, $q=5$"], d=2),
    ]),
    Q("CPX-03", "complex", title="Loci in the Argand diagram", parts=[
        P(r"On the same Argand diagram, sketch the loci given by $|z-3-2\mathrm{i}|=2$ and $\arg(z-1)=\frac{\pi}{4}$", 4,
          [r"B1: Circle", r"B1: Centre $(3, 2)$, radius 2", r"B1: Half-line from $(1, 0)$", r"B1: At $\frac{\pi}{4}$ to the positive real direction, open circle at $(1, 0)$"], d=2, draw=10),
        P(r"Find, in the form $a+b\mathrm{i}$, the exact complex numbers that satisfy both equations.", 3,
          [r"M1: Uses $y=x-1$ (with $x>1$) in $(x-3)^2+(y-2)^2=4$", r"M1: $2(x-3)^2=4$, so $x=3 \pm \sqrt{2}$",
           r"A1: $(3+\sqrt{2})+(2+\sqrt{2})\mathrm{i}$ and $(3-\sqrt{2})+(2-\sqrt{2})\mathrm{i}$"], d=3),
    ]),
    Q("CPX-04", "complex", title="Equating real and imaginary parts", calc=False, parts=[
        P(r"Find the complex number $z$ such that $z+3z^*=12-6\mathrm{i}$", 3,
          [r"M1: Writes $z=a+b\mathrm{i}$, $z^*=a-b\mathrm{i}$ and substitutes", r"M1: $4a=12$ and $-2b=-6$", r"A1: $z=3+3\mathrm{i}$"], d=2),
        P(r"Show that $z^4$ is real and find its value.", 2, [r"M1: $z^2=18\mathrm{i}$", r"A1: $z^4=-324$, real"], d=2),
    ]),
    # ------------------------------------------------------------------ de Moivre
    Q("DMV-01", "de-moivre", title="Multiple angles and a cubic", parts=[
        P(r"Use de Moivre's theorem to show that $\cos 3\theta \equiv 4\cos^3\theta-3\cos\theta$", 4,
          [r"M1: $(\cos\theta+\mathrm{i}\sin\theta)^3=\cos 3\theta+\mathrm{i}\sin 3\theta$ and expands the left side", r"M1: Equates real parts: $\cos^3\theta-3\cos\theta\sin^2\theta$",
           r"M1: Uses $\sin^2\theta=1-\cos^2\theta$", r"A1*: $4\cos^3\theta-3\cos\theta$"], d=3),
        P(r"Hence solve $8x^3-6x-1=0$, giving your answers to 3 significant figures.", 3,
          [r"M1: Sets $x=\cos\theta$ so $\cos 3\theta=\frac{1}{2}$", r"A1: $\theta=\frac{\pi}{9}, \frac{5\pi}{9}, \frac{7\pi}{9}$", r"A1: $x=0.940, -0.174, -0.766$"], d=4),
    ]),
    Q("DMV-02", "de-moivre", title="Fifth roots", parts=[
        P(r"Solve $z^5=16\sqrt{2}(1+\mathrm{i})$, giving your answers in the form $r\mathrm{e}^{\mathrm{i}\theta}$ where $r>0$ and $-\pi<\theta \leq \pi$", 5,
          [r"M1: Modulus 32 and argument $\frac{\pi}{4}$", r"A1: $r=2$", r"M1: $\theta=\frac{\pi}{20}+\frac{2k\pi}{5}$",
           r"A1: Two correct roots", r"A1: All of $2\mathrm{e}^{\frac{\pi}{20}\mathrm{i}}$, $2\mathrm{e}^{\frac{9\pi}{20}\mathrm{i}}$, $2\mathrm{e}^{\frac{17\pi}{20}\mathrm{i}}$, $2\mathrm{e}^{-\frac{7\pi}{20}\mathrm{i}}$, $2\mathrm{e}^{-\frac{3\pi}{4}\mathrm{i}}$"], d=3),
        P(r"The points representing these roots are the vertices of a pentagon. Find its area to 3 significant figures.", 2,
          [r"M1: $5 \times \frac{1}{2} \times 2^2 \sin\frac{2\pi}{5}$", r"A1: $9.51$"], d=3),
    ]),
    Q("DMV-03", "de-moivre", title="Powers of cosine", also=["further-calculus"], calc=False, parts=[
        P(r"Given $z=\cos\theta+\mathrm{i}\sin\theta$, show that $z^n+\dfrac{1}{z^n}=2\cos n\theta$", 1, [r"B1: Uses de Moivre for $z^n$ and $z^{-n}$ and adds"], d=2),
        P(r"Hence show that $\cos^4\theta \equiv \frac{1}{8}(\cos 4\theta+4\cos 2\theta+3)$", 3,
          [r"M1: $\left(z+\frac{1}{z}\right)^4=z^4+4z^2+6+4z^{-2}+z^{-4}$", r"M1: Groups as $2\cos 4\theta+8\cos 2\theta+6$ with $16\cos^4\theta$ on the left", r"A1*: Result"], d=3),
        P(r"Hence find the exact value of $\displaystyle\int_0^{\frac{\pi}{2}} \cos^4\theta \, d\theta$", 2, [r"M1: Integrates their expression", r"A1: $\frac{3\pi}{16}$"], d=3),
    ]),
    # ------------------------------------------------------------------ matrices
    Q("MAT-01", "matrices", title="Inverse and area scale factor", calc=False, parts=[
        P(r"$\mathbf{A}=\begin{pmatrix}2 & k \\ 3 & -1\end{pmatrix}$, where $k$ is a constant. Find $\det \mathbf{A}$ in terms of $k$", 1, [r"B1: $-2-3k$"], d=1),
        P(r"State the value of $k$ for which $\mathbf{A}$ is singular.", 1, [r"B1: $k=-\frac{2}{3}$"], d=1),
        P(r"Given that $k=1$, find $\mathbf{A}^{-1}$", 2, [r"M1: $\frac{1}{\det}\begin{pmatrix}-1 & -1 \\ -3 & 2\end{pmatrix}$ with $\det=-5$", r"A1: $\frac{1}{5}\begin{pmatrix}1 & 1 \\ 3 & -2\end{pmatrix}$"], d=2),
        P(r"With $k=1$, triangle $T$ of area 4 is transformed by $\mathbf{A}$ to triangle $T'$. Find the area of $T'$", 2, [r"M1: Area $\times |\det \mathbf{A}|$", r"A1: $20$"], d=2),
    ]),
    Q("MAT-02", "matrices", title="Three planes", calc=False, parts=[
        P(r"$\mathbf{M}=\begin{pmatrix}1 & 2 & -1 \\ 2 & a & 1 \\ 3 & 1 & 2\end{pmatrix}$. Find $\det \mathbf{M}$ in terms of $a$", 2,
          [r"M1: Correct expansion method", r"A1: $5a-5$"], d=2),
        P(r"State the value of $a$ for which $\mathbf{M}$ has no inverse.", 1, [r"B1: $a=1$"], d=1),
        P(r"With this value of $a$, the planes $x+2y-z=1$, $2x+ay+z=k$ and $3x+y+2z=4$ meet in a line. Find the value of $k$ and describe the arrangement of the planes.", 4,
          [r"M1: Finds a relation between the rows, e.g. $3r_3=5r_2-r_1$ (or eliminates a variable)", r"M1: Applies it to the right-hand sides: $12=5k-1$", r"A1: $k=\frac{13}{5}$",
           r"B1: The three planes form a sheaf (they share a common line)"], d=4),
    ]),
    Q("MAT-03", "matrices", title="Combining transformations", calc=False, parts=[
        P(r"Write down the matrix $\mathbf{R}$ representing a rotation of $90°$ anticlockwise about the origin.", 1, [r"B1: $\begin{pmatrix}0 & -1 \\ 1 & 0\end{pmatrix}$"], d=1),
        P(r"Write down the matrix $\mathbf{Q}$ representing a reflection in the line $y=x$", 1, [r"B1: $\begin{pmatrix}0 & 1 \\ 1 & 0\end{pmatrix}$"], d=1),
        P(r"Find the matrix representing the rotation followed by the reflection, and describe fully the single transformation it represents.", 3,
          [r"M1: Multiplies in the order $\mathbf{QR}$", r"A1: $\begin{pmatrix}1 & 0 \\ 0 & -1\end{pmatrix}$", r"B1: Reflection in the $x$-axis"], d=2),
    ]),
    Q("MAT-04", "matrices", title="Invariant lines", calc=False, parts=[
        P(r"The transformation $T$ is represented by $\begin{pmatrix}3 & 1 \\ 2 & 2\end{pmatrix}$. Find the equations of the invariant lines of $T$ that pass through the origin.", 4,
          [r"M1: Maps $(x, mx)$ to $(3x+mx, 2x+2mx)$", r"M1: Sets $2+2m=m(3+m)$", r"A1: $m^2+m-2=0$, $m=1$ or $m=-2$", r"A1: $y=x$ and $y=-2x$"], d=3),
        P(r"Show that every point on one of these lines is invariant.", 2, [r"M1: Applies $T$ to $(x, -2x)$", r"A1*: Gets $(x, -2x)$, so $y=-2x$ is a line of invariant points"], d=3),
    ]),
]
