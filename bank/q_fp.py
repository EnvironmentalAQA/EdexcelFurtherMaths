"""Options 3A Further Pure 1 and 4A Further Pure 2."""
from gen.model import Q, P, T

QUESTIONS = [
    # ================================================================== FP1: vectors and conics
    Q("FP1-01", "fp1-vectors-conics", title="Vector product: area and volume", parts=[
        P(r"The points $A(1, 2, 0)$, $B(3, -1, 2)$, $C(0, 1, 4)$ and $D(2, 2, 1)$ are vertices of a tetrahedron. Find $\overrightarrow{AB} \times \overrightarrow{AC}$", 2,
          [r"M1: $\overrightarrow{AB}=\begin{pmatrix}2 \\ -3 \\ 2\end{pmatrix}$, $\overrightarrow{AC}=\begin{pmatrix}-1 \\ -1 \\ 4\end{pmatrix}$ and a correct method for the vector product",
           r"A1: $\begin{pmatrix}-10 \\ -10 \\ -5\end{pmatrix}$"], d=2),
        P(r"Find the area of triangle $ABC$", 2, [r"M1: $\frac{1}{2}\sqrt{100+100+25}$", r"A1: $7.5$"], d=2),
        P(r"Find the volume of the tetrahedron $ABCD$", 2, [r"M1: $\frac{1}{6}|\overrightarrow{AD}.(\overrightarrow{AB} \times \overrightarrow{AC})|$ with $\overrightarrow{AD}=\begin{pmatrix}1 \\ 0 \\ 1\end{pmatrix}$", r"A1: $2.5$"], d=3),
    ]),
    Q("FP1-02", "fp1-vectors-conics", title="Normal to a parabola", calc=False, parts=[
        P(r"The parabola $C$ has equation $y^2=12x$. Write down the coordinates of the focus $S$ and the equation of the directrix.", 2, [r"B1: $S(3, 0)$", r"B1: $x=-3$"], d=1),
        P(r"The point $P(3p^2, 6p)$ lies on $C$. Show that the normal to $C$ at $P$ has equation $y+px=6p+3p^3$", 3,
          [r"M1: $\frac{dy}{dx}=\frac{6}{y}=\frac{1}{p}$ (or parametric differentiation)", r"M1: Normal gradient $-p$ with the point $P$", r"A1*: Correct equation"], d=2),
        P(r"The normal meets the $x$-axis at $Q$. Show that triangle $SPQ$ is isosceles.", 3,
          [r"M1: $Q(6+3p^2, 0)$ so $SQ=3+3p^2$", r"M1: $SP=$ distance from $P$ to the directrix $=3p^2+3$", r"A1*: $SP=SQ$, so the triangle is isosceles"], d=4),
    ]),
    Q("FP1-03", "fp1-vectors-conics", title="An ellipse", calc=False, parts=[
        P(r"The ellipse $E$ has equation $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. Find the eccentricity of $E$, the coordinates of its foci and the equations of its directrices.", 4,
          [r"M1: $9=25(1-e^2)$", r"A1: $e=\frac{4}{5}$", r"B1: Foci $(\pm 4, 0)$", r"B1: Directrices $x=\pm\frac{25}{4}$"], d=2),
        P(r"Show that the tangent to $E$ at $P(5\cos\theta, 3\sin\theta)$ has equation $\dfrac{x\cos\theta}{5}+\dfrac{y\sin\theta}{3}=1$", 2,
          [r"M1: $\frac{dy}{dx}=-\frac{3\cos\theta}{5\sin\theta}$ used with $P$", r"A1*: Uses $\cos^2\theta+\sin^2\theta=1$ to reach the given form"], d=3),
    ]),
    Q("FP1-04", "fp1-vectors-conics", title="A rectangular hyperbola", calc=False, parts=[
        P(r"The rectangular hyperbola $H$ has equation $xy=16$. Show that the tangent to $H$ at $P\left(4t, \frac{4}{t}\right)$ has equation $x+t^2y=8t$", 2,
          [r"M1: $\frac{dy}{dx}=-\frac{1}{t^2}$", r"A1*: $y-\frac{4}{t}=-\frac{1}{t^2}(x-4t)$ rearranged"], d=2),
        P(r"The tangent meets the $x$-axis at $A$ and the $y$-axis at $B$. Show that the area of triangle $OAB$ does not depend on $t$", 2,
          [r"M1: $A(8t, 0)$ and $B\left(0, \frac{8}{t}\right)$", r"A1*: Area $=\frac{1}{2}(8t)\left(\frac{8}{t}\right)=32$"], d=3),
    ]),
    Q("FP1-12", "fp1-vectors-conics", title="A hyperbola", calc=False, parts=[
        P(r"The hyperbola $H$ has equation $\dfrac{x^2}{16}-\dfrac{y^2}{9}=1$. Find its eccentricity, foci, directrices and the equations of its asymptotes.", 5,
          [r"M1: $9=16(e^2-1)$", r"A1: $e=\frac{5}{4}$", r"B1: Foci $(\pm 5, 0)$", r"B1: Directrices $x=\pm\frac{16}{5}$", r"B1: Asymptotes $y=\pm\frac{3}{4}x$"], d=2),
        P(r"Show that the point $(4\sec t, 3\tan t)$ lies on $H$ for all values of $t$", 1, [r"B1: $\sec^2 t-\tan^2 t=1$"], d=2),
    ]),
    Q("FP1-15", "fp1-vectors-conics", title="A locus", calc=False, parts=[
        P(r"A point $P$ moves so that its distance from $(2, 0)$ equals its distance from the line $x=-2$. Show that the locus of $P$ is $y^2=8x$", 2,
          [r"M1: $(x-2)^2+y^2=(x+2)^2$", r"A1*: $y^2=8x$"], d=1),
        P(r"Find the equation of the tangent to the locus at $(2, 4)$", 2, [r"M1: $\frac{dy}{dx}=\frac{4}{y}=1$", r"A1: $y=x+2$"], d=2),
        P(r"Find where this tangent meets the directrix.", 1, [r"B1: $(-2, 0)$"], d=2),
    ]),
    Q("FP1-11", "fp1-vectors-conics", title="Shortest distance between skew lines", parts=[
        P(r"$l_1: \mathbf{r}=\begin{pmatrix}1 \\ 0 \\ 2\end{pmatrix}+\lambda\begin{pmatrix}1 \\ 1 \\ 0\end{pmatrix}$, $\ l_2: \mathbf{r}=\begin{pmatrix}0 \\ 3 \\ 1\end{pmatrix}+\mu\begin{pmatrix}2 \\ 0 \\ 1\end{pmatrix}$<br>"
          r"Find the exact shortest distance between $l_1$ and $l_2$", 4,
          [r"M1: $\mathbf{n}=\mathbf{d}_1 \times \mathbf{d}_2$", r"A1: $\begin{pmatrix}1 \\ -1 \\ -2\end{pmatrix}$", r"M1: $\frac{|(\mathbf{a}_2-\mathbf{a}_1).\mathbf{n}|}{|\mathbf{n}|}$ with $\begin{pmatrix}-1 \\ 3 \\ -1\end{pmatrix}$",
           r"A1: $\frac{2}{\sqrt{6}}=\frac{\sqrt{6}}{3}$"], d=3),
    ]),
    # ================================================================== FP1: inequalities and t-formulae
    Q("FP1-05", "fp1-inequalities-t", title="Rational and modulus inequalities", calc=False, parts=[
        P(r"Solve $\dfrac{x^2}{x-1}>x+3$", 4,
          [r"M1: Collects on one side over $(x-1)$ (or multiplies by $(x-1)^2$)", r"M1: $\frac{3-2x}{x-1}>0$ and finds critical values", r"A1: Critical values $1$ and $\frac{3}{2}$",
           r"A1: $1<x<\frac{3}{2}$"], d=3),
        P(r"Solve $|x^2-4|>3x$", 4,
          [r"M1: Considers $x^2-4>3x$ and $x^2-4<-3x$", r"A1: Critical values $-1$ and $4$", r"A1: Critical values $-4$ and $1$", r"A1: $x<1$ or $x>4$"], d=4),
    ]),
    Q("FP1-06", "fp1-inequalities-t", title="Using t = tan(x/2)", parts=[
        P(r"Use the substitution $t=\tan\frac{x}{2}$ to solve $3\sin x+4\cos x=2$ for $0 \leq x<2\pi$, giving answers to 3 significant figures.", 5,
          [r"M1: $\sin x=\frac{2t}{1+t^2}$, $\cos x=\frac{1-t^2}{1+t^2}$ substituted", r"M1: Multiplies through by $1+t^2$", r"A1: $3t^2-3t-1=0$",
           r"M1: Solves for $t$ and uses $x=2\arctan t$", r"A1: $x=1.80$, $5.77$"], d=3),
        P(r"Use the same substitution to show that $\displaystyle\int_0^{\frac{\pi}{2}} \frac{1}{1+\sin x} \, dx=1$", 3,
          [r"M1: $dx=\frac{2}{1+t^2}dt$ and limits 0 to 1", r"M1: Integrand becomes $\frac{2}{(1+t)^2}$", r"A1*: $\left[-\frac{2}{1+t}\right]_0^1=1$"], d=4),
    ]),
    Q("FP1-13", "fp1-inequalities-t", title="An integral and an inequality", parts=[
        P(r"Use $t=\tan\frac{x}{2}$ to find the exact value of $\displaystyle\int_0^{\frac{\pi}{2}} \frac{1}{5+3\cos x} \, dx$", 3,
          [r"M1: Substitutes and changes limits", r"M1: $\int_0^1 \frac{1}{4+t^2} \, dt$", r"A1: $\frac{1}{2}\arctan\frac{1}{2}$"], d=3),
        P(r"Solve the inequality $\dfrac{1}{x+1}<\dfrac{x}{x+3}$", 4,
          [r"M1: $\frac{x^2-3}{(x+1)(x+3)}>0$", r"M1: Critical values from numerator and denominator", r"A1: $-3$, $-\sqrt{3}$, $-1$, $\sqrt{3}$",
           r"A1: $x<-3$ or $-\sqrt{3}<x<-1$ or $x>\sqrt{3}$"], d=4),
    ]),
    # ================================================================== FP1: Taylor series, calculus methods, numerical methods
    Q("FP1-07", "fp1-taylor-numerical", title="A Taylor series", parts=[
        P(r"Find the Taylor series of $\sqrt{x}$ about $x=4$, up to and including the term in $(x-4)^2$", 3,
          [r"M1: $f'(x)=\frac{1}{2}x^{-\frac{1}{2}}$, $f''(x)=-\frac{1}{4}x^{-\frac{3}{2}}$", r"A1: $f(4)=2$, $f'(4)=\frac{1}{4}$, $f''(4)=-\frac{1}{32}$",
           r"A1: $2+\frac{1}{4}(x-4)-\frac{1}{64}(x-4)^2$"], d=2),
        P(r"Use your series to estimate $\sqrt{4.2}$, to 6 significant figures.", 2, [r"M1: Substitutes $x=4.2$", r"A1: $2.04938$"], d=2),
    ]),
    Q("FP1-08", "fp1-taylor-numerical", title="Limits with L'Hospital's rule", calc=False, parts=[
        P(r"Use L'Hospital's rule to find $\displaystyle\lim_{x \to 0} \frac{\mathrm{e}^{2x}-1-2x}{x^2}$", 3,
          [r"M1: Differentiates numerator and denominator: $\frac{2\mathrm{e}^{2x}-2}{2x}$", r"M1: Still $\frac{0}{0}$, so applies the rule again", r"A1: $2$"], d=3),
        P(r"Find $\displaystyle\lim_{x \to 0} \frac{1-\cos 3x}{x\sin x}$", 2, [r"M1: Series or L'Hospital: $\frac{\frac{9}{2}x^2}{x^2}$", r"A1: $\frac{9}{2}$"], d=3),
    ]),
    Q("FP1-09", "fp1-taylor-numerical", title="Euler and midpoint methods", parts=[
        P(r"$\dfrac{dy}{dx}=x+y^2$, with $y=1$ at $x=0$. Use Euler's method with step $h=0.1$ to estimate $y$ at $x=0.1$", 2,
          [r"M1: $y_1=y_0+h(x_0+y_0^2)$", r"A1: $1.1$"], d=1),
        P(r"Use the midpoint formula $y_{r+1}=y_{r-1}+2h\left(\dfrac{dy}{dx}\right)_r$ to estimate $y$ at $x=0.2$", 2,
          [r"M1: $1+0.2(0.1+1.1^2)$", r"A1: $1.262$"], d=2),
        P(r"State one way of improving the accuracy of the estimates.", 1, [r"B1: Use a smaller step length"], d=1),
    ]),
    Q("FP1-10", "fp1-taylor-numerical", title="Simpson's rule", parts=[
        P(r"Use Simpson's rule with 4 strips to estimate $\displaystyle\int_0^2 \sqrt{1+x^3} \, dx$, giving your answer to 3 significant figures.", 3,
          [r"M1: $y$ values $1$, $1.0607$, $1.4142$, $2.0917$, $3$", r"M1: $\frac{0.5}{3}\left[y_0+4(y_1+y_3)+2y_2+y_4\right]$", r"A1: $3.24$"], d=2),
    ]),
    Q("FP1-14", "fp1-taylor-numerical", title="Series solution of a differential equation", calc=False, parts=[
        P(r"$\dfrac{dy}{dx}=x^2+y$, with $y=1$ when $x=0$. Find the series solution for $y$ in ascending powers of $x$, up to and including the term in $x^3$", 5,
          [r"M1: $\frac{d^2y}{dx^2}=2x+\frac{dy}{dx}$", r"A1: $y'(0)=1$, $y''(0)=1$", r"M1: $\frac{d^3y}{dx^3}=2+\frac{d^2y}{dx^2}$", r"A1: $y'''(0)=3$",
           r"A1: $y=1+x+\frac{1}{2}x^2+\frac{1}{2}x^3$"], d=3),
        P(r"Use your series to estimate $y$ when $x=0.1$", 1, [r"B1ft: $1.1055$"], d=2),
    ]),
    # ================================================================== FP2: number theory and groups
    Q("FP2-01", "fp2-number-groups", title="Euclid's algorithm and Bezout's identity", calc=False, parts=[
        P(r"Use the Euclidean algorithm to find the highest common factor of 1071 and 462", 2,
          [r"M1: $1071=2 \times 462+147$, $462=3 \times 147+21$, $147=7 \times 21$", r"A1: $21$"], d=1),
        P(r"Hence find integers $a$ and $b$ such that $1071a+462b=21$", 2, [r"M1: Works back: $21=462-3(1071-2 \times 462)$", r"A1: $a=-3$, $b=7$"], d=2),
        P(r"Solve $462x \equiv 21 \ (\mathrm{mod}\ 1071)$, giving the general solution.", 2, [r"M1: Divides by 21: $22x \equiv 1 \ (\mathrm{mod}\ 51)$", r"A1: $x \equiv 7 \ (\mathrm{mod}\ 51)$"], d=4),
    ]),
    Q("FP2-02", "fp2-number-groups", title="Fermat's little theorem and divisibility", calc=False, parts=[
        P(r"Use Fermat's little theorem to find the remainder when $3^{100}$ is divided by 7", 2, [r"M1: $3^6 \equiv 1$ so $3^{100}=3^{96} \times 3^4$", r"A1: $4$"], d=2),
        P(r"Explain why $n^7-n$ is divisible by 7 for every integer $n$", 1, [r"B1: Fermat: $n^7 \equiv n \ (\mathrm{mod}\ 7)$ for every integer $n$"], d=3),
        P(r"Use a divisibility test to show that 918071 is divisible by 11", 2, [r"M1: Alternating sum of digits $1-7+0-8+1-9$", r"A1*: $-22$, a multiple of 11"], d=2),
    ]),
    Q("FP2-03", "fp2-number-groups", title="A group of order 4", calc=False, parts=[
        P(r"$G=\{1, 3, 5, 7\}$ under multiplication modulo 8. Complete a Cayley table for $G$", 1, [r"B1: Correct table (every non-identity element squares to 1)"], d=1,
          figs=[T(["$\\times_8$", "1", "3", "5", "7"], [["1", "", "", "", ""], ["3", "", "", "", ""], ["5", "", "", "", ""], ["7", "", "", "", ""]], blank=True)]),
        P(r"Show that $G$ is a group.", 4,
          [r"B1: Closure (every entry in the table is in $G$)", r"B1: Identity 1", r"B1: Every element is its own inverse", r"B1: Multiplication modulo 8 is associative"], d=2),
        P(r"State, with a reason, whether $G$ is cyclic.", 1, [r"B1: Not cyclic: no element has order 4"], d=2),
        P(r"State a group of order 4 that is not isomorphic to $G$", 1, [r"B1: The cyclic group $C_4$, e.g. $\{1, \mathrm{i}, -1, -\mathrm{i}\}$ under multiplication"], d=3),
    ]),
    Q("FP2-04", "fp2-number-groups", title="A cyclic group and its subgroups", calc=False, parts=[
        P(r"$G$ is the set $\{1, 2, \ldots, 10\}$ under multiplication modulo 11. Show that 2 is a generator of $G$", 2, [r"M1: Powers of 2: $2, 4, 8, 5, 10, 9, 7, 3, 6, 1$", r"A1*: All 10 elements, so order 10"], d=2),
        P(r"Use Lagrange's theorem to state the possible orders of subgroups of $G$", 1, [r"B1: $1, 2, 5, 10$"], d=1),
        P(r"Find the subgroup of order 5", 2, [r"M1: Generated by $2^2=4$", r"A1: $\{1, 3, 4, 5, 9\}$"], d=3),
        P(r"Find the order of the element 10", 1, [r"B1: 2"], d=1),
    ]),
    Q("FP2-13", "fp2-number-groups", title="Symmetries of a triangle", calc=False, parts=[
        P(r"$S$ is the group of symmetries of an equilateral triangle. State the order of $S$ and the number of elements of order 2", 2, [r"B1: Order 6", r"B1: Three reflections have order 2"], d=1),
        P(r"Explain why $S$ has no subgroup of order 4, and state whether $S$ is cyclic.", 2, [r"B1: 4 does not divide 6 (Lagrange)", r"B1: Not cyclic (not even abelian; no element of order 6)"], d=2),
    ]),
    Q("FP2-12", "fp2-number-groups", title="Arrangements", calc=False, parts=[
        P(r"Find the number of different arrangements of the letters of the word FURTHER", 1, [r"B1: $\frac{7!}{2!}=2520$"], d=1),
        P(r"Find the number of these arrangements in which the two Rs are next to each other.", 1, [r"B1: $6!=720$"], d=2),
        P(r"An arrangement is chosen at random. Find the probability that the two Rs are not next to each other.", 2, [r"M1: $1-\frac{720}{2520}$", r"A1: $\frac{5}{7}$"], d=2),
    ]),
    # ================================================================== FP2: further complex numbers and matrices
    Q("FP2-05", "fp2-complex-matrices", title="Diagonalising a 2 × 2 matrix", calc=False, parts=[
        P(r"$\mathbf{A}=\begin{pmatrix}4 & 1 \\ 2 & 3\end{pmatrix}$. Find the eigenvalues of $\mathbf{A}$ and a corresponding eigenvector for each.", 4,
          [r"M1: $\lambda^2-7\lambda+10=0$", r"A1: $\lambda=2$, $5$", r"M1: Solves $(\mathbf{A}-\lambda\mathbf{I})\mathbf{x}=\mathbf{0}$", r"A1: $\begin{pmatrix}1 \\ -2\end{pmatrix}$ and $\begin{pmatrix}1 \\ 1\end{pmatrix}$"], d=2),
        P(r"Write down a matrix $\mathbf{P}$ and a diagonal matrix $\mathbf{D}$ such that $\mathbf{A}=\mathbf{PDP}^{-1}$", 2,
          [r"B1: $\mathbf{P}=\begin{pmatrix}1 & 1 \\ -2 & 1\end{pmatrix}$", r"B1: $\mathbf{D}=\begin{pmatrix}2 & 0 \\ 0 & 5\end{pmatrix}$ in the matching order"], d=2),
    ]),
    Q("FP2-06", "fp2-complex-matrices", title="The Cayley–Hamilton theorem", calc=False, parts=[
        P(r"$\mathbf{A}=\begin{pmatrix}2 & 1 \\ -1 & 4\end{pmatrix}$. Find the characteristic equation of $\mathbf{A}$ and use the Cayley–Hamilton theorem to find $\mathbf{A}^{-1}$", 4,
          [r"M1: $\det(\mathbf{A}-\lambda\mathbf{I})=0$", r"A1: $\lambda^2-6\lambda+9=0$", r"M1: $\mathbf{A}^2-6\mathbf{A}+9\mathbf{I}=\mathbf{0}$ multiplied by $\mathbf{A}^{-1}$",
           r"A1: $\frac{1}{9}\begin{pmatrix}4 & -1 \\ 1 & 2\end{pmatrix}$"], d=3),
        P(r"Show that $\begin{pmatrix}1 \\ 1 \\ 1\end{pmatrix}$ is an eigenvector of $\mathbf{B}=\begin{pmatrix}2 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 2 & 1\end{pmatrix}$ and state its eigenvalue.", 2,
          [r"M1: $\mathbf{B}\begin{pmatrix}1 \\ 1 \\ 1\end{pmatrix}=\begin{pmatrix}3 \\ 3 \\ 3\end{pmatrix}$", r"A1: Eigenvalue 3"], d=2),
    ]),
    Q("FP2-15", "fp2-complex-matrices", title="Eigenvalues of a 3 × 3 matrix", calc=False, parts=[
        P(r"$\mathbf{M}=\begin{pmatrix}2 & 0 & 0 \\ 0 & 3 & 4 \\ 0 & 4 & -3\end{pmatrix}$. Find the eigenvalues of $\mathbf{M}$", 3,
          [r"M1: $(2-\lambda)\left[(3-\lambda)(-3-\lambda)-16\right]=0$", r"A1: $(2-\lambda)(\lambda^2-25)=0$", r"A1: $2$, $5$, $-5$"], d=3),
        P(r"Find an eigenvector corresponding to the eigenvalue 5", 2, [r"M1: $-3x=0$ and $-2y+4z=0$", r"A1: $\begin{pmatrix}0 \\ 2 \\ 1\end{pmatrix}$"], d=3),
    ]),
    Q("FP2-07", "fp2-complex-matrices", title="Transformation of the unit circle", calc=False, parts=[
        P(r"The transformation $T$ from the $z$-plane to the $w$-plane is given by $w=\dfrac{z+1}{z-1}$, $z \neq 1$. Show that $T$ maps the circle $|z|=1$ onto the imaginary axis.", 3,
          [r"M1: $z=\frac{w+1}{w-1}$", r"M1: $|z|=1$ gives $|w+1|=|w-1|$", r"A1*: The perpendicular bisector of $-1$ and $1$: the imaginary axis"], d=3),
        P(r"Find the image of the region $|z|<1$", 2, [r"M1: $|w+1|<|w-1|$", r"A1: $\mathrm{Re}(w)<0$"], d=4),
    ]),
    Q("FP2-08", "fp2-complex-matrices", title="Image of a line under w = 1/z", calc=False, parts=[
        P(r"Show that the transformation $w=\dfrac{1}{z}$ maps the line $\mathrm{Re}(z)=\frac{1}{2}$ onto a circle, and state its centre and radius.", 4,
          [r"M1: $z=\frac{1}{w}=\frac{u-\mathrm{i}v}{u^2+v^2}$", r"M1: $\frac{u}{u^2+v^2}=\frac{1}{2}$", r"A1: $(u-1)^2+v^2=1$", r"A1: Centre $1$ (i.e. $(1, 0)$), radius 1"], d=4),
    ]),
    # ================================================================== FP2: further calculus and recurrence relations
    Q("FP2-09", "fp2-calculus-recurrence", title="A reduction formula", calc=False, parts=[
        P(r"$I_n=\displaystyle\int_0^1 x^n\mathrm{e}^x \, dx$. Show that $I_n=\mathrm{e}-nI_{n-1}$ for $n \geq 1$", 2,
          [r"M1: Integration by parts with $u=x^n$", r"A1*: $\left[x^n\mathrm{e}^x\right]_0^1-n\int_0^1 x^{n-1}\mathrm{e}^x \, dx$"], d=2),
        P(r"Hence find the exact value of $I_3$", 3, [r"B1: $I_0=\mathrm{e}-1$", r"M1: Uses the formula repeatedly: $I_1=1$, $I_2=\mathrm{e}-2$", r"A1: $6-2\mathrm{e}$"], d=3),
    ]),
    Q("FP2-10", "fp2-calculus-recurrence", title="Arc length and surface area", calc=False, parts=[
        P(r"Find the length of the curve $y=\frac{2}{3}x^{\frac{3}{2}}$ from $x=0$ to $x=3$", 4,
          [r"M1: $s=\int \sqrt{1+\left(\frac{dy}{dx}\right)^2} \, dx$", r"M1: $\frac{dy}{dx}=x^{\frac{1}{2}}$", r"A1: $\frac{2}{3}(1+x)^{\frac{3}{2}}$", r"A1: $\frac{14}{3}$"], d=3),
        P(r"The curve $y=2\sqrt{x}$, $0 \leq x \leq 3$, is rotated through $2\pi$ about the $x$-axis. Find the exact area of the curved surface formed.", 3,
          [r"M1: $2\pi\int y\sqrt{1+\left(\frac{dy}{dx}\right)^2} \, dx$", r"A1: $4\pi\int_0^3 \sqrt{x+1} \, dx$", r"A1: $\frac{56\pi}{3}$"], d=4),
    ]),
    Q("FP2-11", "fp2-calculus-recurrence", title="Recurrence relations", calc=False, parts=[
        P(r"Solve the recurrence relation $u_{n+1}=3u_n+4$, $u_1=2$", 4,
          [r"M1: Complementary solution $A(3^n)$", r"M1: Particular solution: constant $c$ with $c=3c+4$", r"A1: $u_n=A(3^n)-2$", r"A1: $u_n=4(3^{n-1})-2$"], d=3),
        P(r"Solve $u_{n+2}=5u_{n+1}-6u_n$, $u_1=1$, $u_2=5$", 4,
          [r"M1: Auxiliary equation $r^2-5r+6=0$", r"A1: $u_n=A(2^n)+B(3^n)$", r"M1: $2A+3B=1$ and $4A+9B=5$", r"A1: $u_n=3^n-2^n$"], d=3),
    ]),
]
