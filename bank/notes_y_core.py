"""In-depth notes for Core Pure: the method explained step by step, the results to know and a second fully worked example."""
from gen.model import Note


def D(topic, depth, ex=(), heading="Method in depth"):
    return Note(topic, [(heading, depth)], examples=list(ex))


NOTES = [
    D("induction", [
        r"Four types on the specification: sums of series, divisibility, matrix powers, and (in some questions) recurrence relations or derivatives.",
        r"Sums: add the $(k+1)$th term to the assumed sum for $n=k$, factorise, and show it equals the formula with $k+1$ substituted. Factorise early (e.g. take out $\tfrac{1}{6}(k+1)$) rather than expanding everything.",
        r"Matrices: $\mathbf{M}^{k+1}=\mathbf{M}^k\mathbf{M}$; multiply the assumed matrix by $\mathbf{M}$ and tidy each entry to the $k+1$ form.",
        r"Divisibility: $f(k+1)-f(k)$ (or $f(k+1)-a f(k)$) should be a multiple of the divisor; then $f(k+1)=f(k)+(\text{multiple})$, so it is divisible.",
    ], [(r"Prove by induction that $6^n+4$ is divisible by 5 for all $n\in\mathbb{Z}^+$.", [
        r"$n=1$: $6+4=10=5\times2$, so true.",
        r"Assume $6^k+4=5m$ for some integer $m$.",
        r"$f(k+1)-f(k)=6^{k+1}-6^k=5\times6^k$.",
        r"So $f(k+1)=5m+5\times6^k=5(m+6^k)$, divisible by 5.",
        r"True for $n=1$, and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb{Z}^+$.",
    ])]),
    D("complex", [
        r"$z=x+iy$; modulus $|z|=\sqrt{x^2+y^2}$; argument $\arg z$ in $(-\pi,\pi]$ – draw the Argand diagram to choose the right quadrant.",
        r"Division: multiply top and bottom by the conjugate. Square roots: set $(a+bi)^2=c+di$ and equate real and imaginary parts.",
        r"Real polynomials: non-real roots occur in conjugate pairs, so a cubic with root $2+i$ also has $2-i$; their quadratic factor is $z^2-4z+5$.",
        r"Loci: $|z-a|=r$ circle centre $a$; $|z-a|=|z-b|$ perpendicular bisector; $\arg(z-a)=\theta$ half-line from $a$ (not including $a$).",
        r"Regions: shade carefully; use dashed lines for strict inequalities if asked to sketch.",
    ], [(r"Given $z=2+i$ is a root of $z^3-5z^2+9z-5=0$, find the other roots.", [
        r"$2-i$ is also a root, so $(z-2-i)(z-2+i)=z^2-4z+5$ is a factor.",
        r"Divide: $z^3-5z^2+9z-5=(z^2-4z+5)(z-1)$.",
        r"Roots: $2+i$, $2-i$, $1$.",
    ])]),
    D("de-moivre", [
        r"Modulus–argument form $z=r(\cos\theta+i\sin\theta)=re^{i\theta}$. Multiply: multiply moduli, add arguments. Divide: divide moduli, subtract arguments.",
        r"De Moivre: $(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta$. Expanding with the binomial theorem expresses $\cos n\theta$ or $\sin n\theta$ in powers of $\cos\theta$ and $\sin\theta$.",
        r"Powers of sine and cosine: use $z+\tfrac1z=2\cos\theta$, $z^n+\tfrac1{z^n}=2\cos n\theta$ and $z-\tfrac1z=2i\sin\theta$ to write $\cos^n\theta$ as a sum of multiple-angle cosines (useful for integration).",
        r"$n$th roots: $z^n=re^{i\theta}$ gives $z=r^{1/n}e^{i(\theta+2k\pi)/n}$, $k=0,1,\ldots,n-1$ – vertices of a regular $n$-gon. Roots of unity sum to zero.",
    ], [(r"Express $\cos^3\theta$ in terms of $\cos3\theta$ and $\cos\theta$.", [
        r"$(2\cos\theta)^3=(z+z^{-1})^3=z^3+3z+3z^{-1}+z^{-3}$.",
        r"$=(z^3+z^{-3})+3(z+z^{-1})=2\cos3\theta+6\cos\theta$.",
        r"So $\cos^3\theta=\tfrac14\cos3\theta+\tfrac34\cos\theta$.",
    ])]),
    D("matrices", [
        r"Multiplication is not commutative. $\mathbf{(AB)}^{-1}=\mathbf{B}^{-1}\mathbf{A}^{-1}$.",
        r"2×2 inverse: swap the leading diagonal, negate the other, divide by the determinant. 3×3 inverse: matrix of minors, cofactors, transpose (adjugate), divide by determinant.",
        r"Determinant is the area/volume scale factor; negative means orientation reversed; zero means singular (no inverse).",
        r"Transformations: rotation $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$, reflections, enlargements, stretches; successive transformations $\mathbf{BA}$ means $\mathbf{A}$ first.",
        r"Invariant points ($\mathbf{M}x=x$) and invariant lines (points on the line map to points on the same line – solve $\mathbf{M}\begin{pmatrix}x\\mx+c\end{pmatrix}$ lies on $y=mx+c$).",
        r"Three planes: unique solution (det ≠ 0); if det = 0 they form a sheaf, a prism, or have no common point – check consistency.",
    ], [(r"Find the invariant lines through the origin of $\mathbf{M}=\begin{pmatrix}3&1\\2&2\end{pmatrix}$.", [
        r"Let $(x,mx)\mapsto(3x+mx,2x+2mx)$, which must lie on $y=mx$.",
        r"$2+2m=m(3+m)$, so $m^2+m-2=0$.",
        r"$m=1$ or $m=-2$: invariant lines $y=x$ and $y=-2x$.",
    ])]),
    D("roots-polynomials", [
        r"Quadratic: $\alpha+\beta=-b/a$, $\alpha\beta=c/a$. Cubic: $\sum\alpha=-b/a$, $\sum\alpha\beta=c/a$, $\alpha\beta\gamma=-d/a$. Quartic: add $\sum\alpha\beta\gamma=-d/a$ and $\alpha\beta\gamma\delta=e/a$.",
        r"Useful identities: $\alpha^2+\beta^2+\gamma^2=(\sum\alpha)^2-2\sum\alpha\beta$; $\tfrac1\alpha+\tfrac1\beta+\tfrac1\gamma=\sum\alpha\beta/\alpha\beta\gamma$.",
        r"Transformed roots: to find an equation with roots $2\alpha+1$ etc., substitute $w=2x+1$, so $x=(w-1)/2$, into the original equation.",
    ], [(r"The roots of $x^3-3x^2+4x-1=0$ are $\alpha,\beta,\gamma$. Find an equation with roots $2\alpha,2\beta,2\gamma$.", [
        r"Let $w=2x$, so $x=w/2$.",
        r"$(w/2)^3-3(w/2)^2+4(w/2)-1=0$.",
        r"Multiply by 8: $w^3-6w^2+16w-8=0$.",
    ])]),
    D("series", [
        r"Standard sums: $\sum r=\tfrac12n(n+1)$, $\sum r^2=\tfrac16n(n+1)(2n+1)$, $\sum r^3=\tfrac14n^2(n+1)^2$. For $\sum_{r=k}^n$ use $\sum_1^n-\sum_1^{k-1}$.",
        r"Method of differences: express $u_r=f(r)-f(r+1)$ (often by partial fractions); most terms cancel – write out the first and last few lines.",
        r"Maclaurin series: $f(x)=f(0)+f'(0)x+\tfrac{f''(0)}{2!}x^2+\ldots$. Know the standard series for $e^x$, $\ln(1+x)$ ($-1<x\le1$), $\sin x$, $\cos x$, $(1+x)^n$; combine by substitution or multiplication.",
    ], [(r"Find $\sum_{r=1}^n\frac{1}{r(r+1)}$.", [
        r"$\frac{1}{r(r+1)}=\frac1r-\frac1{r+1}$.",
        r"Sum: $(1-\tfrac12)+(\tfrac12-\tfrac13)+\ldots+(\tfrac1n-\tfrac1{n+1})$.",
        r"$=1-\frac1{n+1}=\frac{n}{n+1}$.",
    ])]),
    D("further-calculus", [
        r"Volumes of revolution: about the $x$-axis $\pi\int y^2\,dx$; about the $y$-axis $\pi\int x^2\,dy$. Parametric: $\pi\int y^2\frac{dx}{dt}dt$.",
        r"Improper integrals: replace the infinite limit by $t$ and take the limit as $t\to\infty$; state whether it converges.",
        r"Mean value of $f$ over $[a,b]$: $\frac{1}{b-a}\int_a^bf(x)\,dx$.",
        r"Partial fractions with irreducible quadratic factors, and integrals giving $\arctan$ and $\text{arsinh}$/$\text{arcosh}$ forms.",
    ], [(r"Evaluate $\int_1^\infty\frac{1}{x^2}\,dx$.", [
        r"$\int_1^t x^{-2}\,dx=\left[-\tfrac1x\right]_1^t=1-\tfrac1t$.",
        r"As $t\to\infty$, $\tfrac1t\to0$.",
        r"So the integral converges to 1.",
    ])]),
    D("vectors-planes", [
        r"Line: $\mathbf{r}=\mathbf{a}+\lambda\mathbf{b}$. Plane: $\mathbf{r}\cdot\mathbf{n}=d$, cartesian $ax+by+cz=d$, or parametric $\mathbf{r}=\mathbf{a}+\lambda\mathbf{b}+\mu\mathbf{c}$.",
        r"Angle between line and plane: $\sin\theta=\frac{|\mathbf{b}\cdot\mathbf{n}|}{|\mathbf{b}||\mathbf{n}|}$. Between planes: use the normals.",
        r"Perpendicular distance from point to plane: $\frac{|ax_1+by_1+cz_1-d|}{\sqrt{a^2+b^2+c^2}}$.",
        r"Shortest distance between skew lines: $\frac{|(\mathbf{a}_2-\mathbf{a}_1)\cdot\mathbf{n}|}{|\mathbf{n}|}$ with $\mathbf{n}=\mathbf{b}_1\times\mathbf{b}_2$.",
        r"Line of intersection of two planes: direction is the cross product of the normals; find one point by setting a coordinate to zero.",
    ], [(r"Find the distance from $(1,2,3)$ to the plane $2x-y+2z=10$.", [
        r"$\frac{|2-2+6-10|}{\sqrt{4+1+4}}$.",
        r"$=\frac{4}{3}$.",
    ])]),
    D("polar", [
        r"$x=r\cos\theta$, $y=r\sin\theta$, $r^2=x^2+y^2$. Sketch curves such as cardioids $r=a(1+\cos\theta)$ and spirals $r=a\theta$.",
        r"Area $=\tfrac12\int r^2\,d\theta$; use $\cos^2\theta=\tfrac12(1+\cos2\theta)$.",
        r"Tangents: parallel to the initial line when $\frac{d}{d\theta}(r\sin\theta)=0$; perpendicular when $\frac{d}{d\theta}(r\cos\theta)=0$.",
    ], [(r"Find the area enclosed by $r=2(1+\cos\theta)$.", [
        r"$A=\tfrac12\int_0^{2\pi}4(1+\cos\theta)^2\,d\theta=2\int_0^{2\pi}(1+2\cos\theta+\cos^2\theta)\,d\theta$.",
        r"$=2\left[\theta+2\sin\theta+\tfrac12\theta+\tfrac14\sin2\theta\right]_0^{2\pi}$.",
        r"$=2(3\pi)=6\pi$.",
    ])]),
    D("hyperbolic", [
        r"$\sinh x=\tfrac12(e^x-e^{-x})$, $\cosh x=\tfrac12(e^x+e^{-x})$. Identity: $\cosh^2x-\sinh^2x=1$ (Osborn's rule: change sign of any product of two sines).",
        r"Inverses: $\text{arsinh}\,x=\ln(x+\sqrt{x^2+1})$, $\text{arcosh}\,x=\ln(x+\sqrt{x^2-1})$ ($x\ge1$), $\text{artanh}\,x=\tfrac12\ln\frac{1+x}{1-x}$.",
        r"Calculus: $\frac{d}{dx}\sinh x=\cosh x$, $\frac{d}{dx}\cosh x=\sinh x$; $\int\frac{1}{\sqrt{x^2+a^2}}dx=\text{arsinh}(x/a)+c$.",
    ], [(r"Solve $3\cosh x-\sinh x=3$.", [
        r"$\tfrac32(e^x+e^{-x})-\tfrac12(e^x-e^{-x})=3$, so $e^x+2e^{-x}=3$.",
        r"$e^{2x}-3e^x+2=0$, so $e^x=1$ or $2$.",
        r"$x=0$ or $x=\ln2$.",
    ])]),
    D("de-first-order", [
        r"Integrating factor: for $\frac{dy}{dx}+P(x)y=Q(x)$, IF $=e^{\int P\,dx}$; then $\frac{d}{dx}(y\cdot IF)=Q\cdot IF$.",
        r"Modelling: interpret constants, state limitations of the model, and use initial conditions to find particular solutions.",
    ], [(r"Solve $\frac{dy}{dx}+\frac{2y}{x}=x$, $x>0$.", [
        r"IF $=e^{\int 2/x\,dx}=x^2$.",
        r"$\frac{d}{dx}(x^2y)=x^3$, so $x^2y=\tfrac14x^4+c$.",
        r"$y=\tfrac14x^2+\frac{c}{x^2}$.",
    ])]),
    D("de-second-order", [
        r"Auxiliary equation $am^2+bm+c=0$: real distinct roots $Ae^{m_1x}+Be^{m_2x}$; repeated root $(A+Bx)e^{mx}$; complex roots $p\pm qi$ give $e^{px}(A\cos qx+B\sin qx)$.",
        r"Particular integral: try the same form as the right-hand side; if it appears in the complementary function, multiply by $x$.",
        r"SHM: $\ddot x=-\omega^2x$; damped oscillations – light, critical, heavy damping correspond to complex, repeated, real roots.",
        r"Coupled first-order systems: differentiate one equation and substitute to obtain a second-order equation in one variable.",
    ], [(r"Solve $y''-3y'+2y=4$.", [
        r"Auxiliary: $m^2-3m+2=0$, $m=1,2$; CF $Ae^x+Be^{2x}$.",
        r"PI: try $y=k$, so $2k=4$, $k=2$.",
        r"$y=Ae^x+Be^{2x}+2$.",
    ])]),
]
