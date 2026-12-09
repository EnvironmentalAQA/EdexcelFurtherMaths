"""More option practice questions (added 2026-12-09): about two per option topic and three for the thinnest
(FP1 inequalities, D1 route problems, D2 flows). Answers were checked with sympy, scipy and networkx; g = 9.8 m s^-2."""
from gen.model import Q, P, T

QUESTIONS = [
    # ================================================================== 3A Further Pure 1
    Q("FP1-31", "fp1-vectors-conics", title="Tangent to a parabola", calc=False, parts=[
        P(r"The parabola $C$ has equation $y^2=12x$. Write down the coordinates of its focus and the equation of its directrix.", 2, [r"B1: Focus $(3, 0)$", r"B1: Directrix $x=-3$"], d=1),
        P(r"Show that the tangent to $C$ at the point $P(3t^2, 6t)$ has equation $ty=x+3t^2$", 3,
          [r"M1: $\frac{dy}{dx}=\frac{6}{y}$ or $\frac{dy}{dt} \div \frac{dx}{dt}=\frac{1}{t}$", r"M1: $y-6t=\frac{1}{t}(x-3t^2)$", r"A1*: $ty=x+3t^2$"], d=2),
        P(r"The tangent at $P$ meets the directrix at $Q$. Given $t=2$, find the coordinates of $Q$ and show that $PQ$ subtends a right angle at the focus.", 4,
          [r"B1: $P=(12, 12)$", r"A1: $Q=\left(-3, \frac{9}{2}\right)$", r"M1: Gradients of $SP$ and $SQ$: $\frac{4}{3}$ and $-\frac{3}{4}$", r"A1*: Product $-1$, so angle $PSQ=90°$"], d=4),
    ]),
    Q("FP1-32", "fp1-vectors-conics", title="Vector product: area and volume", calc=False, parts=[
        P(r"The points $A(1, 0, 1)$, $B(2, 2, 0)$ and $C(0, 1, 3)$ are given. Find $\overrightarrow{AB} \times \overrightarrow{AC}$", 2, [r"M1: $(1, 2, -1)\times(-1, 1, 2)$", r"A1: $5\mathbf{i}-\mathbf{j}+3\mathbf{k}$"], d=1),
        P(r"Find the exact area of triangle $ABC$.", 2, [r"M1: $\frac{1}{2}|\overrightarrow{AB}\times\overrightarrow{AC}|$", r"A1: $\frac{\sqrt{35}}{2}$"], d=2),
        P(r"Find the volume of the tetrahedron $ABCD$, where $D$ is $(1, 1, 1)$.", 3, [r"M1: $\overrightarrow{AD}=(0, 1, 0)$", r"M1: $\frac{1}{6}|\overrightarrow{AD}\cdot(\overrightarrow{AB}\times\overrightarrow{AC})|$", r"A1: $\frac{1}{6}$"], d=3),
    ]),
    Q("FP1-33", "fp1-inequalities-t", title="A rational inequality", calc=False, parts=[
        P(r"Solve $\dfrac{x+1}{x-2}<2$", 4, [r"M1: Collects terms: $\frac{x+1-2(x-2)}{x-2}<0$", r"A1: $\frac{5-x}{x-2}<0$", r"M1: Critical values 2 and 5 with a sign analysis", r"A1: $x<2$ or $x>5$"], d=3),
        P(r"Solve $\dfrac{3}{x+1} \geq x-1$", 4, [r"M1: $\frac{4-x^2}{x+1} \geq 0$", r"A1: Critical values $-2$, $-1$, $2$", r"A1: $x \leq -2$", r"A1: $-1<x \leq 2$"], d=3),
    ]),
    Q("FP1-34", "fp1-inequalities-t", title="The t-substitution in integration", calc=False, parts=[
        P(r"Using $t=\tan\frac{x}{2}$, show that $\displaystyle\int_0^{\frac{\pi}{2}}\frac{1}{1+\sin x}\,dx=\int_0^1\frac{2}{(1+t)^2}\,dt$", 4,
          [r"B1: $\sin x=\frac{2t}{1+t^2}$", r"B1: $dx=\frac{2}{1+t^2}\,dt$", r"M1: Substitutes and simplifies $1+\frac{2t}{1+t^2}=\frac{(1+t)^2}{1+t^2}$", r"A1*: Correct integral with limits 0 and 1"], d=3),
        P(r"Hence evaluate the integral.", 2, [r"M1: $\left[-\frac{2}{1+t}\right]_0^1$", r"A1: $1$"], d=2),
    ]),
    Q("FP1-35", "fp1-inequalities-t", title="Modulus inequalities", calc=False, parts=[
        P(r"Solve $|x-3|>2x$", 3, [r"M1: Considers $x-3>2x$ and $-(x-3)>2x$", r"A1: $x<-3$ and $x<1$", r"A1: $x<1$"], d=3),
        P(r"Sketch $y=|x^2-4|$ and $y=3$ on the same axes, and hence solve $|x^2-4|<3$", 4,
          [r"B1: Correct shape with cusps at $(\pm 2, 0)$ and maximum $(0, 4)$ of the reflected part", r"M1: Solves $x^2-4=\pm 3$", r"A1: Critical values $\pm 1$ and $\pm\sqrt{7}$", r"A1: $-\sqrt{7}<x<-1$ or $1<x<\sqrt{7}$"], d=3, draw=8),
    ]),
    Q("FP1-36", "fp1-taylor-numerical", title="Taylor series about a point", parts=[
        P(r"Find the Taylor series of $\ln x$ about $x=1$, up to and including the term in $(x-1)^3$", 3, [r"M1: Finds derivatives at $x=1$: $1$, $-1$, $2$", r"A1: $(x-1)-\frac{1}{2}(x-1)^2$", r"A1: $+\frac{1}{3}(x-1)^3$"], d=2),
        P(r"Use your series to estimate $\ln 1.1$, and find the percentage error.", 3, [r"M1: Substitutes $x-1=0.1$", r"A1: $0.095333$", r"A1: Error $0.024\%$"], d=3),
    ]),
    Q("FP1-37", "fp1-taylor-numerical", title="Numerical solution of a differential equation", parts=[
        P(r"$\dfrac{dy}{dx}=x+y$, with $y=1$ at $x=0$. Use Euler's method with step $h=0.1$ to estimate $y$ at $x=0.1$", 2, [r"M1: $y_1=1+0.1(0+1)$", r"A1: $1.1$"], d=1),
        P(r"Use the midpoint formula $y_{n+1}=y_{n-1}+2hf(x_n, y_n)$ to estimate $y$ at $x=0.2$", 2, [r"M1: $y_2=1+0.2(0.1+1.1)$", r"A1: $1.24$"], d=2),
        P(r"The exact solution is $y=2\mathrm{e}^x-x-1$. Find the percentage error in your estimate and suggest how it could be reduced.", 2, [r"B1: Exact $1.24281$, error $0.23\%$", r"B1: Use a smaller step length"], d=2),
    ]),
    # ================================================================== 3B Further Statistics 1
    Q("FS1-31", "fs1-distributions", title="Poisson probabilities", parts=[
        P(r"Calls arrive at a helpline at an average rate of 3.5 per 10 minutes. Find the probability of exactly 2 calls in 10 minutes.", 2, [r"M1: $\frac{\mathrm{e}^{-3.5}3.5^2}{2!}$", r"A1: $0.185$"], d=1),
        P(r"Find the probability of at least 5 calls in 10 minutes.", 2, [r"M1: $1-P(X \leq 4)$", r"A1: $0.2746$"], d=1),
        P(r"State two conditions needed for the Poisson model to be suitable.", 2, [r"B1: Calls occur independently / singly", r"B1: At a constant average rate"], d=1),
    ]),
    Q("FS1-32", "fs1-distributions", title="Geometric and negative binomial", parts=[
        P(r"The probability that a basketball player scores from a shot is 0.2. Find the probability that her first score is on her 4th shot.", 2, [r"M1: $0.8^3 \times 0.2$", r"A1: $0.1024$"], d=1),
        P(r"Find the probability that she needs more than 5 shots to score.", 2, [r"M1: $0.8^5$", r"A1: $0.328$"], d=2),
        P(r"Find the mean and variance of the number of shots until her first score.", 2, [r"B1: Mean $5$", r"B1: Variance $\frac{0.8}{0.2^2}=20$"], d=2),
        P(r"Find the probability that her third score is on her 7th shot.", 2, [r"M1: $\binom{6}{2}0.2^3 0.8^4$", r"A1: $0.0492$"], d=3),
    ]),
    Q("FS1-33", "fs1-hypothesis", title="A Poisson hypothesis test", parts=[
        P(r"A shop sells a mean of 4 umbrellas per hour. On a rainy morning it sells 9 in an hour. Test, at the 5% level, whether the rate of sales has increased.", 5,
          [r"B1: $H_0: \lambda=4$, $H_1: \lambda>4$", r"M1: $X \sim \mathrm{Po}(4)$", r"A1: $P(X \geq 9)=0.0214$", r"M1: Compares with 0.05", r"A1: Reject $H_0$: evidence that the rate of sales has increased"], d=2),
        P(r"Find the critical region for this test.", 2, [r"M1: $P(X \geq 8)=0.0511$, $P(X \geq 9)=0.0214$", r"A1: $X \geq 9$"], d=3),
    ]),
    Q("FS1-34", "fs1-hypothesis", title="Type I and Type II errors", parts=[
        P(r"A test of $H_0: \lambda=5$ against $H_1: \lambda<5$ uses $X \sim \mathrm{Po}(\lambda)$ at the 5% level. Find the critical region.", 2, [r"M1: $P(X \leq 1)=0.0404$, $P(X \leq 2)=0.1247$", r"A1: $X \leq 1$"], d=2),
        P(r"State the probability of a Type I error.", 1, [r"B1: $0.0404$"], d=1),
        P(r"Given that in fact $\lambda=2$, find the probability of a Type II error and the power of the test.", 3, [r"M1: $P(X \geq 2 \mid \lambda=2)$", r"A1: Type II $0.594$", r"A1: Power $0.406$"], d=3),
    ]),
    Q("FS1-35", "fs1-chi-clt", title="Goodness of fit: a fair die", parts=[
        P(r"A die is rolled 120 times. The frequencies of 1 to 6 are 15, 22, 18, 25, 17 and 23. Test, at the 5% level, whether the die is fair.", 6,
          [r"B1: $H_0$: the die is fair (uniform distribution)", r"B1: Expected frequencies all 20", r"M1: $\sum\frac{(O-E)^2}{E}$", r"A1: $3.8$", r"B1: $\nu=5$, critical value $11.070$", r"A1: $3.8<11.070$: no evidence that the die is biased"], d=2),
    ]),
    Q("FS1-36", "fs1-chi-clt", title="Central limit theorem", parts=[
        P(r"A random variable has mean 4 and variance 9. A random sample of 50 observations is taken. Use the central limit theorem to find the approximate probability that the sample mean exceeds 4.5", 4,
          [r"M1: $\bar{X} \approx N\left(4, \frac{9}{50}\right)$", r"M1: Standardises: $z=\frac{0.5}{3/\sqrt{50}}$", r"A1: $z=1.18$", r"A1: $0.119$"], d=2),
        P(r"Explain why the central limit theorem is needed here.", 1, [r"B1: The distribution of the variable is not known to be normal, but $n$ is large"], d=2),
    ]),
    # ================================================================== 3C Further Mechanics 1
    Q("FM1-31", "fm1-momentum", title="Impulse as a vector", parts=[
        P(r"A ball of mass 0.2 kg hits a wall at right angles at 15 m s$^{-1}$ and rebounds at 10 m s$^{-1}$. Find the magnitude of the impulse on the ball.", 2, [r"M1: $0.2(10-(-15))$", r"A1: $5$ N s"], d=1),
        P(r"A particle of mass 0.5 kg moving with velocity $(3\mathbf{i}+4\mathbf{j})$ m s$^{-1}$ receives an impulse of $(2\mathbf{i}-6\mathbf{j})$ N s. Find its new speed.", 3,
          [r"M1: $0.5\mathbf{v}-0.5(3\mathbf{i}+4\mathbf{j})=2\mathbf{i}-6\mathbf{j}$", r"A1: $\mathbf{v}=7\mathbf{i}-8\mathbf{j}$", r"A1: $\sqrt{113}=10.6$ m s$^{-1}$"], d=2),
    ]),
    Q("FM1-32", "fm1-momentum", title="Coalescing particles", calc=False, parts=[
        P(r"A particle of mass 3 kg moving at 4 m s$^{-1}$ collides with a particle of mass 2 kg moving at 1 m s$^{-1}$ in the opposite direction. They coalesce. Find their common velocity.", 3, [r"M1: Conservation of momentum", r"A1: $12-2=5v$", r"A1: $2$ m s$^{-1}$ in the original direction of the 3 kg particle"], d=1),
        P(r"Find the kinetic energy lost in the collision.", 2, [r"M1: $(24+1)-10$", r"A1: $15$ J"], d=2),
    ]),
    Q("FM1-33", "fm1-work-energy", title="Power and maximum speed", parts=[
        P(r"A car of mass 1000 kg has an engine working at 30 kW. The resistance to motion is a constant 600 N. Find the maximum speed on a level road.", 2, [r"M1: $\frac{30000}{v}=600$", r"A1: $50$ m s$^{-1}$"], d=1),
        P(r"Find the acceleration on the level road when the speed is 20 m s$^{-1}$", 2, [r"M1: $\frac{30000}{20}-600=1000a$", r"A1: $0.9$ m s$^{-2}$"], d=2),
        P(r"The car climbs a hill inclined at $\alpha$ to the horizontal, where $\sin\alpha=\frac{1}{20}$. Find the maximum speed up the hill.", 3, [r"M1: Driving force $=600+1000g\sin\alpha$", r"A1: $1090$ N", r"A1: $27.5$ m s$^{-1}$"], d=3),
    ]),
    Q("FM1-34", "fm1-work-energy", title="Energy on a rough slope and an elastic string", parts=[
        P(r"A particle of mass 2 kg is projected up a line of greatest slope of a rough plane inclined at $30°$ with speed 8 m s$^{-1}$. The coefficient of friction is 0.25. Use the work–energy principle to find how far it travels up the plane before coming to rest.", 5,
          [r"M1: Friction $0.25 \times 2g\cos 30°$", r"M1: Work–energy equation with three terms", r"A1: $\frac{1}{2}(2)(64)=2g\sin 30° \, d+0.25(2g\cos 30°)d$", r"M1: Solves for $d$", r"A1: $4.56$ m"], d=3),
        P(r"A light elastic string of natural length 0.8 m and modulus 40 N has a particle of mass 2 kg hanging in equilibrium at its end. Find the extension and the elastic potential energy stored.", 3,
          [r"M1: $2g=\frac{40x}{0.8}$", r"A1: $x=0.392$ m", r"A1: EPE $\frac{40(0.392)^2}{2(0.8)}=3.84$ J"], d=2),
    ]),
    Q("FM1-35", "fm1-collisions", title="Direct impact with restitution", calc=False, parts=[
        P(r"Sphere $A$ of mass 2 kg moving at 5 m s$^{-1}$ collides directly with sphere $B$ of mass 3 kg at rest. The coefficient of restitution is 0.5. Find the speeds after the collision.", 5,
          [r"M1: Conservation of momentum: $10=2v_A+3v_B$", r"M1: Newton's law of restitution: $v_B-v_A=2.5$", r"A1: Correct equations", r"A1: $v_A=0.5$ m s$^{-1}$", r"A1: $v_B=3$ m s$^{-1}$"], d=2),
        P(r"Find the kinetic energy lost.", 2, [r"M1: $25-(0.25+13.5)$", r"A1: $11.25$ J"], d=2),
    ]),
    Q("FM1-36", "fm1-collisions", title="Oblique impact with a wall", parts=[
        P(r"A smooth ball moving at 10 m s$^{-1}$ hits a smooth vertical wall, its direction making $60°$ with the wall. The coefficient of restitution is 0.5. Find the speed of the ball after impact.", 4,
          [r"B1: Parallel component $10\cos 60°=5$ unchanged", r"M1: Perpendicular component $0.5 \times 10\sin 60°=4.33$", r"M1: Combines components", r"A1: $6.61$ m s$^{-1}$"], d=3),
        P(r"Find the angle between the ball's new direction and the wall.", 2, [r"M1: $\tan\theta=\frac{4.33}{5}$", r"A1: $40.9°$"], d=2),
    ]),
    # ================================================================== 3D Decision 1
    Q("D1-31", "d1-algorithms-graphs", title="First-fit decreasing bin packing", parts=[
        P(r"Items of size 8, 3, 12, 5, 9, 7, 4 are packed into bins of size 15. Use the first-fit decreasing algorithm to pack the items.", 3,
          [r"M1: Sorts into order 12, 9, 8, 7, 5, 4, 3", r"A1: Bins: [12, 3], [9, 5], [8, 7]", r"A1: [4]"], d=1),
        P(r"Find a lower bound for the number of bins and explain whether your packing is optimal.", 2, [r"M1: $\frac{48}{15}=3.2$, so 4 bins", r"A1: 4 bins used, so the packing is optimal"], d=2),
    ]),
    Q("D1-32", "d1-algorithms-graphs", title="Dijkstra's algorithm", parts=[
        P(r"The table gives the lengths of the arcs of a network. Use Dijkstra's algorithm to find the shortest route from $A$ to $G$ and its length.", 6,
          [r"M1: Correct use of Dijkstra with working values", r"A1: Final values $B$ 6, $C$ 4, $D$ 11, $E$ 10", r"A1: $F$ 15, $G$ 17", r"M1: Traces back from $G$", r"A1: Route $ACBDFG$", r"A1: Length 17"], d=2,
          figs=[T(["Arc", "AB", "AC", "BC", "BD", "CD", "CE", "DE", "DF", "EF", "EG", "FG"], [["Length", "7", "4", "2", "5", "8", "6", "3", "4", "7", "9", "2"]])]),
        P(r"Explain why Dijkstra's algorithm cannot be used if some arc weights are negative.", 1, [r"B1: A permanent label might later be improved by a negative arc, so labels would not be final"], d=3),
    ]),
    Q("D1-33", "d1-route", title="Route inspection with two odd vertices", parts=[
        P(r"Using the network of the table, whose arcs have total length 57, find the length of the shortest route that traverses every arc and returns to $A$.", 4,
          [r"M1: Identifies odd vertices", r"A1: $B$ and $F$", r"M1: Shortest route $BDF=9$", r"A1: $57+9=66$"], d=2,
          figs=[T(["Arc", "AB", "AC", "BC", "BD", "CD", "CE", "DE", "DF", "EF", "EG", "FG"], [["Length", "7", "4", "2", "5", "8", "6", "3", "4", "7", "9", "2"]])]),
        P(r"State which arcs are traversed twice.", 1, [r"B1: $BD$ and $DF$"], d=1),
        P(r"If the route may start and finish at different vertices, state where it should start and finish and its length.", 2, [r"B1: Start at $B$ and finish at $F$ (or vice versa)", r"B1: Length 57"], d=2),
    ]),
    Q("D1-34", "d1-route", title="Travelling salesperson bounds", parts=[
        P(r"The table shows the distances between five towns. Use the nearest neighbour algorithm starting at $A$ to find an upper bound for the travelling salesperson problem.", 3,
          [r"M1: Nearest neighbour from $A$", r"A1: $ACEDBA$", r"A1: $46$"], d=2,
          figs=[T(["", "A", "B", "C", "D", "E"], [["A", "–", "12", "8", "15", "10"], ["B", "12", "–", "9", "7", "14"], ["C", "8", "9", "–", "11", "6"], ["D", "15", "7", "11", "–", "13"], ["E", "10", "14", "6", "13", "–"]])]),
        P(r"By deleting $A$, find a lower bound.", 4,
          [r"M1: Minimum spanning tree on $B$, $C$, $D$, $E$", r"A1: $BD$, $BC$, $CE$: weight 22", r"M1: Adds the two shortest arcs from $A$: $8+10$", r"A1: $40$"], d=3),
        P(r"Write down an interval within which the optimal tour length lies.", 1, [r"B1: $40 \leq$ optimal $\leq 46$"], d=1),
    ]),
    Q("D1-35", "d1-route", title="Route inspection with four odd vertices", parts=[
        P(r"The table gives the arcs of a network with total length 55. Find the length of the shortest closed route that traverses every arc, showing all pairings of the odd vertices.", 5,
          [r"M1: Odd vertices $A$, $B$, $E$, $F$", r"M1: Considers all three pairings", r"A1: $AB+EF=11$, $AE+BF=22$, $AF+BE=22$", r"A1: Repeat $AB$ and $EF$", r"A1: $66$"], d=3,
          figs=[T(["Arc", "AB", "AC", "AD", "BC", "BE", "CE", "CF", "DF", "EF"], [["Length", "6", "9", "5", "4", "7", "3", "6", "10", "5"]])]),
        P(r"The route must start at $A$ but may finish anywhere. Find the shortest route length and where it finishes.", 2, [r"M1: Repeats the shortest path between two of $B$, $E$, $F$: $EF=5$", r"A1: $60$, finishing at $B$"], d=3),
    ]),
    Q("D1-36", "d1-cpa-lp", title="Critical path analysis", parts=[
        P(r"The table shows the activities in a project, with durations in days. Find the early and late event times, the critical activities and the minimum completion time.", 6,
          [r"M1: Forward pass", r"A1: Early times correct, finishing at 19", r"M1: Backward pass", r"A1: Late times correct", r"A1: Critical activities $A$, $C$, $F$, $H$", r"A1: 19 days"], d=3,
          figs=[T(["Activity", "A", "B", "C", "D", "E", "F", "G", "H"], [["Duration", "4", "6", "3", "5", "4", "7", "2", "5"], ["Preceded by", "–", "–", "A", "A", "B, C", "B, C", "D, E", "F"]])]),
        P(r"Find the total float on activities $D$ and $G$.", 2, [r"B1: $D$: $17-4-5=8$", r"B1: $G$: $19-11-2=6$"], d=2),
    ]),
    Q("D1-37", "d1-cpa-lp", title="Linear programming graphically", calc=False, parts=[
        P(r"Maximise $P=3x+2y$ subject to $x+y \leq 8$, $2x+y \leq 12$, $x+3y \leq 18$, $x, y \geq 0$. Draw the feasible region and find the optimal vertex.", 6,
          [r"B1: Two lines drawn correctly", r"B1: Third line drawn and feasible region identified", r"M1: Objective line or vertex testing", r"A1: Vertices $(6, 0)$, $(4, 4)$, $(3, 5)$, $(0, 6)$", r"A1: $P=20$", r"A1: At $x=4$, $y=4$"], d=2, draw=12),
        P(r"Find the range of values of $k$ for which $P=kx+2y$ is also maximised at $(4, 4)$.", 3, [r"M1: Compares gradient $-\frac{k}{2}$ with $-1$ and $-2$", r"A1: $2 \leq k$", r"A1: $k \leq 4$"], d=4),
    ]),
    # ================================================================== 4A Further Pure 2
    Q("FP2-31", "fp2-number-groups", title="Euclid and congruences", calc=False, parts=[
        P(r"Use the Euclidean algorithm to find the highest common factor of 1071 and 462", 3, [r"M1: $1071=2 \times 462+147$", r"M1: $462=3 \times 147+21$; $147=7 \times 21$", r"A1: HCF $21$"], d=1),
        P(r"Hence find integers $a$ and $b$ such that $1071a+462b=21$", 3, [r"M1: Works backwards: $21=462-3 \times 147$", r"M1: $=462-3(1071-2 \times 462)$", r"A1: $a=-3$, $b=7$"], d=3),
        P(r"Solve $7x \equiv 3$ (mod 12)", 2, [r"M1: Inverse of 7 mod 12 is 7", r"A1: $x \equiv 9$ (mod 12)"], d=2),
    ]),
    Q("FP2-32", "fp2-number-groups", title="A group of order 4", calc=False, parts=[
        P(r"Show that $G=\{1, 3, 5, 7\}$ under multiplication modulo 8 forms a group.", 4,
          [r"M1: Cayley table", r"A1: Closed", r"B1: Identity 1; each element is self-inverse", r"B1: Associativity of multiplication"], d=2),
        P(r"State the order of each element and name a group to which $G$ is isomorphic.", 2, [r"B1: 1 has order 1; 3, 5, 7 have order 2", r"B1: The Klein four-group (not cyclic)"], d=2),
        P(r"Explain, using Lagrange's theorem, why $G$ has no subgroup of order 3", 1, [r"B1: 3 does not divide 4"], d=2),
    ]),
    Q("FP2-33", "fp2-complex-matrices", title="A transformation of the complex plane", calc=False, parts=[
        P(r"The transformation $w=\dfrac{1}{z}$, $z \neq 0$, maps the circle $|z-1|=1$ (excluding the origin) onto a line in the $w$-plane. Find the equation of the line.", 5,
          [r"M1: $z=\frac{1}{w}$ substituted", r"M1: $|1-w|=|w|$", r"A1: Locus is the perpendicular bisector of 0 and 1", r"M1: Interprets in Cartesian form", r"A1: $u=\frac{1}{2}$"], d=4),
        P(r"Find the image of the point $z=1+\mathrm{i}$", 1, [r"B1: $\frac{1}{2}-\frac{1}{2}\mathrm{i}$"], d=1),
    ]),
    Q("FP2-34", "fp2-complex-matrices", title="Eigenvalues and diagonalisation", calc=False, parts=[
        P(r"$\mathbf{A}=\begin{pmatrix}4 & 1 \\ 2 & 3\end{pmatrix}$. Find the eigenvalues and corresponding eigenvectors of $\mathbf{A}$.", 5,
          [r"M1: $\lambda^2-7\lambda+10=0$", r"A1: $\lambda=2, 5$", r"M1: Solves $(\mathbf{A}-\lambda\mathbf{I})\mathbf{x}=\mathbf{0}$", r"A1: $\lambda=2$: $\begin{pmatrix}1 \\ -2\end{pmatrix}$", r"A1: $\lambda=5$: $\begin{pmatrix}1 \\ 1\end{pmatrix}$"], d=2),
        P(r"Write down matrices $\mathbf{P}$ and $\mathbf{D}$ such that $\mathbf{A}=\mathbf{PDP}^{-1}$", 2, [r"B1: $\mathbf{P}=\begin{pmatrix}1 & 1 \\ -2 & 1\end{pmatrix}$", r"B1: $\mathbf{D}=\begin{pmatrix}2 & 0 \\ 0 & 5\end{pmatrix}$ (consistent order)"], d=2),
        P(r"Use the Cayley–Hamilton theorem to express $\mathbf{A}^{-1}$ in the form $p\mathbf{A}+q\mathbf{I}$", 2, [r"M1: $\mathbf{A}^2-7\mathbf{A}+10\mathbf{I}=\mathbf{0}$, multiplied by $\mathbf{A}^{-1}$", r"A1: $\mathbf{A}^{-1}=\frac{7}{10}\mathbf{I}-\frac{1}{10}\mathbf{A}$"], d=3),
    ]),
    Q("FP2-35", "fp2-calculus-recurrence", title="A reduction formula", calc=False, parts=[
        P(r"$I_n=\displaystyle\int_0^1 x^n\mathrm{e}^x\,dx$. Show that $I_n=\mathrm{e}-nI_{n-1}$ for $n \geq 1$", 3, [r"M1: Integrates by parts with $u=x^n$", r"A1: $[x^n\mathrm{e}^x]_0^1-n\int_0^1 x^{n-1}\mathrm{e}^x\,dx$", r"A1*: $\mathrm{e}-nI_{n-1}$"], d=2),
        P(r"Hence find the exact value of $I_3$", 3, [r"B1: $I_0=\mathrm{e}-1$", r"M1: $I_1=1$, $I_2=\mathrm{e}-2$", r"A1: $I_3=6-2\mathrm{e}$"], d=3),
    ]),
    Q("FP2-36", "fp2-calculus-recurrence", title="Recurrence relations", calc=False, parts=[
        P(r"Solve the recurrence relation $u_{n+2}=5u_{n+1}-6u_n$ with $u_0=1$ and $u_1=4$", 4, [r"M1: Auxiliary equation $r^2-5r+6=0$", r"A1: $u_n=A(2^n)+B(3^n)$", r"M1: $A+B=1$, $2A+3B=4$", r"A1: $u_n=2(3^n)-2^n$"], d=2),
        P(r"Solve $u_{n+1}=2u_n+3$ with $u_0=1$", 3, [r"M1: Complementary solution $A(2^n)$ and particular solution $-3$", r"M1: Uses $u_0=1$", r"A1: $u_n=4(2^n)-3$"], d=2),
    ]),
    # ================================================================== 4B Further Statistics 2
    Q("FS2-31", "fs2-regression", title="Regression and residuals", parts=[
        P(r"For 8 pairs of data, $\sum x=40$, $\sum y=96$, $\sum x^2=240$, $\sum xy=540$ and $\sum y^2=1250$. Find $S_{xx}$, $S_{xy}$ and the regression line of $y$ on $x$.", 4,
          [r"B1: $S_{xx}=40$", r"B1: $S_{xy}=60$", r"M1: $b=\frac{60}{40}=1.5$, $a=12-1.5(5)$", r"A1: $y=4.5+1.5x$"], d=2),
        P(r"Find the product moment correlation coefficient and the residual sum of squares.", 3, [r"B1: $S_{yy}=98$", r"B1: $r=0.958$", r"B1: RSS $=98-\frac{60^2}{40}=8$"], d=3),
    ]),
    Q("FS2-32", "fs2-regression", title="Spearman's rank correlation", parts=[
        P(r"Two judges rank 8 entries in a competition and $\sum d^2=10$. Calculate Spearman's rank correlation coefficient.", 2, [r"M1: $1-\frac{6 \times 10}{8(64-1)}$", r"A1: $0.881$"], d=1),
        P(r"Test, at the 5% level, whether there is positive agreement between the judges. The critical value is 0.6429", 3,
          [r"B1: $H_0: \rho=0$, $H_1: \rho>0$", r"M1: Compares 0.881 with 0.6429", r"A1: Reject $H_0$: evidence of positive agreement between the judges"], d=2),
        P(r"Explain why Spearman's coefficient is used rather than the product moment correlation coefficient.", 1, [r"B1: The data are ranks (not measurements from a bivariate normal distribution)"], d=1),
    ]),
    Q("FS2-33", "fs2-continuous", title="A quadratic probability density function", calc=False, parts=[
        P(r"$X$ has probability density function $f(x)=kx(4-x)$ for $0 \leq x \leq 4$ and 0 otherwise. Show that $k=\frac{3}{32}$", 2, [r"M1: $k\int_0^4(4x-x^2)\,dx=1$", r"A1*: $k \times \frac{32}{3}=1$"], d=1),
        P(r"State $E(X)$, giving a reason, and find $\mathrm{Var}(X)$.", 4, [r"B1: $E(X)=2$ by symmetry", r"M1: $E(X^2)=\frac{3}{32}\int_0^4(4x^3-x^4)\,dx$", r"A1: $E(X^2)=4.8$", r"A1: $\mathrm{Var}(X)=0.8$"], d=2),
        P(r"Find $P(X<1)$", 2, [r"M1: $\frac{3}{32}\left[2x^2-\frac{1}{3}x^3\right]_0^1$", r"A1: $\frac{5}{32}$"], d=2),
    ]),
    Q("FS2-34", "fs2-continuous", title="From a cumulative distribution function", parts=[
        P(r"$X$ has cumulative distribution function $F(x)=\frac{x^3}{27}$ for $0 \leq x \leq 3$. Find the median of $X$.", 2, [r"M1: $\frac{x^3}{27}=0.5$", r"A1: $2.38$"], d=1),
        P(r"Find the probability density function and $E(X)$.", 3, [r"B1: $f(x)=\frac{x^2}{9}$, $0 \leq x \leq 3$", r"M1: $\int_0^3\frac{x^3}{9}\,dx$", r"A1: $E(X)=2.25$"], d=2),
        P(r"State the mode and comment on the skewness of the distribution.", 2, [r"B1: Mode 3", r"B1: Mean < median < mode, so negative skew"], d=2),
    ]),
    Q("FS2-35", "fs2-estimation", title="A t confidence interval", parts=[
        P(r"A random sample of 10 values from a normal distribution has $\sum x=52$ and $\sum x^2=290$. Find unbiased estimates of the mean and variance.", 3, [r"B1: $\bar{x}=5.2$", r"M1: $s^2=\frac{290-10(5.2)^2}{9}$", r"A1: $2.18$"], d=1),
        P(r"Find a 95% confidence interval for the population mean.", 4, [r"B1: $t_9=2.262$", r"M1: $5.2 \pm 2.262\sqrt{\frac{2.178}{10}}$", r"A1: $4.14$", r"A1: $6.26$"], d=3),
    ]),
    Q("FS2-36", "fs2-estimation", title="Comparing variances with the F-distribution", parts=[
        P(r"Two independent samples from normal populations give $s_1^2=12.5$ ($n_1=10$) and $s_2^2=4.8$ ($n_2=8$). Test, at the 5% level, whether the variance of population 1 is greater than that of population 2", 5,
          [r"B1: $H_0: \sigma_1^2=\sigma_2^2$, $H_1: \sigma_1^2>\sigma_2^2$", r"M1: $F=\frac{12.5}{4.8}$", r"A1: $2.60$", r"B1: Critical value $F_{9, 7}=3.68$", r"A1: $2.60<3.68$: insufficient evidence that the variance of population 1 is greater"], d=3),
        P(r"State an assumption needed for this test.", 1, [r"B1: The populations are normally distributed (and the samples independent)"], d=1),
    ]),
    # ================================================================== 4C Further Mechanics 2
    Q("FM2-31", "fm2-circular", title="A conical pendulum", parts=[
        P(r"A particle of mass 0.2 kg is attached to a light inextensible string of length 0.5 m. It moves in a horizontal circle with the string at $30°$ to the vertical. Find the tension in the string.", 2, [r"M1: $T\cos 30°=0.2g$", r"A1: $2.26$ N"], d=1),
        P(r"Find the angular speed of the particle.", 3, [r"M1: $T\sin 30°=0.2\omega^2r$", r"B1: $r=0.5\sin 30°=0.25$", r"A1: $\omega=4.76$ rad s$^{-1}$"], d=2),
    ]),
    Q("FM2-32", "fm2-circular", title="Motion in a vertical circle", parts=[
        P(r"A particle of mass 0.5 kg is attached to a light inextensible string of length 0.8 m and moves in a vertical circle. Find the least speed at the lowest point for complete circles.", 4,
          [r"M1: At the top $T \geq 0$: $v^2 \geq gr$", r"M1: Energy: $u^2=v^2+4gr$", r"A1: $u^2 \geq 5gr$", r"A1: $6.26$ m s$^{-1}$"], d=3),
        P(r"Given the speed at the lowest point is 7 m s$^{-1}$, find the tension at the highest point.", 3, [r"M1: $v^2=49-4(9.8)(0.8)=17.64$", r"M1: $T+0.5g=\frac{0.5 \times 17.64}{0.8}$", r"A1: $6.13$ N"], d=3),
    ]),
    Q("FM2-33", "fm2-centres-mass", title="A lamina with a square removed", parts=[
        P(r"A uniform rectangular lamina $OABC$ has $OA=6$ cm and $OC=4$ cm. A square of side 2 cm is removed from the corner at $B$. Taking $O$ as origin with $OA$ along the $x$-axis, find the centre of mass of the remaining lamina.", 5,
          [r"M1: Areas 24, 4, 20", r"M1: Moments: $24(3)-4(5)=20\bar{x}$", r"A1: $\bar{x}=2.6$", r"M1: $24(2)-4(3)=20\bar{y}$", r"A1: $\bar{y}=1.8$"], d=2),
        P(r"The lamina is suspended freely from $O$. Find the angle between $OA$ and the vertical.", 2, [r"M1: $\tan\theta=\frac{1.8}{2.6}$", r"A1: $34.7°$"], d=3),
    ]),
    Q("FM2-34", "fm2-centres-mass", title="Centre of mass of a solid of revolution", calc=False, parts=[
        P(r"The region under $y=x^2$ for $0 \leq x \leq 2$ is rotated through $2\pi$ about the $x$-axis to form a uniform solid. Find the distance of its centre of mass from the origin.", 5,
          [r"M1: $\bar{x}=\frac{\int \pi x y^2\,dx}{\int \pi y^2\,dx}$", r"M1: $\int_0^2 x^5\,dx=\frac{32}{3}$", r"A1: $\int_0^2 x^4\,dx=\frac{32}{5}$", r"M1: Divides", r"A1: $\frac{5}{3}$"], d=3),
        P(r"State the position of the centre of mass of a uniform solid hemisphere of radius $r$.", 1, [r"B1: On the axis, $\frac{3r}{8}$ from the plane face"], d=1),
    ]),
    Q("FM2-35", "fm2-dynamics", title="Force varying with time", parts=[
        P(r"A particle of mass 0.5 kg starts from rest at the origin and moves along a line under a force of $3\mathrm{e}^{-t}$ N. Find its velocity at time $t$ and its limiting speed.", 4,
          [r"M1: $0.5\frac{dv}{dt}=3\mathrm{e}^{-t}$", r"A1: $v=-6\mathrm{e}^{-t}+c$", r"A1: $v=6(1-\mathrm{e}^{-t})$", r"B1: Limiting speed 6 m s$^{-1}$"], d=2),
        P(r"Find the distance travelled in the first 2 seconds.", 3, [r"M1: $x=6t+6\mathrm{e}^{-t}+c$", r"M1: $c=-6$", r"A1: $6.81$ m"], d=3),
    ]),
    Q("FM2-36", "fm2-dynamics", title="Resistance depending on speed", parts=[
        P(r"A boat of mass 1 tonne moves with its engine off. The water resistance is $20v^2$ N. Using $v\dfrac{dv}{dx}$, show that $v=30\mathrm{e}^{-0.02x}$ if its initial speed is 30 m s$^{-1}$", 4,
          [r"M1: $1000v\frac{dv}{dx}=-20v^2$", r"M1: Separates: $\int\frac{1}{v}\,dv=-0.02\int dx$", r"A1: $\ln v=-0.02x+c$", r"A1*: $v=30\mathrm{e}^{-0.02x}$"], d=3),
        P(r"Find the distance travelled as the speed falls to 10 m s$^{-1}$", 2, [r"M1: $10=30\mathrm{e}^{-0.02x}$", r"A1: $50\ln 3=54.9$ m"], d=2),
    ]),
    # ================================================================== 4D Decision 2
    Q("D2-31", "d2-transport-allocation", title="Transportation problem", parts=[
        P(r"Three depots $A$, $B$ and $C$ supply 30, 40 and 30 units; three shops $X$, $Y$ and $Z$ need 20, 50 and 30 units. The unit costs (£) are given. Use the north-west corner method to find an initial solution and its cost.", 3,
          [r"M1: North-west corner method", r"A1: $AX$ 20, $AY$ 10, $BY$ 40, $CY$ 0, $CZ$ 30", r"A1: £700"], d=2,
          figs=[T(["", "X", "Y", "Z"], [["A", "5", "8", "6"], ["B", "4", "7", "9"], ["C", "6", "5", "8"]])]),
        P(r"Explain why a zero is placed in one cell of the initial solution.", 1, [r"B1: A non-degenerate solution needs $m+n-1=5$ occupied cells"], d=3),
        P(r"The optimal solution costs £550. Show that the allocation $AZ$ 30, $BX$ 20, $BY$ 20, $CY$ 30 achieves this.", 2, [r"M1: $180+80+140+150$", r"A1: £550, meeting all supplies and demands"], d=2),
    ]),
    Q("D2-32", "d2-transport-allocation", title="The Hungarian algorithm", parts=[
        P(r"Four workers are to be allocated to four tasks. The table shows the times (minutes). Use the Hungarian algorithm to find the allocation that minimises the total time.", 6,
          [r"M1: Reduces rows", r"M1: Reduces columns", r"A1: Correct reduced matrix", r"M1: Covers zeros and augments if needed", r"A1: $W_1$–$T_2$, $W_2$–$T_1$, $W_3$–$T_3$, $W_4$–$T_4$", r"A1: 37 minutes"], d=3,
          figs=[T(["", "T1", "T2", "T3", "T4"], [["W1", "14", "9", "12", "15"], ["W2", "11", "10", "13", "12"], ["W3", "13", "12", "9", "14"], ["W4", "10", "13", "11", "8"]])]),
        P(r"Explain how the algorithm is adapted to maximise a total.", 1, [r"B1: Subtract every entry from the largest entry, then minimise"], d=2),
    ]),
    Q("D2-33", "d2-flows", title="Maximum flow", parts=[
        P(r"The table gives the capacities of the arcs of a directed network. Find the value of the cut separating $\{S, A, B\}$ from $\{C, D, T\}$.", 2, [r"M1: Arcs $AC$, $BC$, $BD$", r"A1: $8+4+9=21$"], d=2,
          figs=[T(["Arc", "SA", "SB", "AB", "AC", "BC", "BD", "CT", "DC", "DT"], [["Capacity", "12", "10", "3", "8", "4", "9", "10", "2", "8"]])]),
        P(r"Find a maximum flow and prove that it is maximal.", 5,
          [r"M1: Flow-augmenting routes", r"A1: e.g. $SACT$ 8, $SBDT$ 8, $SBCT$ 2", r"A1: Flow of 18", r"M1: Cut through $CT$ and $DT$", r"A1: Cut value 18 = flow, so maximal"], d=3),
    ]),
    Q("D2-34", "d2-flows", title="Lower capacities and vertex restrictions", parts=[
        P(r"Explain how a vertex $V$ with a maximum throughput of 12 is represented in a flow network.", 2, [r"B1: Replace $V$ with $V_1$ and $V_2$ joined by an arc $V_1V_2$", r"B1: Capacity 12 on $V_1V_2$; arcs in go to $V_1$, arcs out leave $V_2$"], d=2),
        P(r"An arc $AB$ has lower capacity 3 and upper capacity 8. In a cut from $\{S, A\}$ to $\{B, T\}$ the arc $BA$ goes backwards across the cut. State the contribution of each arc to the cut's value.", 2,
          [r"B1: Forward arc $AB$: upper capacity 8", r"B1: Backward arc $BA$: minus its lower capacity"], d=4),
    ]),
    Q("D2-35", "d2-flows", title="Supersources and supersinks", parts=[
        P(r"A network has sources $S_1$ (supplying up to 15) and $S_2$ (up to 20), and sinks $T_1$ and $T_2$. Explain how to convert it to a network with a single source and sink.", 3,
          [r"B1: Add supersource $S$ with arcs $SS_1$ and $SS_2$", r"B1: Capacities 15 and 20", r"B1: Add supersink $T$ with arcs $T_1T$ and $T_2T$ of capacity at least the flow into each sink"], d=2),
        P(r"State the maximum flow–minimum cut theorem.", 1, [r"B1: The value of the maximum flow equals the value of the minimum cut"], d=1),
    ]),
    Q("D2-36", "d2-games-dp", title="A mixed-strategy game", parts=[
        P(r"Player $R$'s pay-off matrix is shown. Show that the game has no stable solution.", 3, [r"M1: Row minima $-1$, $-2$; column maxima $3$, $4$, $2$", r"A1: Maximin $-1$, minimax $2$", r"A1: $-1 \neq 2$, so no saddle point"], d=2,
          figs=[T(["", "C1", "C2", "C3"], [["R1", "3", "-1", "2"], ["R2", "-2", "4", "1"]])]),
        P(r"Find the optimal strategy for player $R$ and the value of the game.", 5,
          [r"M1: Expected pay-offs $5p-2$, $4-5p$, $1+p$", r"M1: Graph or intersection of the lowest lines", r"A1: $5p-2=4-5p$", r"A1: Play $R_1$ with probability $0.6$", r"A1: Value 1"], d=3),
    ]),
    Q("D2-37", "d2-games-dp", title="Dynamic programming", parts=[
        P(r"The table gives the costs of the arcs in a staged network from $S$ to $T$. Use dynamic programming, working backwards from $T$, to find the minimum cost route.", 6,
          [r"M1: Stage 1 values: $D$ 6, $E$ 4, $F$ 3", r"A1: Correct stage 1", r"M1: Stage 2: $A=\min(10, 11)$, $B=\min(12, 9, 11)$, $C=\min(7, 7)$", r"A1: $A$ 10, $B$ 9, $C$ 7", r"M1: Stage 3: $\min(15, 12, 13)$", r"A1: $SBET$, cost 12"], d=3,
          figs=[T(["Arc", "SA", "SB", "SC", "AD", "AE", "BD", "BE", "BF", "CE", "CF", "DT", "ET", "FT"], [["Cost", "5", "3", "6", "4", "7", "6", "5", "8", "3", "4", "6", "4", "3"]])]),
        P(r"Explain how the method changes for a minimax problem.", 1, [r"B1: At each stage use the maximum of the arc value and the next stage's value, then choose the minimum"], d=3),
    ]),
]
