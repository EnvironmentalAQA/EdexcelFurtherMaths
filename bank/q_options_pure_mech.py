"""More long option questions (2026-12-01): Further Pure 1 and 2, Further Mechanics 1 and 2.  Take g = 9.8 m s^-2."""
from gen.model import Q, P

QUESTIONS = [
    # ================================================================== FP1
    Q("FP1-18", "fp1-inequalities-t", title="An inequality and a lost solution", parts=[
        P(r"Solve $\dfrac{x+1}{x-2} \geq \dfrac{x+3}{x+1}$", 5,
          [r"M1: Collects onto one side over a common denominator", r"A1: $\frac{x+7}{(x-2)(x+1)} \geq 0$", r"M1: Critical values from numerator and denominator",
           r"A1: $-7$, $-1$, $2$", r"A1: $-7 \leq x<-1$ or $x>2$"], d=3),
        P(r"Use the substitution $t=\tan\frac{x}{2}$ to solve $2\sin x-\cos x=1$ for $0 \leq x<2\pi$, giving answers to 3 significant figures where appropriate.", 4,
          [r"M1: Substitutes the $t$-formulae and multiplies by $1+t^2$", r"A1: $4t=2$, so $t=\frac{1}{2}$", r"A1: $x=0.927$",
           r"B1: Checks $x=\pi$ separately ($t$ undefined): $2(0)-(-1)=1$, so $x=\pi$ is also a solution"], d=4),
    ]),
    Q("FP1-19", "fp1-inequalities-t", title="A t-substitution integral and a modulus inequality", parts=[
        P(r"Use the substitution $t=\tan\frac{x}{2}$ to find the exact value of $\displaystyle\int_0^{\frac{\pi}{3}} \frac{1}{1+\cos x} \, dx$", 3,
          [r"M1: $1+\cos x=\frac{2}{1+t^2}$ and $dx=\frac{2}{1+t^2}dt$", r"M1: Integrand becomes 1, limits 0 and $\frac{1}{\sqrt{3}}$", r"A1: $\frac{\sqrt{3}}{3}$"], d=3),
        P(r"Solve $|2x-3|<x+1$", 3, [r"M1: $-(x+1)<2x-3<x+1$ (or a sketch)", r"A1: Critical values $\frac{2}{3}$ and $4$", r"A1: $\frac{2}{3}<x<4$"], d=2),
        P(r"Hence write down the set of values of $x$ for which $|2x-3| \geq x+1$", 1, [r"B1ft: $x \leq \frac{2}{3}$ or $x \geq 4$"], d=2),
    ]),
    Q("FP1-20", "fp1-taylor-numerical", title="Series, a limit and Simpson's rule for ln x", parts=[
        P(r"Find the Taylor series of $\ln x$ about $x=1$, up to and including the term in $(x-1)^3$", 2,
          [r"M1: Derivatives $\frac{1}{x}$, $-\frac{1}{x^2}$, $\frac{2}{x^3}$ evaluated at 1", r"A1: $(x-1)-\frac{1}{2}(x-1)^2+\frac{1}{3}(x-1)^3$"], d=2),
        P(r"Use your series to estimate $\ln 1.2$ to 4 decimal places.", 2, [r"M1: $0.2-0.02+0.00267$", r"A1: $0.1827$"], d=2),
        P(r"Use L'Hospital's rule to find $\displaystyle\lim_{x \to 1} \frac{\ln x}{x^2-1}$", 2, [r"M1: $\frac{\frac{1}{x}}{2x}$", r"A1: $\frac{1}{2}$"], d=3),
        P(r"Use Simpson's rule with 2 strips to estimate $\displaystyle\int_1^2 \ln x \, dx$ to 4 decimal places, and compare with the exact value $2\ln 2-1$", 3,
          [r"M1: $y$ values $0$, $0.405465$, $0.693147$", r"A1: $\frac{0.5}{3}(0+4(0.405465)+0.693147)=0.3858$", r"B1: Exact $0.3863$, so the estimate is a little low"], d=3),
    ]),
    Q("FP1-21", "fp1-taylor-numerical", title="Series solution and Euler's method compared", parts=[
        P(r"$\dfrac{dy}{dx}=y^2-x$, with $y=1$ when $x=0$. Find a series solution for $y$ in ascending powers of $x$, up to and including the term in $x^3$", 5,
          [r"M1: $\frac{d^2y}{dx^2}=2y\frac{dy}{dx}-1$", r"A1: $y'(0)=1$, $y''(0)=1$", r"M1: $\frac{d^3y}{dx^3}=2\left(\frac{dy}{dx}\right)^2+2y\frac{d^2y}{dx^2}$",
           r"A1: $y'''(0)=4$", r"A1: $y=1+x+\frac{1}{2}x^2+\frac{2}{3}x^3$"], d=4),
        P(r"Use Euler's method with $h=0.1$ to estimate $y$ when $x=0.2$", 2, [r"M1: $y_1=1+0.1(1-0)=1.1$", r"A1: $y_2=1.1+0.1(1.21-0.1)=1.211$"], d=2),
        P(r"Use your series to estimate $y$ when $x=0.2$", 1, [r"B1ft: $1.2253$"], d=2),
    ]),
    Q("FP1-22", "fp1-vectors-conics", title="Normals to an ellipse and a locus", parts=[
        P(r"The ellipse $E$ has equation $\dfrac{x^2}{9}+\dfrac{y^2}{4}=1$. Show that the normal to $E$ at $P(3\cos\theta, 2\sin\theta)$ has equation $3x\sin\theta-2y\cos\theta=5\sin\theta\cos\theta$", 3,
          [r"M1: $\frac{dy}{dx}=-\frac{2\cos\theta}{3\sin\theta}$", r"M1: Normal gradient $\frac{3\sin\theta}{2\cos\theta}$ with the point $P$", r"A1*: Correct rearrangement"], d=3),
        P(r"The normal meets the $x$-axis at $Q$ and the $y$-axis at $R$. Find a Cartesian equation of the locus of the midpoint of $QR$ as $\theta$ varies.", 4,
          [r"M1: $Q\left(\frac{5}{3}\cos\theta, 0\right)$, $R\left(0, -\frac{5}{2}\sin\theta\right)$", r"A1: Midpoint $\left(\frac{5}{6}\cos\theta, -\frac{5}{4}\sin\theta\right)$",
           r"M1: Uses $\cos^2\theta+\sin^2\theta=1$", r"A1: $36x^2+16y^2=25$"], d=5),
        P(r"Find the eccentricity of $E$ and the coordinates of its foci.", 2, [r"B1: $e=\frac{\sqrt{5}}{3}$", r"B1: $(\pm\sqrt{5}, 0)$"], d=2),
    ]),
    Q("FP1-23", "fp1-vectors-conics", title="A plane, a tetrahedron and a distance", parts=[
        P(r"The points $A(1, 1, 1)$, $B(2, 3, 0)$ and $C(0, 2, 3)$ lie in the plane $\Pi$. Find $\overrightarrow{AB} \times \overrightarrow{AC}$ and hence a Cartesian equation of $\Pi$", 4,
          [r"M1: $\begin{pmatrix}1 \\ 2 \\ -1\end{pmatrix} \times \begin{pmatrix}-1 \\ 1 \\ 2\end{pmatrix}$", r"A1: $\begin{pmatrix}5 \\ -1 \\ 3\end{pmatrix}$", r"M1: $5x-y+3z=d$ with a point",
           r"A1: $5x-y+3z=7$"], d=2),
        P(r"Find the volume of the tetrahedron $OABC$, where $O$ is the origin.", 2, [r"M1: $\frac{1}{6}|\overrightarrow{OA}.(\overrightarrow{OB} \times \overrightarrow{OC})|$ with $\overrightarrow{OB} \times \overrightarrow{OC}=\begin{pmatrix}9 \\ -6 \\ 4\end{pmatrix}$", r"A1: $\frac{7}{6}$"], d=3),
        P(r"Use your answers to find the perpendicular distance from $O$ to $\Pi$", 2, [r"M1: $\frac{7}{6}=\frac{1}{3} \times \frac{1}{2}\sqrt{35} \times h$", r"A1: $\frac{7}{\sqrt{35}}=\frac{\sqrt{35}}{5}$"], d=4),
    ]),
    # ================================================================== FP2
    Q("FP2-18", "fp2-number-groups", title="A cyclic group of order 6", calc=False, parts=[
        P(r"$G=\{1, 2, 4, 5, 7, 8\}$ under multiplication modulo 9. Show that $G$ is cyclic.", 2, [r"M1: Powers of 2: $2, 4, 8, 7, 5, 1$", r"A1*: 2 generates all six elements"], d=2),
        P(r"Find the subgroups of $G$ of orders 2 and 3", 3, [r"M1: Uses $2^3$ and $2^2$ as generators (or Lagrange)", r"A1: $\{1, 8\}$", r"A1: $\{1, 4, 7\}$"], d=3),
        P(r"State, with a reason, whether $G$ is isomorphic to (i) the integers $\{0, 1, 2, 3, 4, 5\}$ under addition modulo 6, (ii) the group of symmetries of an equilateral triangle.", 2,
          [r"B1: (i) Yes: both are cyclic of order 6 ($2^k \leftrightarrow k$)", r"B1: (ii) No: $G$ is abelian (cyclic), the triangle group is not"], d=3),
        P(r"Find the order of the element 5", 1, [r"B1: 6"], d=2),
    ]),
    Q("FP2-19", "fp2-number-groups", title="Congruences and counting", calc=False, parts=[
        P(r"Solve $7x \equiv 4 \ (\mathrm{mod}\ 15)$", 2, [r"M1: Inverse of 7 modulo 15 is 13 (as $91=6 \times 15+1$)", r"A1: $x \equiv 7 \ (\mathrm{mod}\ 15)$"], d=2),
        P(r"Use Fermat's little theorem to find the remainder when $5^{100}$ is divided by 13", 2, [r"M1: $5^{12} \equiv 1$, so $5^{100} \equiv 5^4$", r"A1: $625=48 \times 13+1$: remainder 1"], d=3),
        P(r"A committee of 4 is chosen from 6 men and 5 women. Find the number of committees with at least 2 women.", 2,
          [r"M1: $\binom{5}{2}\binom{6}{2}+\binom{5}{3}\binom{6}{1}+\binom{5}{4}$", r"A1: $215$"], d=2),
        P(r"Five people sit at a round table. Find the number of arrangements, and the number in which two particular people do not sit together.", 3,
          [r"B1: $4!=24$", r"M1: Subtracts arrangements with them together: $2 \times 3!$", r"A1: $12$"], d=3),
    ]),
    Q("FP2-20", "fp2-complex-matrices", title="Orthogonal diagonalisation", calc=False, parts=[
        P(r"$\mathbf{A}=\begin{pmatrix}3 & 1 & 0 \\ 1 & 3 & 0 \\ 0 & 0 & 1\end{pmatrix}$. Find the eigenvalues of $\mathbf{A}$", 3,
          [r"M1: $\det(\mathbf{A}-\lambda\mathbf{I})=(1-\lambda)\left[(3-\lambda)^2-1\right]$", r"A1: $(1-\lambda)(\lambda-2)(\lambda-4)=0$", r"A1: $1$, $2$, $4$"], d=2),
        P(r"Find an eigenvector for each eigenvalue.", 2, [r"M1: Solves $(\mathbf{A}-\lambda\mathbf{I})\mathbf{x}=\mathbf{0}$", r"A1: $\begin{pmatrix}0 \\ 0 \\ 1\end{pmatrix}$, $\begin{pmatrix}1 \\ -1 \\ 0\end{pmatrix}$, $\begin{pmatrix}1 \\ 1 \\ 0\end{pmatrix}$"], d=2),
        P(r"Write down an orthogonal matrix $\mathbf{P}$ and a diagonal matrix $\mathbf{D}$ such that $\mathbf{P}^{\mathrm{T}}\mathbf{AP}=\mathbf{D}$", 2,
          [r"B1: $\mathbf{P}=\begin{pmatrix}0 & \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} \\ 0 & -\frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} \\ 1 & 0 & 0\end{pmatrix}$ (normalised eigenvectors as columns)",
           r"B1: $\mathbf{D}=\begin{pmatrix}1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 4\end{pmatrix}$ in the matching order"], d=3),
        P(r"State why $\mathbf{P}^{-1}$ is easy to find.", 1, [r"B1: $\mathbf{P}$ is orthogonal, so $\mathbf{P}^{-1}=\mathbf{P}^{\mathrm{T}}$"], d=2),
    ]),
    Q("FP2-21", "fp2-complex-matrices", title="Image of the real axis", calc=False, parts=[
        P(r"The transformation $T$ is given by $w=\dfrac{2z}{z-\mathrm{i}}$, $z \neq \mathrm{i}$. Show that $T$ maps the real axis in the $z$-plane onto a circle in the $w$-plane, and state its centre and radius.", 4,
          [r"M1: $z=\frac{\mathrm{i}w}{w-2}$", r"M1: With $w=u+\mathrm{i}v$, sets the imaginary part of $z$ to 0", r"A1: $u^2-2u+v^2=0$", r"A1: Centre $(1, 0)$, radius 1"], d=4),
        P(r"Find the image of the region $\mathrm{Im}(z)>0$", 2, [r"M1: $\mathrm{Im}(z)=\frac{u^2-2u+v^2}{|w-2|^2}>0$", r"A1: $|w-1|>1$ (outside the circle)"], d=4),
        P(r"Write down the image of $z=0$ and check that it lies on the circle.", 1, [r"B1: $w=0$, which satisfies $u^2-2u+v^2=0$"], d=1),
    ]),
    Q("FP2-22", "fp2-calculus-recurrence", title="A reduction formula for tan", parts=[
        P(r"$I_n=\displaystyle\int_0^{\frac{\pi}{4}} \tan^n x \, dx$. Show that $I_n=\dfrac{1}{n-1}-I_{n-2}$ for $n \geq 2$", 3,
          [r"M1: $\tan^n x=\tan^{n-2}x(\sec^2 x-1)$", r"M1: $\int \tan^{n-2}x\sec^2 x \, dx=\frac{\tan^{n-1}x}{n-1}$", r"A1*: Applies limits to reach the result"], d=3),
        P(r"Find the exact value of $I_5$", 3, [r"B1: $I_1=\frac{1}{2}\ln 2$", r"M1: $I_3=\frac{1}{2}-I_1$, $I_5=\frac{1}{4}-I_3$", r"A1: $\frac{1}{2}\ln 2-\frac{1}{4}$"], d=3),
        P(r"Find the exact value of $I_4$", 2, [r"M1: $I_0=\frac{\pi}{4}$, $I_2=1-\frac{\pi}{4}$", r"A1: $\frac{\pi}{4}-\frac{2}{3}$"], d=3),
    ]),
    Q("FP2-23", "fp2-calculus-recurrence", title="Recurrence relations with a polynomial term and a repeated root", calc=False, parts=[
        P(r"Solve the recurrence relation $u_{n+1}=2u_n+n$, $u_1=1$", 5,
          [r"M1: Complementary solution $A(2^n)$", r"M1: Particular solution $an+b$ substituted", r"A1: $-n-1$", r"M1: Uses $u_1=1$", r"A1: $u_n=3(2^{n-1})-n-1$"], d=4),
        P(r"Solve $u_{n+2}=6u_{n+1}-9u_n$, $u_0=1$, $u_1=6$", 3, [r"M1: Repeated root 3: $u_n=(A+Bn)3^n$", r"A1: $A=1$", r"A1: $u_n=(1+n)3^n$"], d=3),
    ]),
    # ================================================================== FM1
    Q("FM1-17", "fm1-momentum", title="A ball hit by a bat", parts=[
        P(r"A ball of mass 0.4 kg moving horizontally at 15 m s$^{-1}$ is hit by a bat. It leaves the bat at 25 m s$^{-1}$, at $30°$ above the horizontal, moving back the way it came. "
          r"Find the magnitude of the impulse on the ball and the angle it makes with the horizontal.", 5,
          [r"M1: $\mathbf{I}=m(\mathbf{v}-\mathbf{u})$ in components", r"A1: Horizontal $0.4(-25\cos 30°-15)=-14.66$, vertical $0.4(25\sin 30°)=5$",
           r"M1: Magnitude by Pythagoras", r"A1: $15.5$ N s", r"A1: $18.8°$"], d=3),
        P(r"The contact lasts 0.02 s. Find the average force on the ball.", 2, [r"M1: $\frac{15.49}{0.02}$", r"A1: $775$ N"], d=2),
        P(r"Find the kinetic energy gained by the ball.", 1, [r"B1: $\frac{1}{2}(0.4)(25^2-15^2)=80$ J"], d=1),
    ]),
    Q("FM1-18", "fm1-momentum", title="A string becoming taut", parts=[
        P(r"Particles $A$ (2 kg) and $B$ (3 kg) lie on a smooth table, joined by a slack light inextensible string. $A$ is projected directly away from $B$ at 5 m s$^{-1}$. "
          r"Find the common speed after the string becomes taut, the impulse in the string and the kinetic energy lost.", 6,
          [r"M1: $2(5)=5v$", r"A1: $2$ m s$^{-1}$", r"M1: Impulse on $B$: $3(2-0)$", r"A1: $6$ N s", r"M1: $\frac{1}{2}(2)(5^2)-\frac{1}{2}(5)(2^2)$", r"A1: $15$ J"], d=2),
        P(r"Explain why kinetic energy is lost.", 1, [r"B1: The jerk in the string is like an inelastic collision; energy is converted (sound, heat)"], d=2),
    ]),
    Q("FM1-19", "fm1-momentum", title="Coalescing particles in two dimensions", parts=[
        P(r"Particle $A$ (2 kg) moving with velocity $(3\mathbf{i}+4\mathbf{j})$ m s$^{-1}$ collides with particle $B$ (3 kg) moving with velocity $(-2\mathbf{i}+\mathbf{j})$ m s$^{-1}$. They coalesce. Find their velocity afterwards.", 2,
          [r"M1: $2(3\mathbf{i}+4\mathbf{j})+3(-2\mathbf{i}+\mathbf{j})=5\mathbf{v}$", r"A1: $2.2\mathbf{j}$ m s$^{-1}$"], d=2),
        P(r"Find the kinetic energy lost.", 2, [r"M1: $25+7.5-\frac{1}{2}(5)(2.2)^2$", r"A1: $20.4$ J"], d=2),
        P(r"Find the impulse on $A$ and its magnitude.", 3, [r"M1: $2(2.2\mathbf{j}-3\mathbf{i}-4\mathbf{j})$", r"A1: $(-6\mathbf{i}-3.6\mathbf{j})$ N s", r"A1: $7.00$ N s"], d=3),
    ]),
    Q("FM1-20", "fm1-work-energy", title="A particle dropped on an elastic string", parts=[
        P(r"A particle of mass 2 kg is attached to one end of a light elastic string of natural length 1.5 m and modulus 49 N. The other end is fixed at $O$ and the particle is dropped from rest at $O$. "
          r"Find the greatest extension of the string.", 4,
          [r"M1: Energy: $2g(1.5+x)=\frac{49x^2}{2(1.5)}$", r"A1: $5x^2-6x-9=0$ (or equivalent)", r"M1: Solves the quadratic, taking the positive root", r"A1: $2.07$ m"], d=3),
        P(r"Find the speed of the particle when it passes through its equilibrium position.", 3,
          [r"B1: Equilibrium extension $0.6$ m", r"M1: $\frac{1}{2}(2)v^2=2g(2.1)-\frac{49(0.6)^2}{3}$", r"A1: $5.94$ m s$^{-1}$"], d=3),
        P(r"Explain why this is the greatest speed of the particle.", 1, [r"B1: At equilibrium the resultant force is zero, so the acceleration changes sign there"], d=3),
    ]),
    Q("FM1-21", "fm1-collisions", title="Two spheres and a wall", parts=[
        P(r"Smooth spheres $A$ (mass $m$) and $B$ (mass $2m$) lie on a smooth floor with $B$ between $A$ and a vertical wall. $A$ moves towards $B$ at 4 m s$^{-1}$; $B$ is at rest. "
          r"The coefficient of restitution between the spheres is $\frac{1}{2}$. Find their velocities after the collision.", 3,
          [r"M1: Momentum: $4m=mv_A+2mv_B$", r"M1: Restitution: $v_B-v_A=2$", r"A1: $v_A=0$, $v_B=2$ m s$^{-1}$"], d=2),
        P(r"$B$ rebounds from the wall, coefficient of restitution $f$, and collides with $A$ again. Show that afterwards $A$ moves at $2f$ m s$^{-1}$ and $B$ at $f$ m s$^{-1}$, both away from the wall.", 4,
          [r"M1: $B$ rebounds at $2f$; momentum: $2m(2f)=mv_A+2mv_B$ (away from wall positive)", r"M1: Restitution: $v_A-v_B=\frac{1}{2}(2f)$", r"A1*: $v_A=2f$", r"A1*: $v_B=f$"], d=4),
        P(r"Explain why there are no further collisions.", 1, [r"B1: Both move away from the wall, $A$ faster than $B$ and ahead of it"], d=3),
    ]),
    Q("FM1-22", "fm1-collisions", title="An oblique collision", parts=[
        P(r"Smooth sphere $A$ (2 kg) moving at 6 m s$^{-1}$ hits smooth sphere $B$ (1 kg, same radius) at rest. Before impact, $A$'s velocity makes $60°$ with the line of centres. "
          r"The coefficient of restitution is 0.5. Find the speeds of $A$ and $B$ along the line of centres after impact.", 4,
          [r"M1: Resolves: $3$ along, $3\sqrt{3}$ perpendicular", r"M1: Momentum along the line: $2(3)=2v_A+v_B$", r"M1: Restitution: $v_B-v_A=1.5$", r"A1: $v_A=1.5$, $v_B=3$"], d=3),
        P(r"Find the speed of $A$ after impact and the angle its path makes with the line of centres.", 2, [r"M1: $\sqrt{1.5^2+27}$", r"A1: $5.41$ m s$^{-1}$ at $73.9°$"], d=3),
        P(r"Find the kinetic energy lost in the impact.", 2, [r"M1: $36-\left(\frac{1}{2}(2)(29.25)+\frac{1}{2}(1)(9)\right)$", r"A1: $2.25$ J"], d=3),
    ]),
    # ================================================================== FM2
    Q("FM2-16", "fm2-circular", title="A particle in a bowl", parts=[
        P(r"A particle moves in a horizontal circle on the smooth inner surface of a fixed hemispherical bowl of radius 0.5 m, at a depth of 0.3 m below the centre of the bowl. "
          r"Find its speed and angular speed.", 5,
          [r"B1: Radius of the circle $0.4$ m", r"M1: Resolves vertically: $R\cos\theta=mg$ with $\cos\theta=0.6$", r"M1: Horizontally: $R\sin\theta=\frac{mv^2}{0.4}$",
           r"A1: $2.29$ m s$^{-1}$", r"A1: $5.72$ rad s$^{-1}$"], d=3),
        P(r"The particle has mass 0.2 kg. Find the reaction of the bowl on it.", 2, [r"M1: $R=\frac{0.2g}{0.6}$", r"A1: $3.27$ N"], d=2),
        P(r"Find the time for one revolution.", 1, [r"B1ft: $1.10$ s"], d=1),
    ]),
    Q("FM2-17", "fm2-circular", title="Leaving the surface of a hemisphere", parts=[
        P(r"A smooth solid hemisphere of radius $a$ is fixed with its plane face on horizontal ground. A particle is projected horizontally from the top with speed $u$. Show that it stays on the surface initially only if $u^2 \leq ag$", 2,
          [r"M1: At the top $mg-R=\frac{mu^2}{a}$", r"A1*: $R \geq 0$ gives $u^2 \leq ag$"], d=3),
        P(r"Given that $u^2=\frac{1}{2}ag$, find the angle between the radius to the particle and the upward vertical when it leaves the surface, and its speed then.", 5,
          [r"M1: Energy: $v^2=\frac{1}{2}ag+2ag(1-\cos\theta)$", r"M1: Radial: $mg\cos\theta-R=\frac{mv^2}{a}$ with $R=0$", r"A1: $3\cos\theta=\frac{5}{2}$",
           r"A1: $\cos\theta=\frac{5}{6}$, $\theta=33.6°$", r"B1: $v=\sqrt{\frac{5ag}{6}}$"], d=4),
    ]),
    Q("FM2-18", "fm2-centres-mass", title="Centre of mass of a cone; sliding or toppling", parts=[
        P(r"Use integration to show that the centre of mass of a uniform solid cone of height $h$ is $\frac{1}{4}h$ from its base.", 4,
          [r"M1: Rotates $y=\frac{r}{h}x$ about the $x$-axis (vertex at $O$)", r"A1: $\int_0^h \pi y^2x \, dx=\frac{\pi r^2h^2}{4}$", r"M1: Divides by the volume $\frac{1}{3}\pi r^2h$",
           r"A1*: $\bar{x}=\frac{3}{4}h$ from the vertex, so $\frac{1}{4}h$ from the base"], d=3),
        P(r"A cone with base radius 3 cm and height 8 cm stands on a rough plane whose angle is slowly increased. Find the angle at which it would topple if it did not slide.", 2,
          [r"M1: $\tan\alpha=\frac{3}{2}$", r"A1: $56.3°$"], d=3),
        P(r"The coefficient of friction is 0.9. Determine whether the cone slides or topples first.", 2, [r"M1: Slides when $\tan\alpha=0.9$", r"A1: $0.9<1.5$: slides first, at $42.0°$"], d=3),
    ]),
    Q("FM2-19", "fm2-centres-mass", title="A lamina with a triangular top", parts=[
        P(r"A uniform lamina is a rectangle $0 \leq x \leq 8$, $0 \leq y \leq 4$ with an isosceles triangle on top whose base is the top edge and whose vertex is $(4, 10)$. Find its centre of mass.", 3,
          [r"M1: Areas 32 and 24 with centres $(4, 2)$ and $(4, 6)$", r"A1: $\bar{x}=4$", r"A1: $\bar{y}=\frac{208}{56}=3.71$"], d=2),
        P(r"The lamina hangs freely from the origin. Find the angle between the edge along the $x$-axis and the vertical.", 2, [r"M1: $\tan\theta=\frac{3.714}{4}$", r"A1: $42.9°$"], d=3),
        P(r"A particle is fixed at the vertex $(4, 10)$ so that the centre of mass moves to $(4, 4)$. The lamina has mass $M$. Find the mass of the particle.", 2,
          [r"M1: $\frac{208+10k}{56+k}=4$ (with masses in area units)", r"A1: $\frac{1}{21}M$"], d=4),
    ]),
    Q("FM2-20", "fm2-dynamics", title="Falling with air resistance", parts=[
        P(r"A particle of mass 0.5 kg falls from rest. Air resistance is $0.1v^2$ N. Find its terminal speed.", 2, [r"M1: $0.5g=0.1v^2$", r"A1: $7$ m s$^{-1}$"], d=2),
        P(r"Show that after falling $x$ m its speed $v$ satisfies $x=2.5\ln\left(\dfrac{4.9}{4.9-0.1v^2}\right)$, and find how far it falls before reaching 5 m s$^{-1}$", 5,
          [r"M1: $0.5v\frac{dv}{dx}=4.9-0.1v^2$", r"M1: Separates and integrates to a logarithm", r"A1*: Uses $v=0$ at $x=0$ to obtain the result", r"M1: Substitutes $v=5$",
           r"A1: $1.78$ m"], d=4),
        P(r"Find the time taken to reach 5 m s$^{-1}$", 2, [r"M1: $\int \frac{dv}{49-v^2}=0.2\int dt$ giving $\frac{1}{14}\ln\frac{7+v}{7-v}=0.2t$", r"A1: $0.640$ s"], d=5),
    ]),
]
