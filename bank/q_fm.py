"""Options 3C Further Mechanics 1 and 4C Further Mechanics 2.  Take g = 9.8 m s^-2."""
from gen.model import Q, P

QUESTIONS = [
    # ================================================================== FM1: momentum and impulse
    Q("FM1-01", "fm1-momentum", title="Impulse as a vector", parts=[
        P(r"A ball of mass 0.2 kg moving with velocity $(5\mathbf{i}-3\mathbf{j})$ m s$^{-1}$ receives an impulse of $(-2\mathbf{i}+4\mathbf{j})$ N s. Find its speed immediately afterwards.", 4,
          [r"M1: $\mathbf{I}=m(\mathbf{v}-\mathbf{u})$", r"A1: $\mathbf{v}=-5\mathbf{i}+17\mathbf{j}$", r"M1: $\sqrt{5^2+17^2}$", r"A1: $17.7$ m s$^{-1}$"], d=2),
        P(r"Find the kinetic energy gained by the ball.", 2, [r"M1: $\frac{1}{2}(0.2)(314-34)$", r"A1: $28$ J"], d=2),
    ]),
    Q("FM1-02", "fm1-momentum", title="Particles that coalesce", parts=[
        P(r"Particle $A$ (3 kg) moving at 4 m s$^{-1}$ catches up with particle $B$ (2 kg) moving at 1 m s$^{-1}$ in the same direction. They join. Find their common speed and the kinetic energy lost.", 4,
          [r"M1: $3(4)+2(1)=5v$", r"A1: $2.8$ m s$^{-1}$", r"M1: $24+1-\frac{1}{2}(5)(2.8)^2$", r"A1: $5.4$ J"], d=2),
        P(r"Find the magnitude of the impulse on $B$", 2, [r"M1: $2(2.8-1)$", r"A1: $3.6$ N s"], d=1),
    ]),
    Q("FM1-12", "fm1-momentum", title="An explosion", parts=[
        P(r"A shell of mass 5 kg moving at 20 m s$^{-1}$ explodes into two parts, of masses 2 kg and 3 kg. The 2 kg part moves backwards at 10 m s$^{-1}$. Find the velocity of the 3 kg part and the kinetic energy produced by the explosion.", 4,
          [r"M1: $5(20)=2(-10)+3v$", r"A1: $40$ m s$^{-1}$ forwards", r"M1: $\frac{1}{2}(2)(10^2)+\frac{1}{2}(3)(40^2)-\frac{1}{2}(5)(20^2)$", r"A1: $1500$ J"], d=2),
    ]),
    # ================================================================== FM1: work, energy, power, elastic strings
    Q("FM1-03", "fm1-work-energy", title="Power of a car", parts=[
        P(r"A car of mass 1200 kg has maximum power 30 kW. With a constant resistance of 600 N, find its maximum speed on level ground.", 2, [r"M1: $\frac{30000}{v}=600$", r"A1: $50$ m s$^{-1}$"], d=1),
        P(r"The car climbs a hill inclined at $\alpha$ to the horizontal, where $\sin\alpha=\frac{1}{20}$, working at 30 kW against the same resistance. Find its acceleration when its speed is 20 m s$^{-1}$", 3,
          [r"M1: Driving force $\frac{30000}{20}=1500$ N", r"M1: $1500-600-1200g\sin\alpha=1200a$", r"A1: $0.26$ m s$^{-2}$"], d=2),
    ]),
    Q("FM1-04", "fm1-work-energy", title="A particle on an elastic string", parts=[
        P(r"A particle of mass 0.5 kg hangs in equilibrium on a light elastic string of natural length 1.2 m and modulus of elasticity 24 N. Find the extension.", 2,
          [r"M1: $\frac{24x}{1.2}=0.5g$", r"A1: $0.245$ m"], d=1),
        P(r"The particle is pulled down a further 0.3 m and released from rest. Find its speed when the string first becomes slack.", 4,
          [r"M1: Elastic energy $\frac{\lambda x^2}{2l}$ with $x=0.545$", r"M1: Energy equation with elastic, gravitational and kinetic energy",
           r"A1: $\frac{24(0.545)^2}{2.4}=0.5g(0.545)+\frac{1}{2}(0.5)v^2$", r"A1: $1.1$ m s$^{-1}$"], d=3),
    ]),
    Q("FM1-05", "fm1-work-energy", title="Work–energy on a rough slope", parts=[
        P(r"A block of mass 4 kg is projected up a line of greatest slope of a rough plane inclined at $30°$ with speed 8 m s$^{-1}$. The coefficient of friction is 0.25. Use the work–energy principle to find how far it travels before coming to rest.", 4,
          [r"M1: $R=4g\cos 30°$", r"M1: Work–energy: initial KE = work against friction + gain in GPE", r"A1: $128=d(19.6+8.49)$", r"A1: $4.6$ m"], d=3),
        P(r"Determine whether the block then slides back down.", 1, [r"B1: $\mu=0.25<\tan 30°=0.577$, so yes"], d=2),
    ]),
    Q("FM1-10", "fm1-work-energy", title="Power of a lorry", parts=[
        P(r"A lorry of mass 8000 kg climbs at a constant 12 m s$^{-1}$ up a slope inclined at $\alpha$ where $\sin\alpha=\frac{1}{40}$, against a resistance of 2000 N. Find the power of its engine in kW.", 2,
          [r"M1: $(2000+8000g\sin\alpha) \times 12$", r"A1: $47.5$ kW"], d=2),
        P(r"At the top the road becomes level. The power and resistance are unchanged. Find the initial acceleration of the lorry.", 2, [r"M1: $\frac{P}{12}-2000=8000a$", r"A1: $0.245$ m s$^{-2}$"], d=2),
    ]),
    Q("FM1-11", "fm1-work-energy", title="A compressed spring", parts=[
        P(r"A light spring of natural length 0.8 m and modulus 40 N lies on a smooth horizontal surface with one end fixed. A particle of mass 0.4 kg is held against it, compressing it by 0.2 m, and released. Find the speed of the particle when it leaves the spring.", 4,
          [r"M1: $\frac{40(0.2)^2}{2(0.8)}$", r"A1: $1$ J", r"M1: $\frac{1}{2}(0.4)v^2=1$", r"A1: $2.24$ m s$^{-1}$"], d=2),
        P(r"The particle then moves onto a rough horizontal surface where the coefficient of friction is 0.2. Find how far it travels before stopping.", 2, [r"M1: $0.2(0.4g)d=1$", r"A1: $1.28$ m"], d=2),
    ]),
    # ================================================================== FM1: collisions
    Q("FM1-06", "fm1-collisions", title="A direct collision", parts=[
        P(r"Sphere $A$ (2 kg) moving at 6 m s$^{-1}$ collides directly with sphere $B$ (3 kg) at rest. The coefficient of restitution is 0.5. Find the speeds of $A$ and $B$ after the collision.", 4,
          [r"M1: Momentum: $12=2v_A+3v_B$", r"M1: Restitution: $v_B-v_A=3$", r"A1: $v_A=0.6$ m s$^{-1}$", r"A1: $v_B=3.6$ m s$^{-1}$"], d=2),
        P(r"Find the kinetic energy lost in the collision.", 2, [r"M1: $36-\left(\frac{1}{2}(2)(0.6)^2+\frac{1}{2}(3)(3.6)^2\right)$", r"A1: $16.2$ J"], d=2),
    ]),
    Q("FM1-07", "fm1-collisions", title="Oblique impact with a wall", parts=[
        P(r"A smooth sphere of mass 0.3 kg moving at 10 m s$^{-1}$ hits a smooth vertical wall, approaching at $30°$ to the wall. The coefficient of restitution is 0.4. Find the speed of the sphere after impact and the angle its path makes with the wall.", 4,
          [r"M1: Component parallel to the wall unchanged: $10\cos 30°$", r"M1: Perpendicular component $0.4 \times 10\sin 30°=2$", r"A1: Speed $8.89$ m s$^{-1}$", r"A1: $13.0°$"], d=3),
        P(r"Find the magnitude of the impulse on the sphere.", 2, [r"M1: $0.3(5+2)$", r"A1: $2.1$ N s"], d=2),
    ]),
    Q("FM1-08", "fm1-collisions", title="Oblique collision of spheres", parts=[
        P(r"Smooth spheres $A$ (1 kg) and $B$ (2 kg) have equal radii. $A$ moves with velocity $(4\mathbf{i}+3\mathbf{j})$ m s$^{-1}$ and hits $B$, at rest, when their line of centres is parallel to $\mathbf{i}$. The coefficient of restitution is $\frac{1}{2}$. Find the velocities after the impact.", 4,
          [r"M1: Momentum along $\mathbf{i}$: $4=v_A+2v_B$", r"M1: Restitution along $\mathbf{i}$: $v_B-v_A=2$", r"A1: $A$: $3\mathbf{j}$ m s$^{-1}$", r"A1: $B$: $2\mathbf{i}$ m s$^{-1}$"], d=3),
        P(r"Find the angle through which the direction of motion of $A$ is turned.", 2, [r"M1: Before: $\arctan\frac{3}{4}$ to $\mathbf{i}$; after: $90°$", r"A1: $53.1°$"], d=3),
    ]),
    Q("FM1-09", "fm1-collisions", title="Restitution in general", calc=False, parts=[
        P(r"Particle $A$ of mass $m$ moving with speed $u$ collides directly with particle $B$ of mass $2m$ at rest. The coefficient of restitution is $e$. Show that the speed of $B$ after the collision is $\frac{1}{3}u(1+e)$ and find the velocity of $A$", 4,
          [r"M1: $mu=mv_A+2mv_B$", r"M1: $v_B-v_A=eu$", r"A1*: $v_B=\frac{1}{3}u(1+e)$", r"A1: $v_A=\frac{1}{3}u(1-2e)$"], d=3),
        P(r"Find the set of values of $e$ for which $A$ reverses its direction.", 1, [r"B1: $\frac{1}{2}<e \leq 1$"], d=3),
    ]),
    Q("FM1-13", "fm1-collisions", title="Two collisions", parts=[
        P(r"Particle $P$ (2 kg) moving at 5 m s$^{-1}$ collides directly with particle $Q$ (1 kg) at rest; the coefficient of restitution is 0.8. Find their speeds after the collision.", 3,
          [r"M1: $10=2v_P+v_Q$ and $v_Q-v_P=4$", r"A1: $v_P=2$ m s$^{-1}$", r"A1: $v_Q=6$ m s$^{-1}$"], d=2),
        P(r"$Q$ then hits a fixed wall at right angles to its path, with coefficient of restitution 0.5. Show that $Q$ collides with $P$ again.", 1,
          [r"B1: $Q$ rebounds at 3 m s$^{-1}$ towards $P$, which is still moving towards the wall"], d=3),
        P(r"Find the velocities of $P$ and $Q$ after their second collision.", 3,
          [r"M1: $2(2)+1(-3)=2v_P+v_Q$ and $v_Q-v_P=0.8 \times 5$", r"A1: $P$: 1 m s$^{-1}$ away from the wall", r"A1: $Q$: 3 m s$^{-1}$ towards the wall"], d=4),
    ]),
    Q("FM1-14", "fm1-collisions", title="A bouncing ball", parts=[
        P(r"A ball is dropped from rest 10 m above horizontal ground. The coefficient of restitution between ball and ground is 0.6. Find the height it reaches after the first bounce.", 4,
          [r"M1: $v^2=2g(10)$", r"A1: $14$ m s$^{-1}$", r"M1: Rebounds at $0.6 \times 14=8.4$ and $h=\frac{8.4^2}{2g}$", r"A1: $3.6$ m"], d=2),
        P(r"Find the time from release until the second bounce.", 2, [r"M1: $\frac{14}{g}+\frac{2(8.4)}{g}$", r"A1: $3.14$ s"], d=3),
    ]),
    # ================================================================== FM2: circular motion
    Q("FM2-01", "fm2-circular", title="A conical pendulum", parts=[
        P(r"A particle of mass 0.5 kg on a light string of length 1.2 m moves in a horizontal circle with the string at $30°$ to the vertical. Find the tension and the angular speed.", 5,
          [r"M1: $T\cos 30°=0.5g$", r"A1: $T=5.66$ N", r"M1: Radius $1.2\sin 30°=0.6$ m", r"M1: $T\sin 30°=0.5\omega^2(0.6)$", r"A1: $3.07$ rad s$^{-1}$"], d=3),
        P(r"Find the speed of the particle.", 1, [r"B1ft: $1.84$ m s$^{-1}$"], d=2),
    ]),
    Q("FM2-02", "fm2-circular", title="A banked track", parts=[
        P(r"A bend on a track is banked at $20°$ with radius 80 m. Find the speed at which a car has no tendency to slip.", 2, [r"M1: $\tan 20°=\frac{v^2}{80g}$", r"A1: $16.9$ m s$^{-1}$"], d=2),
        P(r"The coefficient of friction is 0.3. Find the greatest speed at which the car can go round the bend without slipping.", 4,
          [r"M1: Resolves vertically: $R\cos 20°-F\sin 20°=mg$", r"M1: Horizontally: $R\sin 20°+F\cos 20°=\frac{mv^2}{80}$ with $F=0.3R$", r"A1: Correct combined equation",
           r"A1: $24.2$ m s$^{-1}$"], d=4),
    ]),
    Q("FM2-03", "fm2-circular", title="Motion in a vertical circle", parts=[
        P(r"A particle hangs at the end of a light inextensible string of length 0.8 m attached to a fixed point $O$. It is given a horizontal speed $u$ at its lowest point. Find the least value of $u$ for it to make complete circles.", 3,
          [r"M1: Energy: $v^2=u^2-2g(1.6)$ at the top", r"M1: Tension $\geq 0$ at the top: $v^2 \geq 0.8g$", r"A1: $6.26$ m s$^{-1}$"], d=3),
        P(r"Given instead that $u=5$ m s$^{-1}$, find the angle between the string and the downward vertical when the string becomes slack.", 4,
          [r"M1: Radial equation with $T=0$: $v^2=-0.8g\cos\theta$", r"M1: Energy: $v^2=25-1.6g(1-\cos\theta)$", r"A1: $\cos\theta=-0.396$", r"A1: $113°$"], d=5),
    ]),
    Q("FM2-11", "fm2-circular", title="Through a hole in a table", parts=[
        P(r"Particle $A$ (0.5 kg) moves in a horizontal circle of radius 0.5 m on a smooth table, attached by a light string through a small hole at the centre to particle $B$ (2 kg), which hangs at rest. Find the angular speed of $A$", 3,
          [r"M1: $T=2g$", r"M1: $T=0.5\omega^2(0.5)$", r"A1: $8.85$ rad s$^{-1}$"], d=2),
        P(r"A car goes over a hump-backed bridge whose cross-section is an arc of a circle of radius 20 m. Find the greatest speed at which the car stays in contact with the road at the top.", 2,
          [r"M1: $mg-R=\frac{mv^2}{20}$ with $R \geq 0$", r"A1: $14$ m s$^{-1}$"], d=2),
    ]),
    Q("FM2-13", "fm2-circular", title="A coin on a turntable", parts=[
        P(r"A coin is placed 0.15 m from the centre of a horizontal turntable. The coefficient of friction is 0.4. Find the greatest angular speed for which the coin does not slip, in rad s$^{-1}$ and in revolutions per minute.", 4,
          [r"M1: $\mu mg=m\omega^2 r$", r"A1: $5.11$ rad s$^{-1}$", r"M1: $\times \frac{60}{2\pi}$", r"A1: $48.8$ rpm"], d=2),
    ]),
    # ================================================================== FM2: centres of mass
    Q("FM2-04", "fm2-centres-mass", title="An L-shaped lamina", parts=[
        P(r"A uniform L-shaped lamina consists of the rectangle $0 \leq x \leq 6$, $0 \leq y \leq 2$ together with the rectangle $0 \leq x \leq 2$, $2 \leq y \leq 6$. Find its centre of mass.", 3,
          [r"M1: Areas 12 and 8 with centres $(3, 1)$ and $(1, 4)$", r"A1: $\bar{x}=2.2$", r"A1: $\bar{y}=2.2$"], d=2),
        P(r"The lamina is suspended freely from the corner $(6, 0)$. Find the angle between the edge along the $x$-axis and the vertical.", 2,
          [r"M1: $\tan\theta=\frac{2.2}{6-2.2}$", r"A1: $30.1°$"], d=3),
    ]),
    Q("FM2-05", "fm2-centres-mass", title="Solids of revolution and composite solids", parts=[
        P(r"The region under $y=x^2$ from $x=0$ to $x=2$ is rotated through $2\pi$ about the $x$-axis to form a uniform solid. Find the distance of its centre of mass from the origin.", 4,
          [r"M1: $\bar{x}=\frac{\int \pi y^2 x \, dx}{\int \pi y^2 \, dx}$", r"A1: $\int_0^2 x^5 \, dx=\frac{32}{3}$", r"M1: $\int_0^2 x^4 \, dx=\frac{32}{5}$", r"A1: $\frac{5}{3}$"], d=3),
        P(r"A uniform solid consists of a cylinder of radius 3 cm and height 4 cm with a hemisphere of radius 3 cm on top. Find the height of its centre of mass above the base.", 3,
          [r"M1: Volumes $36\pi$ and $18\pi$ with heights 2 and $4+\frac{9}{8}$", r"A1: $\frac{36\pi(2)+18\pi(5.125)}{54\pi}$", r"A1: $3.04$ cm"], d=3),
    ]),
    Q("FM2-06", "fm2-centres-mass", title="A wire framework", parts=[
        P(r"A uniform wire is bent into a right-angled triangle with vertices $(0, 0)$, $(3, 0)$ and $(0, 4)$. Find its centre of mass.", 3,
          [r"M1: Masses in proportion to lengths 3, 4, 5 at their midpoints", r"A1: $\bar{x}=1$", r"A1: $\bar{y}=1.5$"], d=2),
        P(r"The framework hangs freely from $(0, 4)$. Find the angle between the side along the $y$-axis and the vertical.", 2, [r"M1: $\tan\theta=\frac{1}{4-1.5}$", r"A1: $21.8°$"], d=3),
    ]),
    Q("FM2-12", "fm2-centres-mass", title="Sliding or toppling", parts=[
        P(r"A uniform block 0.4 m wide and 1.2 m high rests on a rough plane whose inclination is slowly increased. The coefficient of friction is 0.5. Determine whether the block slides or topples first, and find the angle at which this happens.", 3,
          [r"M1: Topples when $\tan\alpha=\frac{0.4}{1.2}$; slides when $\tan\alpha=0.5$", r"A1: Topples first", r"B1: $18.4°$"], d=3),
    ]),
    Q("FM2-14", "fm2-centres-mass", title="A lamina with a semicircle removed", parts=[
        P(r"A semicircle of radius 6 cm, with its diameter along the top edge, is removed from a uniform square lamina of side 12 cm. Find the distance of the centre of mass of the remaining lamina from the top edge.", 4,
          [r"M1: Semicircle centre of mass $\frac{4r}{3\pi}=\frac{8}{\pi}$ below the edge", r"A1: Areas 144 and $18\pi$", r"M1: $\frac{144(6)-18\pi\left(\frac{8}{\pi}\right)}{144-18\pi}$", r"A1: $8.23$ cm"], d=3),
    ]),
    # ================================================================== FM2: further dynamics
    Q("FM2-07", "fm2-dynamics", title="Force depending on displacement", calc=False, parts=[
        P(r"A particle of mass 2 kg moves along the $x$-axis under a resultant force $(4-2x)$ N. It starts from rest at the origin. Find $v^2$ in terms of $x$", 2,
          [r"M1: $2v\frac{dv}{dx}=4-2x$ and integrates", r"A1: $v^2=4x-x^2$"], d=3),
        P(r"Find the greatest speed of the particle and the value of $x$ where it next comes to rest.", 3, [r"M1: Maximum when $x=2$", r"A1: $2$ m s$^{-1}$", r"B1: $x=4$"], d=3),
    ]),
    Q("FM2-08", "fm2-dynamics", title="Force depending on time", calc=False, parts=[
        P(r"A particle of mass 1.5 kg starts from rest at $O$ and moves in a straight line under a force $(6t-3t^2)$ N. Find when it next comes to rest.", 4,
          [r"M1: $a=4t-2t^2$", r"M1: Integrates", r"A1: $v=2t^2-\frac{2}{3}t^3$", r"A1: $t=3$"], d=3),
        P(r"Find the distance travelled in this time.", 2, [r"M1: Integrates $v$", r"A1: $4.5$ m"], d=3),
    ]),
    Q("FM2-09", "fm2-dynamics", title="Resistance proportional to speed", parts=[
        P(r"A boat of mass 400 kg moving at 6 m s$^{-1}$ switches off its engine. The resistance is $50v$ N. Find $v$ in terms of $t$ and the time for the speed to halve.", 4,
          [r"M1: $400\frac{dv}{dt}=-50v$", r"A1: $v=6\mathrm{e}^{-\frac{t}{8}}$", r"M1: $3=6\mathrm{e}^{-\frac{t}{8}}$", r"A1: $8\ln 2=5.55$ s"], d=3),
        P(r"Find how far the boat travels while its speed falls from 6 m s$^{-1}$ to 1 m s$^{-1}$", 2, [r"M1: $400v\frac{dv}{dx}=-50v$ so $v=6-\frac{x}{8}$", r"A1: $40$ m"], d=4),
    ]),
    Q("FM2-10", "fm2-dynamics", title="Simple harmonic motion on a spring", parts=[
        P(r"A particle of mass 0.5 kg is attached to a light spring of natural length 0.5 m and modulus 20 N on a smooth horizontal surface. It is pulled 0.1 m beyond the natural length and released. Show that it moves with simple harmonic motion.", 2,
          [r"M1: $0.5\ddot{x}=-\frac{20x}{0.5}$", r"A1*: $\ddot{x}=-80x$, which is SHM"], d=3),
        P(r"Find the period and the greatest speed.", 3, [r"B1: $\frac{2\pi}{\sqrt{80}}=0.702$ s", r"M1: $a\omega=0.1\sqrt{80}$", r"A1: $0.894$ m s$^{-1}$"], d=3),
        P(r"Find the time from release until the particle is first 0.05 m from the equilibrium position.", 2, [r"M1: $0.05=0.1\cos\sqrt{80}t$", r"A1: $0.117$ s"], d=4),
    ]),
]
