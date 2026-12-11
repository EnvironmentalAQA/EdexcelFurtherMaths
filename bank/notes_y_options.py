"""In-depth notes for the optional papers: method explained and a further worked example."""
from bank.notes_y_core import D

NOTES = [
    D("fp1-vectors-conics", [
        r"Vector product $\mathbf{a}\times\mathbf{b}$ is perpendicular to both; $|\mathbf{a}\times\mathbf{b}|=|\mathbf{a}||\mathbf{b}|\sin\theta$ = area of the parallelogram. Triangle area $\tfrac12|\mathbf{a}\times\mathbf{b}|$. Scalar triple product $\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c})$ = volume of the parallelepiped; tetrahedron $\tfrac16$ of this.",
        r"Conics: parabola $y^2=4ax$ (focus $(a,0)$, directrix $x=-a$), ellipse $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ with $b^2=a^2(1-e^2)$, hyperbola $\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$ with $b^2=a^2(e^2-1)$, rectangular hyperbola $xy=c^2$.",
        r"Focus–directrix property: distance to focus $= e\,\times$ distance to directrix. Tangents and normals via implicit or parametric differentiation; loci problems eliminate the parameter.",
    ], [(r"Find the area of the triangle with vertices $A(1,0,0)$, $B(0,2,0)$, $C(0,0,3)$.", [
        r"$\vec{AB}=(-1,2,0)$, $\vec{AC}=(-1,0,3)$.",
        r"$\vec{AB}\times\vec{AC}=(6,3,2)$, magnitude 7.",
        r"Area $=\tfrac72$.",
    ])]),
    D("fp1-inequalities-t", [
        r"Inequalities with fractions: never multiply by an expression of unknown sign – multiply by its square, or bring to one side and use a sign table of the critical values.",
        r"t-formulae: $t=\tan\tfrac\theta2$, $\sin\theta=\frac{2t}{1+t^2}$, $\cos\theta=\frac{1-t^2}{1+t^2}$; check whether $\theta=\pi$ (where $t$ is undefined) is a solution.",
    ], [(r"Solve $\frac{x}{x-1}<2$.", [
        r"$\frac{x}{x-1}-2<0$, so $\frac{2-x}{x-1}<0$.",
        r"Critical values $x=1$, $x=2$.",
        r"Solution: $x<1$ or $x>2$.",
    ])]),
    D("fp1-taylor-numerical", [
        r"Taylor series about $x=a$: $f(x)=f(a)+f'(a)(x-a)+\tfrac{f''(a)}{2!}(x-a)^2+\ldots$. Series solutions of differential equations by repeated differentiation.",
        r"Limits using series (and L'Hôpital's rule). Numerical methods for ODEs: Euler's method $y_{n+1}=y_n+hf(x_n,y_n)$, midpoint and the improved Euler method.",
        r"Simpson's rule for integration: $\frac h3[y_0+4(y_1+y_3+\ldots)+2(y_2+y_4+\ldots)+y_n]$ with an even number of strips.",
    ], [(r"Find $\lim_{x\to0}\frac{\sin x - x}{x^3}$.", [
        r"$\sin x=x-\frac{x^3}{6}+\ldots$.",
        r"$\frac{\sin x - x}{x^3}=-\tfrac16+O(x^2)$.",
        r"Limit $=-\tfrac16$.",
    ])]),
    D("fs1-distributions", [
        r"Discrete random variables: $E(X)=\sum xP(X=x)$, $\text{Var}(X)=E(X^2)-[E(X)]^2$; $E(aX+b)=aE(X)+b$, $\text{Var}(aX+b)=a^2\text{Var}(X)$.",
        r"Poisson: $\lambda$ = mean = variance; sum of independent Poissons is Poisson. Binomial approximated by Poisson when $n$ large and $p$ small.",
        r"Geometric and negative binomial: number of trials to the first or $r$th success; $E(X)=1/p$ and $r/p$.",
        r"Probability generating functions: $G_X(t)=E(t^X)$; $G'(1)=E(X)$; $\text{Var}(X)=G''(1)+G'(1)-[G'(1)]^2$; $G_{X+Y}=G_XG_Y$ for independent variables.",
    ], [(r"$X\sim\text{Geo}(0.2)$. Find $P(X>3)$.", [
        r"$P(X>3)=(1-p)^3$.",
        r"$=0.8^3=0.512$.",
    ])]),
    D("fs1-hypothesis", [
        r"Hypothesis tests for Poisson and geometric parameters; critical regions; actual significance level.",
        r"Type I error: rejecting $H_0$ when it is true (probability = actual significance level). Type II error: not rejecting $H_0$ when false. Power $=1-P(\text{Type II})$; power function shows how the power varies with the true parameter.",
    ], [(r"Explain what is meant by a Type II error in context.", [
        r"Concluding there is no evidence the mean has changed, when in fact it has changed.",
    ])]),
    D("fs1-chi-clt", [
        r"Chi-squared goodness of fit and contingency tables: $\sum\frac{(O-E)^2}{E}$; combine cells with $E<5$; degrees of freedom = cells − 1 − parameters estimated (goodness of fit) or $(r-1)(c-1)$ (contingency).",
        r"Central limit theorem: for large $n$, $\bar X\approx N(\mu,\sigma^2/n)$ regardless of the parent distribution.",
    ], []),
    D("fm1-momentum", [
        r"Impulse = change in momentum, $\mathbf{I}=m\mathbf{v}-m\mathbf{u}$; in vector form for 2D problems.",
        r"Conservation of momentum in collisions and explosions; draw before/after diagrams with directions.",
    ], [(r"A 2 kg ball moving at $(3\mathbf{i}+4\mathbf{j})$ m s$^{-1}$ receives an impulse of $(-2\mathbf{i}+6\mathbf{j})$ N s. Find its new velocity.", [
        r"$2\mathbf{v}=2(3\mathbf{i}+4\mathbf{j})+(-2\mathbf{i}+6\mathbf{j})=4\mathbf{i}+14\mathbf{j}$.",
        r"$\mathbf{v}=(2\mathbf{i}+7\mathbf{j})$ m s$^{-1}$.",
    ])]),
    D("fm1-work-energy", [
        r"Work–energy principle: work done by forces = change in kinetic energy (+ potential). Power $P=Fv$.",
        r"Elastic strings and springs: $T=\frac{\lambda x}{l}$; elastic potential energy $\frac{\lambda x^2}{2l}$.",
    ], [(r"A particle of mass 0.5 kg on a spring ($\lambda=20$ N, $l=0.4$ m) is pulled 0.1 m and released on a smooth surface. Find its speed at the natural length.", [
        r"EPE $=\frac{20\times0.1^2}{2\times0.4}=0.25$ J.",
        r"$\tfrac12(0.5)v^2=0.25$.",
        r"$v=1$ m s$^{-1}$.",
    ])]),
    D("fm1-collisions", [
        r"Newton's experimental law: speed of separation = $e\times$ speed of approach. $0\le e\le1$; $e=1$ perfectly elastic.",
        r"Oblique impact with a wall: velocity component parallel to the wall unchanged; perpendicular component multiplied by $e$.",
        r"Kinetic energy lost in a collision is calculated from before/after speeds.",
    ], []),
    D("d1-algorithms-graphs", [
        r"Sorting (bubble, quick sort), bin packing (first fit, first fit decreasing, full bins), order of an algorithm.",
        r"Graphs: vertices, edges, degree, paths, cycles, trees, Eulerian and semi-Eulerian graphs, planarity algorithm.",
        r"Minimum spanning trees: Kruskal's (sort edges, add shortest without cycles) and Prim's (grow from a vertex; matrix form). Dijkstra's shortest path and Floyd's algorithm.",
    ], []),
    D("d1-route", [
        r"Route inspection: pair the odd vertices to minimise the extra distance; length = total weight + shortest pairings.",
        r"Travelling salesperson: upper bound by nearest neighbour; lower bound by deleting a vertex, finding the MST of the rest, adding the two shortest edges back.",
    ], []),
    D("d1-cpa-lp", [
        r"Activity networks; early and late event times; critical activities have zero total float; Gantt charts and scheduling.",
        r"Linear programming: formulate (decision variables, objective, constraints), graphical solution (objective line or vertex testing), simplex method.",
    ], []),
    D("fp2-number-groups", [
        r"Number theory: Euclid's algorithm, Bezout's identity, modular arithmetic, Fermat's little theorem, divisibility tests.",
        r"Groups: closure, identity, inverses, associativity; order of an element; Lagrange's theorem; cyclic groups; isomorphism.",
    ], []),
    D("fp2-complex-matrices", [
        r"Loci and regions in the Argand diagram; transformations $w=\frac{az+b}{cz+d}$.",
        r"Eigenvalues and eigenvectors; diagonalisation $\mathbf{M}=\mathbf{PDP}^{-1}$; Cayley–Hamilton theorem.",
    ], []),
    D("fp2-calculus-recurrence", [
        r"Reduction formulae; arc length $\int\sqrt{1+(dy/dx)^2}\,dx$; surface area of revolution.",
        r"Recurrence relations: first and second order linear, solved with auxiliary equations.",
    ], []),
    D("fs2-regression", [
        r"Least squares regression line; residuals; product moment correlation coefficient; Spearman's rank; hypothesis tests for zero correlation.",
    ], []),
    D("fs2-continuous", [
        r"Probability density functions; cumulative distribution functions; mean, variance, median, mode, quartiles; continuous uniform distribution.",
    ], []),
    D("fs2-estimation", [
        r"Unbiased estimators; confidence intervals for the mean and variance; t-tests for the mean; F-test for variances.",
    ], []),
    D("fm2-circular", [
        r"Horizontal circular motion (conical pendulum); vertical circular motion (energy conservation and conditions for completing the circle).",
    ], []),
    D("fm2-centres-mass", [
        r"Centres of mass of laminas and solids by integration; composite bodies; suspended and toppling bodies.",
    ], []),
    D("fm2-dynamics", [
        r"Variable acceleration in 1D and 2D; Newton's law of gravitation; SHM; damped and forced oscillations.",
    ], []),
    D("d2-transport-allocation", [
        r"Transportation problems: north-west corner, stepping-stone method; allocation: Hungarian algorithm.",
    ], []),
    D("d2-flows", [
        r"Max flow–min cut theorem; labelling procedure; supersources and supersinks.",
    ], []),
    D("d2-games-dp", [
        r"Zero-sum games: play-safe strategies, dominance, mixed strategies; dynamic programming; decision trees.",
    ], []),
]
