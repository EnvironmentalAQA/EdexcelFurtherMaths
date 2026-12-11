"""Top-up questions (added 2026-12-10): one more for every topic that had seven.  Answers checked with sympy."""
from gen.model import Q, P, T

QUESTIONS = [
    Q("DMV-31", "de-moivre", title="A triple-angle identity and a cubic", calc=False, parts=[
        P(r"Use de Moivre's theorem to show that $\cos 3\theta=4\cos^3\theta-3\cos\theta$", 4,
          [r"M1: $(\cos\theta+\mathrm{i}\sin\theta)^3=\cos 3\theta+\mathrm{i}\sin 3\theta$", r"M1: Expands and equates real parts: $\cos^3\theta-3\cos\theta\sin^2\theta$",
           r"M1: Uses $\sin^2\theta=1-\cos^2\theta$", r"A1*: $4\cos^3\theta-3\cos\theta$"], d=3),
        P(r"Hence solve $8x^3-6x-1=0$, giving your answers in the form $\cos k\pi$.", 4,
          [r"M1: Substitutes $x=\cos\theta$: $\cos 3\theta=\frac{1}{2}$", r"M1: $3\theta=\frac{\pi}{3},\frac{5\pi}{3},\frac{7\pi}{3}$",
           r"A1: $x=\cos\frac{\pi}{9}$", r"A1: $\cos\frac{5\pi}{9}$, $\cos\frac{7\pi}{9}$"], d=4),
    ]),
    Q("ROO-31", "roots-polynomials", title="Symmetric functions of roots", calc=False, parts=[
        P(r"The roots of $x^3-4x^2+6x-5=0$ are $\alpha$, $\beta$ and $\gamma$. Find the value of $\alpha^2+\beta^2+\gamma^2$.", 3,
          [r"B1: $\sum\alpha=4$, $\sum\alpha\beta=6$", r"M1: $(\sum\alpha)^2-2\sum\alpha\beta$", r"A1: $4$"], d=2),
        P(r"Find the value of $\dfrac{1}{\alpha}+\dfrac{1}{\beta}+\dfrac{1}{\gamma}$.", 2, [r"M1: $\frac{\sum\alpha\beta}{\alpha\beta\gamma}$ with $\alpha\beta\gamma=5$", r"A1: $\frac{6}{5}$"], d=2),
        P(r"Find a cubic equation with integer coefficients whose roots are $2\alpha$, $2\beta$ and $2\gamma$.", 3,
          [r"M1: Substitutes $x=\frac{y}{2}$", r"M1: Multiplies through by 8", r"A1: $y^3-8y^2+24y-40=0$"], d=2),
    ]),
    Q("SER-31", "series", title="Summing r(r + 2)", calc=False, parts=[
        P(r"Use the standard results for $\sum r$ and $\sum r^2$ to show that $\displaystyle\sum_{r=1}^{n} r(r+2)=\frac{1}{6}n(n+1)(2n+7)$", 4,
          [r"M1: $\sum r^2+2\sum r$", r"M1: $\frac{1}{6}n(n+1)(2n+1)+n(n+1)$", r"M1: Takes out the common factor $\frac{1}{6}n(n+1)$", r"A1*: $\frac{1}{6}n(n+1)(2n+7)$"], d=2),
        P(r"Hence find the value of $\displaystyle\sum_{r=11}^{20} r(r+2)$", 2, [r"M1: $S_{20}-S_{10}=3290-495$", r"A1: $2795$"], d=2),
    ]),
    Q("POL-31", "polar", title="A cardioid", calc=False, parts=[
        P(r"The curve $C$ has polar equation $r=2+2\cos\theta$, $0\leq\theta<2\pi$. Find the exact area enclosed by $C$.", 5,
          [r"M1: $\frac{1}{2}\int_0^{2\pi}(2+2\cos\theta)^2\,d\theta$", r"M1: Expands: $4+8\cos\theta+4\cos^2\theta$", r"M1: Uses $\cos^2\theta=\frac{1}{2}(1+\cos 2\theta)$",
           r"M1: Integrates and substitutes limits", r"A1: $6\pi$"], d=3),
        P(r"Find the polar coordinates of the points on $C$, other than the pole, where the tangent is parallel to the initial line.", 4,
          [r"M1: $y=r\sin\theta=2\sin\theta+\sin 2\theta$", r"M1: $\frac{dy}{d\theta}=2\cos\theta+2\cos 2\theta=0$", r"A1: $(2\cos\theta-1)(\cos\theta+1)=0$",
           r"A1: $\left(3,\frac{\pi}{3}\right)$ and $\left(3,\frac{5\pi}{3}\right)$"], d=4),
    ]),
    Q("HYP-31", "hyperbolic", title="Solving a hyperbolic equation", calc=False, parts=[
        P(r"Solve $5\cosh x-3\sinh x=5$, giving exact answers.", 4,
          [r"M1: Uses exponential definitions", r"M1: $e^x+4e^{-x}=5$ so $e^{2x}-5e^x+4=0$", r"A1: $e^x=1$ or $4$", r"A1: $x=0$, $x=\ln 4$"], d=3),
        P(r"Using the definitions in terms of exponentials, prove that $\cosh^2 x-\sinh^2 x\equiv 1$", 2,
          [r"M1: $\frac{1}{4}(e^{2x}+2+e^{-2x})-\frac{1}{4}(e^{2x}-2+e^{-2x})$", r"A1*: $=1$"], d=1),
        P(r"Find the exact value of $\operatorname{artanh}\frac{1}{3}$ in the form $a\ln b$.", 2, [r"M1: $\frac{1}{2}\ln\frac{1+\frac{1}{3}}{1-\frac{1}{3}}$", r"A1: $\frac{1}{2}\ln 2$"], d=2),
    ]),
    Q("DEF-31", "de-first-order", title="An integrating factor", calc=False, parts=[
        P(r"Find the general solution of $\dfrac{dy}{dx}+\dfrac{2y}{x}=x$, $x>0$", 4,
          [r"M1: Integrating factor $e^{\int\frac{2}{x}dx}=x^2$", r"M1: $\frac{d}{dx}(x^2y)=x^3$", r"A1: $x^2y=\frac{1}{4}x^4+c$", r"A1: $y=\frac{1}{4}x^2+\frac{c}{x^2}$"], d=2),
        P(r"Find the particular solution for which $y=1$ when $x=1$.", 2, [r"M1: $1=\frac{1}{4}+c$", r"A1: $y=\frac{1}{4}x^2+\frac{3}{4x^2}$"], d=1),
    ]),
    Q("D1-41", "d1-route", title="Dijkstra's algorithm and route inspection", parts=[
        P(r"The table gives the lengths of the arcs in a network. Use Dijkstra's algorithm to find the shortest route from $A$ to $F$ and its length.", 6,
          [r"M1: Labels vertices in order, with working values", r"A1: $A$ 0, $C$ 3, $B$ 5", r"A1: $D$ 9, $E$ 9", r"A1: $F$ 14",
           r"M1: Traces back from $F$", r"A1: $A$–$C$–$B$–$D$–$F$, length 14"], d=2,
          figs=[T(["Arc", "AB", "AC", "BC", "BD", "CD", "CE", "DE", "DF", "EF"], [["Length", "7", "3", "2", "4", "8", "6", "2", "5", "9"]])]),
        P(r"The total length of the arcs is 46. Find the length of a shortest closed route that traverses every arc at least once, starting and finishing at $A$.", 3,
          [r"M1: Odd vertices $B$ and $E$", r"M1: Shortest $BE$ = $BD+DE=6$", r"A1: $52$"], d=2),
    ]),
]
