"""Core Pure: polar coordinates, hyperbolic functions, first- and second-order differential equations."""
from gen.model import Q, P

QUESTIONS = [
    # ------------------------------------------------------------------ polar
    Q("POL-01", "polar", title="A cardioid", calc=False, parts=[
        P(r"Sketch the curve with polar equation $r=2+2\cos\theta$, $0 \leq \theta < 2\pi$", 2,
          [r"B1: Cardioid shape, symmetric about the initial line, passing through the pole", r"B1: $r=4$ marked on the initial line"], d=1, draw=8),
        P(r"Find the exact area enclosed by the curve.", 3,
          [r"M1: $\frac{1}{2}\int_0^{2\pi} (2+2\cos\theta)^2 \, d\theta$", r"M1: Uses $\cos^2\theta=\frac{1}{2}(1+\cos 2\theta)$ and integrates", r"A1: $6\pi$"], d=3),
        P(r"Find the polar coordinates of the points on the curve where the tangent is parallel to the initial line (other than the pole).", 3,
          [r"M1: $y=r\sin\theta=2\sin\theta+\sin 2\theta$ and differentiates", r"M1: $2\cos^2\theta+\cos\theta-1=0$", r"A1: $\left(3, \frac{\pi}{3}\right)$ and $\left(3, -\frac{\pi}{3}\right)$"], d=4),
    ]),
    Q("POL-02", "polar", title="A circle in polar form", calc=False, parts=[
        P(r"Find a Cartesian equation of the curve $r=4\sin\theta$ and describe the curve.", 2, [r"M1: $r^2=4r\sin\theta$ so $x^2+y^2=4y$", r"A1: Circle, centre $(0, 2)$, radius 2"], d=2),
        P(r"Find the exact area of the region bounded by the curve and the half-line $\theta=\frac{\pi}{4}$, for $0 \leq \theta \leq \frac{\pi}{4}$", 3,
          [r"M1: $\frac{1}{2}\int_0^{\frac{\pi}{4}} 16\sin^2\theta \, d\theta$", r"M1: $4\int (1-\cos 2\theta) \, d\theta$", r"A1: $\pi-2$"], d=3),
    ]),
    Q("POL-03", "polar", title="Area between two polar curves", calc=False, parts=[
        P(r"The curves $C_1: r=3\sin\theta$ and $C_2: r=1+\sin\theta$, $0 \leq \theta \leq \pi$, meet at the points $A$ and $B$. Find the polar coordinates of $A$ and $B$", 2,
          [r"M1: $3\sin\theta=1+\sin\theta$ so $\sin\theta=\frac{1}{2}$", r"A1: $\left(\frac{3}{2}, \frac{\pi}{6}\right)$ and $\left(\frac{3}{2}, \frac{5\pi}{6}\right)$"], d=2),
        P(r"Show that the area of the region inside $C_1$ and outside $C_2$ is $\pi$", 5,
          [r"M1: $\frac{1}{2}\int_{\frac{\pi}{6}}^{\frac{5\pi}{6}} \left(9\sin^2\theta-(1+\sin\theta)^2\right) d\theta$", r"M1: Simplifies to $\frac{1}{2}\int (3-4\cos 2\theta-2\sin\theta) \, d\theta$",
           r"A1: $\frac{1}{2}\left[3\theta-2\sin 2\theta+2\cos\theta\right]$", r"dM1: Applies the limits", r"A1*: $\pi$"], d=4),
    ]),
    # ------------------------------------------------------------------ hyperbolic
    Q("HYP-01", "hyperbolic", title="Solving a hyperbolic equation", calc=False, parts=[
        P(r"Using the definitions of $\cosh x$ and $\sinh x$ in terms of exponentials, show that $\cosh^2 x-\sinh^2 x \equiv 1$", 2,
          [r"M1: Squares both definitions", r"A1*: $\frac{1}{4}(\mathrm{e}^{2x}+2+\mathrm{e}^{-2x})-\frac{1}{4}(\mathrm{e}^{2x}-2+\mathrm{e}^{-2x})=1$"], d=1),
        P(r"Solve $2\cosh x+\sinh x=2$, giving your answers in exact form.", 4,
          [r"M1: Writes in exponentials", r"M1: Forms a quadratic in $\mathrm{e}^x$: $3\mathrm{e}^{2x}-4\mathrm{e}^x+1=0$", r"A1: $\mathrm{e}^x=1$ or $\mathrm{e}^x=\frac{1}{3}$",
           r"A1: $x=0$, $x=-\ln 3$"], d=3),
    ]),
    Q("HYP-02", "hyperbolic", title="The logarithmic form of arsinh", calc=False, parts=[
        P(r"Show that $\mathrm{arsinh}\,x=\ln\left(x+\sqrt{x^2+1}\right)$", 3,
          [r"M1: $y=\mathrm{arsinh}\,x$ so $x=\sinh y=\frac{1}{2}(\mathrm{e}^y-\mathrm{e}^{-y})$", r"M1: $\mathrm{e}^{2y}-2x\mathrm{e}^y-1=0$ solved as a quadratic",
           r"A1*: Rejects the negative root ($\mathrm{e}^y>0$) to get the result"], d=3),
        P(r"Find the exact value of $\displaystyle\int_0^4 \frac{1}{\sqrt{x^2+9}} \, dx$, giving your answer as a single logarithm.", 2,
          [r"M1: $\mathrm{arsinh}\left(\frac{x}{3}\right)$", r"A1: $\ln 3$"], d=2),
    ]),
    Q("HYP-03", "hyperbolic", title="Calculus with hyperbolic functions", calc=False, parts=[
        P(r"Find the exact value of $\displaystyle\int_0^{\ln 2} \cosh^2 x \, dx$", 3,
          [r"M1: $\cosh^2 x=\frac{1}{2}(\cosh 2x+1)$", r"A1: $\frac{1}{4}\sinh 2x+\frac{1}{2}x$", r"A1: $\frac{15}{32}+\frac{1}{2}\ln 2$"], d=3),
        P(r"Given $y=\tanh x$, show that $\dfrac{dy}{dx}=1-y^2$", 2, [r"M1: Quotient rule on $\frac{\sinh x}{\cosh x}$", r"A1*: $\frac{\cosh^2 x-\sinh^2 x}{\cosh^2 x}=1-\tanh^2 x$"], d=2),
    ]),
    # ------------------------------------------------------------------ first-order DEs
    Q("DEF-01", "de-first-order", title="Integrating factor", calc=False, parts=[
        P(r"Solve $\dfrac{dy}{dx}+\dfrac{2y}{x}=3x$, $x>0$, given that $y=2$ when $x=1$", 5,
          [r"M1: Integrating factor $\mathrm{e}^{\int \frac{2}{x} dx}$", r"A1: $x^2$", r"M1: $\frac{d}{dx}(x^2y)=3x^3$ and integrates", r"A1: $x^2y=\frac{3}{4}x^4+c$",
           r"A1: $y=\frac{3}{4}x^2+\frac{5}{4x^2}$"], d=2),
    ]),
    Q("DEF-02", "de-first-order", title="Mixing in a tank", parts=[
        P(r"A tank contains 100 litres of water in which 5 kg of salt is dissolved. Salt solution with concentration 0.2 kg per litre flows in at 3 litres per minute, and the "
          r"well-mixed solution flows out at 2 litres per minute. $S$ kg is the mass of salt in the tank after $t$ minutes. Show that $\dfrac{dS}{dt}=0.6-\dfrac{2S}{100+t}$", 3,
          [r"B1: Rate in $0.2 \times 3=0.6$", r"M1: Volume $100+t$ so concentration $\frac{S}{100+t}$", r"A1*: Rate out $\frac{2S}{100+t}$ giving the equation"], d=2),
        P(r"Solve the differential equation to find $S$ in terms of $t$", 4,
          [r"M1: Integrating factor $\mathrm{e}^{\int \frac{2}{100+t} dt}$", r"A1: $(100+t)^2$", r"M1: $S(100+t)^2=0.2(100+t)^3+c$ and uses $S=5$ when $t=0$",
           r"A1: $S=0.2(100+t)-\frac{150000}{(100+t)^2}$"], d=3),
        P(r"Find the mass of salt in the tank after 50 minutes.", 1, [r"B1: $23.3$ kg"], d=2),
    ]),
    Q("DEF-03", "de-first-order", title="A trigonometric integrating factor", calc=False, parts=[
        P(r"Solve $\dfrac{dy}{dx}-y\tan x=\cos x$, $-\frac{\pi}{2}<x<\frac{\pi}{2}$, given that $y=1$ when $x=0$, giving $y$ in terms of $x$", 5,
          [r"M1: $\mathrm{e}^{-\int \tan x \, dx}$", r"A1: $\cos x$", r"M1: $\frac{d}{dx}(y\cos x)=\cos^2 x$ and integrates using a double angle",
           r"A1: $y\cos x=\frac{1}{2}x+\frac{1}{4}\sin 2x+c$", r"A1: $y=\frac{\frac{1}{2}x+\frac{1}{4}\sin 2x+1}{\cos x}$"], d=3),
    ]),
    # ------------------------------------------------------------------ second-order DEs
    Q("DES-01", "de-second-order", title="Complementary function and particular integral", calc=False, parts=[
        P(r"Find the general solution of $\dfrac{d^2y}{dx^2}-5\dfrac{dy}{dx}+6y=12x-4$", 4,
          [r"M1: Auxiliary equation $m^2-5m+6=0$", r"A1: CF $A\mathrm{e}^{2x}+B\mathrm{e}^{3x}$", r"M1: PI $y=ax+b$ substituted", r"A1: $y=A\mathrm{e}^{2x}+B\mathrm{e}^{3x}+2x+1$"], d=2),
        P(r"Find the particular solution for which $y=3$ and $\dfrac{dy}{dx}=4$ when $x=0$", 2,
          [r"M1: $A+B=2$ and $2A+3B=2$", r"A1: $y=4\mathrm{e}^{2x}-2\mathrm{e}^{3x}+2x+1$"], d=3),
    ]),
    Q("DES-02", "de-second-order", title="Forced oscillations", calc=False, parts=[
        P(r"Find the general solution of $\dfrac{d^2x}{dt^2}+4x=3\sin t$", 4,
          [r"M1: $m^2+4=0$, $m=\pm 2\mathrm{i}$", r"A1: CF $A\cos 2t+B\sin 2t$", r"M1: PI $x=k\sin t$: $-k+4k=3$", r"A1: $x=A\cos 2t+B\sin 2t+\sin t$"], d=3),
        P(r"Given that $x=0$ and $\dfrac{dx}{dt}=0$ when $t=0$, find $x$ in terms of $t$", 2, [r"M1: $A=0$ and $2B+1=0$", r"A1: $x=\sin t-\frac{1}{2}\sin 2t$"], d=3),
        P(r"Find the value of $x$ when $t=\frac{\pi}{2}$", 1, [r"B1: $1$"], d=1),
    ]),
    Q("DES-03", "de-second-order", title="Damped motion", parts=[
        P(r"The displacement $x$ m of a particle at time $t$ s satisfies $\dfrac{d^2x}{dt^2}+2\dfrac{dx}{dt}+5x=0$. When $t=0$, $x=2$ and $\dfrac{dx}{dt}=0$<br>Find $x$ in terms of $t$", 5,
          [r"M1: $m^2+2m+5=0$", r"A1: $m=-1 \pm 2\mathrm{i}$", r"A1: $x=\mathrm{e}^{-t}(A\cos 2t+B\sin 2t)$", r"M1: Uses both conditions (differentiating with the product rule)",
           r"A1: $x=\mathrm{e}^{-t}(2\cos 2t+\sin 2t)$"], d=3),
        P(r"Describe the motion of the particle as $t$ increases.", 1, [r"B1: Oscillates about $x=0$ with amplitude decreasing towards 0 (damped)"], d=2),
    ]),
    Q("DES-04", "de-second-order", title="Coupled first-order equations", calc=False, parts=[
        P(r"The amounts $x$ and $y$ (in grams) of two substances in a reaction satisfy $\dfrac{dx}{dt}=3x-2y$ and $\dfrac{dy}{dt}=2x-2y$<br>"
          r"Show that $\dfrac{d^2x}{dt^2}-\dfrac{dx}{dt}-2x=0$", 3,
          [r"M1: Differentiates the first equation", r"M1: Substitutes $y=\frac{1}{2}\left(3x-\frac{dx}{dt}\right)$ and $\frac{dy}{dt}$", r"A1*: Correct simplification"], d=3),
        P(r"Given that $x=10$ and $y=8$ when $t=0$, find $x$ and $y$ in terms of $t$", 6,
          [r"M1: $m^2-m-2=0$", r"A1: $x=A\mathrm{e}^{2t}+B\mathrm{e}^{-t}$", r"M1: Uses $\frac{dx}{dt}=3(10)-2(8)=14$ at $t=0$", r"A1: $x=8\mathrm{e}^{2t}+2\mathrm{e}^{-t}$",
           r"M1: $y=\frac{1}{2}\left(3x-\frac{dx}{dt}\right)$", r"A1: $y=4\mathrm{e}^{2t}+4\mathrm{e}^{-t}$"], d=4),
    ]),
]
