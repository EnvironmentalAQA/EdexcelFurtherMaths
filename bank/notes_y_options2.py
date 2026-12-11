"""More depth and worked examples for optional-paper topics."""
from bank.notes_y_core import D

H = "Step by step"

NOTES = [
    D("fs1-chi-clt", [
        r"Steps for a goodness-of-fit test: state $H_0$ (the model fits) and $H_1$; calculate expected frequencies from the model; merge classes so every $E\ge5$; find $\nu$; compare $\sum(O-E)^2/E$ with the critical value; conclude in context.",
        r"Contingency tables: $E=\frac{\text{row total}\times\text{column total}}{\text{grand total}}$; $H_0$: the variables are independent.",
        r"CLT in practice: $P(\bar X>k)$ uses $N(\mu,\sigma^2/n)$ even if $X$ is, for example, Poisson, provided $n$ is large.",
    ], [(r"A 2×3 contingency table gives $\sum(O-E)^2/E=7.2$. Test at 5% for independence.", [
        r"$\nu=(2-1)(3-1)=2$; critical value 5.991.",
        r"$7.2>5.991$, so reject $H_0$.",
        r"There is evidence of an association between the two variables.",
    ])], H),
    D("fm1-collisions", [
        r"Direct collision method: momentum equation plus restitution equation – two unknowns, two equations. Take a positive direction and keep signs consistent.",
        r"Successive collisions: after the first collision check whether a second occurs by comparing velocities.",
    ], [(r"A (2 kg, 4 m s$^{-1}$) hits B (1 kg, at rest), $e=0.5$. Find the velocities after.", [
        r"Momentum: $8=2v_A+v_B$.",
        r"Restitution: $v_B-v_A=0.5\times4=2$.",
        r"Solve: $3v_A=6$, $v_A=2$ m s$^{-1}$, $v_B=4$ m s$^{-1}$.",
    ])], H),
    D("d1-algorithms-graphs", [
        r"Bin packing lower bound: total size ÷ bin capacity, rounded up.",
        r"Dijkstra: label the start 0; give each vertex a working value; the smallest becomes permanent; trace back from the end using edges where the difference equals the weight.",
        r"Order of algorithm: bubble sort is quadratic; if size doubles, time roughly multiplies by 4.",
    ], [(r"An algorithm of order $n^2$ takes 3 s for $n=200$. Estimate the time for $n=600$.", [
        r"Ratio $(600/200)^2=9$.",
        r"Time ≈ $3\times9=27$ s.",
    ])], H),
    D("d1-route", [
        r"With four odd vertices there are three possible pairings – list all three, then choose the smallest total.",
        r"If the start and end may differ, leave the two odd vertices with the longest pairing unrepeated.",
    ], [(r"Odd vertices A, B, C, D with shortest distances AB 5, CD 7, AC 4, BD 6, AD 9, BC 8. Find the minimum extra distance.", [
        r"AB+CD = 12; AC+BD = 10; AD+BC = 17.",
        r"Minimum is AC+BD = 10.",
    ])], H),
    D("d1-cpa-lp", [
        r"Total float = latest finish − earliest start − duration. Lower bound on workers = total activity time ÷ critical path length (rounded up).",
        r"Simplex: choose the most negative value in the objective row as pivot column; smallest positive θ ratio picks the pivot row; stop when no negative values remain.",
    ], [(r"Total activity time is 52 hours and the critical path is 20 hours. Find a lower bound for the number of workers.", [
        r"$52/20=2.6$.",
        r"At least 3 workers.",
    ])], H),
    D("fp2-number-groups", [
        r"Euclid's algorithm: repeatedly divide; the last non-zero remainder is the HCF; back-substitute for Bezout's identity.",
        r"Fermat's little theorem: $a^{p-1}\equiv1\pmod p$ for prime $p$ not dividing $a$.",
        r"Subgroups: the order of a subgroup divides the order of the group (Lagrange); a group of prime order is cyclic.",
    ], [(r"Find $3^{100}\bmod 7$.", [
        r"By Fermat, $3^6\equiv1\pmod7$.",
        r"$100=6\times16+4$, so $3^{100}\equiv3^4=81\equiv4\pmod7$.",
    ])], H),
    D("fp2-complex-matrices", [
        r"Eigenvalues: solve $\det(\mathbf{M}-\lambda\mathbf{I})=0$; eigenvectors from $(\mathbf{M}-\lambda\mathbf{I})\mathbf{v}=0$. For symmetric matrices, eigenvectors are orthogonal and $\mathbf{P}$ can be orthogonal.",
        r"Cayley–Hamilton: every square matrix satisfies its characteristic equation – used to find inverses and powers.",
    ], [(r"Find the eigenvalues of $\begin{pmatrix}4&1\\2&3\end{pmatrix}$.", [
        r"$(4-\lambda)(3-\lambda)-2=0$, so $\lambda^2-7\lambda+10=0$.",
        r"$\lambda=2$ or $5$.",
    ])], H),
    D("fp2-calculus-recurrence", [
        r"Reduction formulae are derived by integration by parts and used repeatedly down to a base case.",
        r"Recurrence $u_{n+1}=au_n+b$: general solution $Aa^n+\frac{b}{1-a}$ ($a\ne1$). Second order: auxiliary equation as for differential equations.",
    ], [(r"Solve $u_{n+1}=2u_n+3$, $u_0=1$.", [
        r"Particular solution: $c=2c+3$, $c=-3$.",
        r"$u_n=A2^n-3$; $u_0=1$ gives $A=4$.",
        r"$u_n=4\times2^n-3$.",
    ])], H),
    D("fs2-regression", [
        r"$S_{xy}=\sum xy-\frac{\sum x\sum y}{n}$, $b=S_{xy}/S_{xx}$, $a=\bar y-b\bar x$. $r=S_{xy}/\sqrt{S_{xx}S_{yy}}$.",
        r"Residual = observed − predicted; residual sum of squares $S_{yy}-\frac{S_{xy}^2}{S_{xx}}$. Spearman's $r_s=1-\frac{6\sum d^2}{n(n^2-1)}$.",
        r"Use PMCC when data are bivariate normal; Spearman's when the relationship is monotonic but not linear, or data are ranks.",
    ], [], H),
    D("fs2-continuous", [
        r"$\int f(x)\,dx=1$ over the range; $F(x)=\int_{-\infty}^x f(t)\,dt$; median where $F(m)=0.5$; mode where $f$ is maximum.",
        r"$E(X)=\int xf(x)\,dx$; $\text{Var}(X)=\int x^2f(x)\,dx-\mu^2$.",
        r"Rectangular distribution on $[a,b]$: mean $\frac{a+b}2$, variance $\frac{(b-a)^2}{12}$.",
    ], [(r"$f(x)=\tfrac{3}{8}x^2$ for $0\le x\le2$. Find $E(X)$.", [
        r"$E(X)=\int_0^2\tfrac38x^3\,dx=\tfrac38\times\tfrac{16}{4}$.",
        r"$=1.5$.",
    ])], H),
    D("fs2-estimation", [
        r"Unbiased estimator of $\sigma^2$: $s^2=\frac{1}{n-1}\left(\sum x^2-n\bar x^2\right)$.",
        r"Confidence interval for $\mu$ with known $\sigma$: $\bar x\pm z\frac{\sigma}{\sqrt n}$; unknown $\sigma$, small sample from a normal: $\bar x\pm t_{n-1}\frac{s}{\sqrt n}$.",
        r"Confidence interval for $\sigma^2$: $\frac{(n-1)s^2}{\chi^2_{upper}}<\sigma^2<\frac{(n-1)s^2}{\chi^2_{lower}}$.",
    ], [], H),
    D("fm2-circular", [
        r"Conical pendulum: resolve vertically $T\cos\theta=mg$ and horizontally $T\sin\theta=mr\omega^2$.",
        r"Vertical circle on a string: completes the circle if $T\ge0$ at the top; on a rod the condition is speed ≥ 0 at the top.",
    ], [(r"A particle moves in a horizontal circle of radius 0.3 m at 2 rad s$^{-1}$ inside a smooth cone. Find its acceleration.", [
        r"$a=r\omega^2=0.3\times4$.",
        r"$=1.2$ m s$^{-2}$ towards the centre.",
    ])], H),
    D("fm2-centres-mass", [
        r"Lamina under $y=f(x)$: $\bar x=\frac{\int xy\,dx}{\int y\,dx}$, $\bar y=\frac{\tfrac12\int y^2\,dx}{\int y\,dx}$. Solid of revolution: $\bar x=\frac{\int xy^2\,dx}{\int y^2\,dx}$.",
        r"Suspended bodies hang with the centre of mass directly below the point of suspension; a body on a slope topples when the centre of mass lies outside the base.",
    ], [], H),
    D("fm2-dynamics", [
        r"Variable acceleration: use $a=v\frac{dv}{dx}$ when acceleration depends on displacement.",
        r"Newton's law of gravitation: force $\propto1/x^2$; find $v$ as a function of $x$ by integrating $v\frac{dv}{dx}$.",
    ], [], H),
    D("d2-transport-allocation", [
        r"Balance the problem with a dummy source or destination; north-west corner gives an initial solution; shadow costs and improvement indices identify the entering cell.",
        r"Hungarian algorithm: reduce rows and columns, cover zeros with the minimum lines, adjust until the number of lines equals $n$.",
    ], [], H),
    D("d2-flows", [
        r"Cut capacity: sum of capacities of edges crossing from the source side to the sink side (ignore edges going back). Max flow = min cut.",
        r"Flow augmentation: find a flow-augmenting path using the labelling procedure until no more paths exist.",
    ], [], H),
    D("d2-games-dp", [
        r"Stable solution when row maximin equals column minimax (saddle point).",
        r"Mixed strategy for a 2×n game: graph expected gains against $p$ and find the highest point of the lowest boundary.",
        r"Dynamic programming: work backwards stage by stage, recording the optimal value from each state (minimax, maximin, shortest or longest paths).",
    ], [], H),
]
