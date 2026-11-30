"""Longer option questions (8-10 marks), so each option paper can be filled in more than one way."""
from gen.model import Q, P, T

QUESTIONS = [
    # ------------------------------------------------------------------ FP1
    Q("FP1-16", "fp1-vectors-conics", title="Tangents to a parabola meeting on the directrix", calc=False, parts=[
        P(r"The points $P(ap^2, 2ap)$ and $Q(aq^2, 2aq)$ lie on the parabola $y^2=4ax$. Show that the tangent at $P$ has equation $py=x+ap^2$", 3,
          [r"M1: $\frac{dy}{dx}=\frac{1}{p}$", r"M1: $y-2ap=\frac{1}{p}(x-ap^2)$", r"A1*: $py=x+ap^2$"], d=2),
        P(r"Find the coordinates of the point where the tangents at $P$ and $Q$ meet.", 3,
          [r"M1: Subtracts the two tangent equations", r"A1: $y=a(p+q)$", r"A1: $x=apq$"], d=3),
        P(r"Given that $PQ$ passes through the focus, so that $pq=-1$, show that the tangents meet on the directrix and are perpendicular.", 3,
          [r"B1: $x=apq=-a$: the directrix", r"M1: Product of gradients $\frac{1}{p} \times \frac{1}{q}$", r"A1*: $=-1$, so perpendicular"], d=4),
    ]),
    Q("FP1-17", "fp1-taylor-numerical", title="A reducible differential equation and Euler's method", parts=[
        P(r"Use the substitution $y=vx$ to show that $\dfrac{dy}{dx}=\dfrac{x^2+y^2}{xy}$, $x>0$, becomes $x\dfrac{dv}{dx}=\dfrac{1}{v}$", 3,
          [r"M1: $\frac{dy}{dx}=v+x\frac{dv}{dx}$", r"M1: Substitutes: $v+x\frac{dv}{dx}=\frac{1+v^2}{v}$", r"A1*: $x\frac{dv}{dx}=\frac{1}{v}$"], d=3),
        P(r"Given that $y=2$ when $x=1$, solve the equation to find $y^2$ in terms of $x$", 3,
          [r"M1: Separates: $\int v \, dv=\int \frac{1}{x} \, dx$", r"A1: $\frac{1}{2}v^2=\ln x+c$", r"A1: $y^2=x^2(2\ln x+4)$"], d=3),
        P(r"Use Euler's method with $h=0.1$ to estimate $y$ when $x=1.1$, and find the percentage error compared with the exact value.", 3,
          [r"M1: $2+0.1 \times \frac{1+4}{2}$", r"A1: $2.25$", r"A1: Exact $2.2518$; error about 0.08%"], d=3),
    ]),
    # ------------------------------------------------------------------ FS1
    Q("FS1-15", "fs1-hypothesis", title="A full test with a binomial approximation", parts=[
        P(r"Faults in a cable occur at random at a mean rate of 1.5 per 100 m. A 400 m length is tested. Find the critical region for a test, at the 5% level, of whether the rate has increased, "
          r"and its actual significance level.", 4,
          [r"B1: $X \sim \mathrm{Po}(6)$ under $\mathrm{H}_0$", r"M1: $P(X \geq 10)=1-0.9161=0.0839$, $P(X \geq 11)=1-0.9574=0.0426$", r"A1: $X \geq 11$", r"A1: Actual significance level $0.0426$"], d=3),
        P(r"Find the power of this test when the true rate is 2.5 per 100 m.", 2, [r"M1: $X \sim \mathrm{Po}(10)$, $1-P(X \leq 10)$", r"A1: $0.417$"], d=3),
        P(r"State the probability of a Type I error, and explain what a Type II error would mean in context.", 2,
          [r"B1: $0.0426$", r"B1: Concluding the rate has not increased when it has"], d=2),
    ]),
    Q("FS1-16", "fs1-chi-clt", title="Fitting a binomial distribution", parts=[
        P(r"The number of girls in 80 families of 3 children is recorded. Estimate $p$, the probability that a child is a girl, from the data.", 2,
          [r"M1: $\frac{0(14)+1(32)+2(26)+3(8)}{3 \times 80}$", r"A1: $p=0.45$"], d=2,
          figs=[T(["Girls", "0", "1", "2", "3"], [["Families", "14", "32", "26", "8"]])]),
        P(r"Test, at the 5% level, whether $\mathrm{B}(3, p)$ is a suitable model.", 7,
          [r"B1: $\mathrm{H}_0$: $\mathrm{B}(3, p)$ is a suitable model", r"M1: Expected $80\binom{3}{x}(0.45)^x(0.55)^{3-x}$", r"A1: $13.31$, $32.67$, $26.73$, $7.29$",
           r"M1: $\sum\frac{(O-E)^2}{E}$", r"A1: $0.139$", r"B1: $\nu=4-1-1=2$, critical value $5.991$", r"A1: Do not reject: the binomial model is suitable"], d=4),
    ]),
    # ------------------------------------------------------------------ FM1
    Q("FM1-15", "fm1-work-energy", title="A cyclist on a hill", parts=[
        P(r"A cyclist and her bicycle have total mass 80 kg. She rides up a hill inclined at $\alpha$, where $\sin\alpha=\frac{1}{14}$, against a constant resistance of 20 N. "
          r"She works at a constant 300 W. Find her acceleration when her speed is 3 m s$^{-1}$", 3,
          [r"M1: Driving force $\frac{300}{3}=100$ N", r"M1: $100-20-80g\sin\alpha=80a$", r"A1: $0.3$ m s$^{-2}$"], d=2),
        P(r"Find the greatest speed she can maintain up the hill.", 2, [r"M1: $\frac{300}{v}=20+56$", r"A1: $3.95$ m s$^{-1}$"], d=3),
        P(r"She freewheels from rest down 200 m of the same hill. Use the work–energy principle to find her speed at the bottom.", 3,
          [r"M1: Loss of GPE $80g(200\sin\alpha)$ minus work $20 \times 200$", r"A1: $\frac{1}{2}(80)v^2=11200-4000$", r"A1: $13.4$ m s$^{-1}$"], d=3),
    ]),
    Q("FM1-16", "fm1-collisions", title="Three spheres in a line", parts=[
        P(r"Three equal smooth spheres $A$, $B$, $C$, each of mass $m$, lie at rest in a straight line. $A$ is projected towards $B$ with speed $u$. The coefficient of restitution between any two is $e$. "
          r"Find the speeds of $A$ and $B$ after the first collision.", 4,
          [r"M1: $mu=mv_A+mv_B$", r"M1: $v_B-v_A=eu$", r"A1: $v_A=\frac{1}{2}u(1-e)$", r"A1: $v_B=\frac{1}{2}u(1+e)$"], d=3),
        P(r"$B$ then collides with $C$. Find the speed of $C$ and show that there will be a further collision between $A$ and $B$", 4,
          [r"M1: Uses the same result with speed $\frac{1}{2}u(1+e)$", r"A1: $v_C=\frac{1}{4}u(1+e)^2$", r"A1: $v_B=\frac{1}{4}u(1-e^2)$",
           r"A1*: $\frac{1}{4}u(1-e^2)<\frac{1}{2}u(1-e)$ since $1+e<2$, so $A$ catches $B$ (for $e<1$)"], d=5),
    ]),
    # ------------------------------------------------------------------ D1
    Q("D1-14", "d1-cpa-lp", title="Scheduling and a Gantt chart", calc=False, parts=[
        P(r"For the project with activities $A$ (4, –), $B$ (6, –), $C$ (3, $A$), $D$ (5, $A$), $E$ (2, $B$ and $C$), $F$ (7, $B$ and $C$), $G$ (4, $D$ and $E$), $H$ (3, $F$ and $G$), "
          r"(duration in hours, predecessors), draw a cascade (Gantt) chart.", 3,
          [r"M1: Critical activities $A$, $C$, $F$, $H$ on one line", r"A1: Non-critical activities at their earliest starts", r"A1: Floats of 1 shown for $B$, $D$, $E$, $G$"], d=2, draw=10),
        P(r"State which activities must be happening at time 7.5 hours.", 2, [r"M1: An activity must be happening if its latest start $<7.5<$ its earliest finish", r"A1: $D$ and $F$"], d=3),
        P(r"Explain why two workers cannot complete the project in 17 hours, and give a schedule for three workers.", 3,
          [r"M1: One worker is busy on the critical path $A$, $C$, $F$, $H$ for all 17 hours",
           r"A1: $B$ (6 h, finished by 7) and $D$ (5 h, between 4 and 10) cannot both be done by one other worker",
           r"A1: e.g. Worker 1: $A$, $C$, $F$, $H$; Worker 2: $B$, $E$, $G$; Worker 3: $D$"], d=4),
    ]),
    # ------------------------------------------------------------------ FP2
    Q("FP2-16", "fp2-calculus-recurrence", title="A reduction formula with trigonometry", calc=False, parts=[
        P(r"$I_n=\displaystyle\int_0^{\frac{\pi}{2}} \sin^n x \, dx$. Show that $I_n=\dfrac{n-1}{n}I_{n-2}$ for $n \geq 2$", 4,
          [r"M1: Writes $\sin^n x=\sin^{n-1}x\sin x$ and integrates by parts", r"A1: $\left[-\sin^{n-1}x\cos x\right]+(n-1)\int \sin^{n-2}x\cos^2 x \, dx$",
           r"M1: Uses $\cos^2 x=1-\sin^2 x$", r"A1*: $nI_n=(n-1)I_{n-2}$"], d=4),
        P(r"Hence find the exact value of $I_6$", 3, [r"B1: $I_0=\frac{\pi}{2}$", r"M1: $\frac{5}{6} \times \frac{3}{4} \times \frac{1}{2} \times I_0$", r"A1: $\frac{5\pi}{32}$"], d=3),
    ]),
    Q("FP2-17", "fp2-complex-matrices", title="Powers of a matrix by diagonalisation", calc=False, parts=[
        P(r"$\mathbf{A}=\begin{pmatrix}4 & 1 \\ 2 & 3\end{pmatrix}=\mathbf{PDP}^{-1}$ with $\mathbf{P}=\begin{pmatrix}1 & 1 \\ -2 & 1\end{pmatrix}$ and $\mathbf{D}=\begin{pmatrix}2 & 0 \\ 0 & 5\end{pmatrix}$. Find $\mathbf{P}^{-1}$", 2,
          [r"M1: $\frac{1}{3}\begin{pmatrix}1 & -1 \\ 2 & 1\end{pmatrix}$ method", r"A1: Correct"], d=2),
        P(r"Show that $\mathbf{A}^n=\dfrac{1}{3}\begin{pmatrix}2^n+2(5^n) & 5^n-2^n \\ 2(5^n)-2^{n+1} & 2^{n+1}+5^n\end{pmatrix}$", 4,
          [r"M1: $\mathbf{A}^n=\mathbf{PD}^n\mathbf{P}^{-1}$", r"M1: $\mathbf{D}^n=\begin{pmatrix}2^n & 0 \\ 0 & 5^n\end{pmatrix}$ and multiplies", r"A1: First row correct", r"A1*: Second row correct"], d=4),
        P(r"Check your result with $n=1$", 1, [r"B1: Gives $\begin{pmatrix}4 & 1 \\ 2 & 3\end{pmatrix}$"], d=1),
    ]),
    # ------------------------------------------------------------------ FS2
    Q("FS2-14", "fs2-regression", title="Regression from summary statistics", parts=[
        P(r"For 8 pairs: $\sum x=40$, $\sum y=120$, $\sum x^2=240$, $\sum y^2=1960$, $\sum xy=660$. Find $S_{xx}$, $S_{yy}$ and $S_{xy}$", 3,
          [r"M1: $S_{xx}=240-\frac{40^2}{8}$", r"A1: $S_{xx}=40$, $S_{yy}=160$", r"A1: $S_{xy}=60$"], d=2),
        P(r"Find the regression line of $y$ on $x$ and the product moment correlation coefficient.", 4,
          [r"M1: $b=\frac{60}{40}=1.5$", r"A1: $y=7.5+1.5x$", r"M1: $\frac{60}{\sqrt{40 \times 160}}$", r"A1: $0.75$"], d=2),
        P(r"Find the residual sum of squares.", 2, [r"M1: $S_{yy}-\frac{S_{xy}^2}{S_{xx}}$", r"A1: $70$"], d=3),
    ]),
    # ------------------------------------------------------------------ FM2
    Q("FM2-15", "fm2-dynamics", title="Elastic string and simple harmonic motion", parts=[
        P(r"A particle of mass 0.4 kg hangs from a light elastic string of natural length 0.6 m and modulus 19.6 N. Find the extension in equilibrium.", 2, [r"M1: $\frac{19.6e}{0.6}=0.4g$", r"A1: $0.12$ m"], d=2),
        P(r"The particle is pulled down 0.05 m below equilibrium and released. Show that it moves with simple harmonic motion and find the period.", 4,
          [r"M1: $0.4\ddot{x}=0.4g-\frac{19.6(0.12+x)}{0.6}$", r"A1*: $\ddot{x}=-\frac{245}{3}x$", r"M1: $\frac{2\pi}{\omega}$", r"A1: $0.695$ s"], d=3),
        P(r"Explain why the string stays taut throughout the motion.", 1, [r"B1: Amplitude $0.05<0.12$, the equilibrium extension"], d=3),
        P(r"Find the speed of the particle when it is 0.03 m above the equilibrium position.", 2, [r"M1: $v^2=\omega^2(a^2-x^2)$", r"A1: $0.361$ m s$^{-1}$"], d=3),
    ]),
    # ------------------------------------------------------------------ D2
    Q("D2-18", "d2-transport-allocation", title="An unbalanced allocation", calc=False, parts=[
        P(r"Four tasks must be given to three workers, one each; one task will not be done. Explain how to modify the cost matrix so that the Hungarian algorithm can be used.", 2,
          [r"B1: Add a dummy worker", r"B1: With all costs 0 (or all equal)"], d=2),
        P(r"Explain how to adapt the algorithm if a worker cannot do a particular task.", 1, [r"B1: Replace that cost by a very large number"], d=2),
        P(r"Explain how to adapt the algorithm to maximise a total.", 1, [r"B1: Subtract every entry from the largest entry (or negate)"], d=1),
        P(r"State the number of occupied cells needed in a non-degenerate solution of a $4 \times 5$ transportation problem.", 1, [r"B1: $8$"], d=1),
    ]),
]
