"""Options 3B Further Statistics 1 and 4B Further Statistics 2."""
from gen.model import Q, P, T

QUESTIONS = [
    # ================================================================== FS1: discrete distributions and pgfs
    Q("FS1-01", "fs1-distributions", title="A Poisson model for calls", parts=[
        P(r"Calls arrive at a help desk at random at a mean rate of 4 per hour. Find the probability that exactly 6 calls arrive in an hour.", 2,
          [r"M1: $\frac{\mathrm{e}^{-4}4^6}{6!}$", r"A1: $0.1042$"], d=1),
        P(r"Find the probability that at least 10 calls arrive in a 2-hour period.", 2, [r"M1: $X \sim \mathrm{Po}(8)$, $1-P(X \leq 9)$", r"A1: $0.2834$"], d=2),
        P(r"State two conditions needed for the Poisson model to be suitable.", 2, [r"B1: Calls arrive independently (singly)", r"B1: At a constant average rate"], d=1),
    ]),
    Q("FS1-02", "fs1-distributions", title="Geometric distribution", parts=[
        P(r"$X \sim \mathrm{Geo}(0.2)$ is the number of trials up to and including the first success. Find $P(X=4)$", 2, [r"M1: $0.8^3 \times 0.2$", r"A1: $0.1024$"], d=1),
        P(r"Find $P(X>5)$", 2, [r"M1: $0.8^5$", r"A1: $0.328$"], d=2),
        P(r"Find $\mathrm{E}(X)$ and $\mathrm{Var}(X)$", 2, [r"B1: $\mathrm{E}(X)=5$", r"B1: $\mathrm{Var}(X)=\frac{0.8}{0.2^2}=20$"], d=1),
    ]),
    Q("FS1-03", "fs1-distributions", title="Negative binomial distribution", parts=[
        P(r"Each seed germinates with probability 0.7, independently. Seeds are planted one at a time until 3 have germinated. Find the probability that exactly 5 seeds are planted.", 2,
          [r"M1: $\binom{4}{2}(0.7)^3(0.3)^2$", r"A1: $0.185$"], d=2),
        P(r"Find the mean and variance of the number of seeds planted.", 3, [r"B1: Mean $\frac{3}{0.7}=4.29$", r"M1: $\frac{r(1-p)}{p^2}$", r"A1: $1.84$"], d=2),
    ]),
    Q("FS1-04", "fs1-distributions", title="A probability generating function", parts=[
        P(r"The discrete random variable $X$ has probability generating function $G_X(t)=k(1+2t)^3$. Find the value of $k$", 1, [r"B1: $G_X(1)=1$ so $k=\frac{1}{27}$"], d=1),
        P(r"Find $P(X=2)$", 2, [r"M1: Coefficient of $t^2$: $\frac{1}{27} \times 3 \times 2^2$", r"A1: $\frac{4}{9}$"], d=2),
        P(r"Use $G_X(t)$ to find $\mathrm{E}(X)$ and $\mathrm{Var}(X)$", 4,
          [r"M1: $G'_X(1)$", r"A1: $\mathrm{E}(X)=2$", r"M1: $\mathrm{Var}(X)=G''_X(1)+G'_X(1)-\left[G'_X(1)\right]^2$", r"A1: $\frac{8}{3}+2-4=\frac{2}{3}$"], d=3),
    ]),
    Q("FS1-05", "fs1-distributions", title="Expectation and variance", calc=False, parts=[
        P(r"The random variable $X$ has $P(X=x)=kx$ for $x=1, 2, 3, 4$. Find $k$, $\mathrm{E}(X)$ and $\mathrm{Var}(X)$", 6,
          [r"M1: $k(1+2+3+4)=1$", r"A1: $k=\frac{1}{10}$", r"M1: $\sum xP(X=x)$", r"A1: $\mathrm{E}(X)=3$", r"M1: $\mathrm{E}(X^2)-\left[\mathrm{E}(X)\right]^2$ with $\mathrm{E}(X^2)=10$", r"A1: $1$"], d=2),
        P(r"$Y=4-3X$. Find $\mathrm{E}(Y)$ and $\mathrm{Var}(Y)$", 2, [r"B1: $\mathrm{E}(Y)=-5$", r"B1: $\mathrm{Var}(Y)=9$"], d=2),
    ]),
    Q("FS1-13", "fs1-distributions", title="Sums and approximations", parts=[
        P(r"$X \sim \mathrm{Po}(2)$ and $Y \sim \mathrm{Po}(3)$ are independent. Find $P(X+Y=4)$", 2, [r"M1: $X+Y \sim \mathrm{Po}(5)$", r"A1: $0.1755$"], d=2),
        P(r"$W \sim \mathrm{B}(200, 0.015)$. Use a Poisson approximation to estimate $P(W \leq 2)$, and explain why the approximation is suitable.", 3,
          [r"M1: $\mathrm{Po}(3)$", r"A1: $0.4232$", r"B1: $n$ is large and $p$ is small"], d=2),
    ]),
    Q("FS1-14", "fs1-distributions", title="Waiting for a six", parts=[
        P(r"A fair die is rolled until a six is obtained. $X$ is the number of rolls. Find $P(X \leq 3)$", 2, [r"M1: $1-\left(\frac{5}{6}\right)^3$", r"A1: $0.421$"], d=1),
        P(r"Find $\mathrm{E}(X)$ and the probability that $X$ equals $\mathrm{E}(X)$", 3, [r"B1: $\mathrm{E}(X)=6$", r"M1: $\left(\frac{5}{6}\right)^5\left(\frac{1}{6}\right)$", r"A1: $0.0670$"], d=2),
    ]),
    # ================================================================== FS1: hypothesis tests and quality of tests
    Q("FS1-06", "fs1-hypothesis", title="Testing a Poisson rate", parts=[
        P(r"A machine used to produce faults at a mean rate of 3.5 per week. After a service, 2 faults occur in a 2-week period. Test, at the 5% level, whether the rate has decreased.", 4,
          [r"B1: $\mathrm{H}_0: \lambda=7$, $\mathrm{H}_1: \lambda<7$ (per 2 weeks)", r"M1: $P(X \leq 2)$ for $X \sim \mathrm{Po}(7)$", r"A1: $0.0296$",
           r"A1: $0.0296<0.05$: reject $\mathrm{H}_0$; evidence that the rate of faults has decreased"], d=3),
        P(r"Find the critical region for this test and its actual significance level.", 3, [r"M1: $P(X \leq 3)=0.0818$, $P(X \leq 2)=0.0296$", r"A1: $X \leq 2$", r"B1: $0.0296$"], d=3),
    ]),
    Q("FS1-07", "fs1-hypothesis", title="Type I and Type II errors", parts=[
        P(r"A test of $\mathrm{H}_0: \lambda=7$ against $\mathrm{H}_1: \lambda<7$ uses $X \sim \mathrm{Po}(\lambda)$ with critical region $X \leq 2$. Find the probability of a Type I error.", 1,
          [r"B1: $0.0296$"], d=1),
        P(r"Given that in fact $\lambda=3$, find the probability of a Type II error and the power of the test.", 3,
          [r"M1: $P(X \geq 3 \mid \lambda=3)=1-P(X \leq 2)$", r"A1: $0.577$", r"B1ft: Power $0.423$"], d=3),
        P(r"Explain how the power of the test changes as the true value of $\lambda$ decreases.", 1, [r"B1: It increases (small counts become more likely)"], d=3),
    ]),
    Q("FS1-08", "fs1-hypothesis", title="Testing a geometric parameter", parts=[
        P(r"A player claims she wins a game with probability 0.25. On a test, her first win comes on the 12th game. Test, at the 5% level, whether she has overstated her probability of winning.", 4,
          [r"B1: $\mathrm{H}_0: p=0.25$, $\mathrm{H}_1: p<0.25$", r"M1: $P(X \geq 12)=0.75^{11}$", r"A1: $0.0422$", r"A1: Reject $\mathrm{H}_0$: evidence she has overstated it"], d=3),
        P(r"Find the critical region for this test.", 2, [r"M1: $0.75^{c-1} \leq 0.05$", r"A1: $X \geq 12$"], d=3),
    ]),
    Q("FS1-12", "fs1-hypothesis", title="Size and power", parts=[
        P(r"A test of $\mathrm{H}_0: \lambda=4$ against $\mathrm{H}_1: \lambda>4$ uses the critical region $X \geq 9$, where $X \sim \mathrm{Po}(\lambda)$. Find the size of the test.", 1,
          [r"B1: $1-0.9786=0.0214$"], d=2),
        P(r"Find the power of the test when $\lambda=7$", 2, [r"M1: $1-P(X \leq 8 \mid \lambda=7)$", r"A1: $0.271$"], d=3),
        P(r"Explain why the power function increases as $\lambda$ increases.", 1, [r"B1: Larger $\lambda$ makes large values of $X$ more likely, so the CR is reached more often"], d=3),
    ]),
    # ================================================================== FS1: chi-squared and CLT
    Q("FS1-09", "fs1-chi-clt", title="Goodness of fit to Po(2)", parts=[
        P(r"The numbers of emails received in 100 one-minute periods are shown. Test, at the 5% level, whether a $\mathrm{Po}(2)$ distribution is a suitable model.", 7,
          [r"B1: $\mathrm{H}_0$: $\mathrm{Po}(2)$ is a suitable model; $\mathrm{H}_1$: it is not", r"M1: Expected frequencies $100 \times P(X=x)$",
           r"A1: $13.53$, $27.07$, $27.07$, $18.04$, $14.29$", r"M1: $\sum\frac{(O-E)^2}{E}$", r"A1: $1.86$", r"B1: $\nu=4$, critical value $9.488$",
           r"A1: Do not reject $\mathrm{H}_0$: $\mathrm{Po}(2)$ is a suitable model"], d=3,
          figs=[T(["Emails", "0", "1", "2", "3", "4 or more"], [["Frequency", "15", "30", "28", "17", "10"]])]),
    ]),
    Q("FS1-10", "fs1-chi-clt", title="Contingency table", parts=[
        P(r"140 people were asked which of three films they preferred. Test, at the 5% level, whether preference is independent of gender.", 7,
          [r"B1: $\mathrm{H}_0$: independent; $\mathrm{H}_1$: not independent", r"M1: $\frac{\mathrm{row} \times \mathrm{column}}{140}$", r"A1: e.g. $21.43$, $21.43$, $17.14$; $28.57$, $28.57$, $22.86$",
           r"M1: $\sum\frac{(O-E)^2}{E}$", r"A1: $11.4$", r"B1: $\nu=2$, critical value $5.991$", r"A1: Reject $\mathrm{H}_0$: evidence that preference depends on gender"], d=3,
          figs=[T(["", "Film A", "Film B", "Film C"], [["Male", "30", "20", "10"], ["Female", "20", "30", "30"]])]),
    ]),
    Q("FS1-11", "fs1-chi-clt", title="The central limit theorem", parts=[
        P(r"A random variable $X$ has mean 5 and variance 4. A random sample of 50 observations is taken. Find, approximately, the probability that the sample mean exceeds 5.5", 4,
          [r"M1: $\bar{X} \approx \mathrm{N}\left(5, \frac{4}{50}\right)$", r"B1: Variance $0.08$", r"M1: Standardises: $\frac{0.5}{\sqrt{0.08}}=1.768$", r"A1: $0.0385$"], d=2),
        P(r"Explain why the central limit theorem was needed.", 1, [r"B1: The distribution of $X$ is not known to be normal; $n$ is large"], d=2),
    ]),
    # ================================================================== FS2: regression and correlation
    Q("FS2-01", "fs2-regression", title="Regression line and residuals", parts=[
        P(r"For a set of data, $S_{xx}=40$, $S_{xy}=96$, $\bar{x}=5$ and $\bar{y}=20$. Find the equation of the regression line of $y$ on $x$", 3,
          [r"M1: $b=\frac{S_{xy}}{S_{xx}}$", r"A1: $b=2.4$", r"A1: $y=8+2.4x$"], d=1),
        P(r"Estimate $y$ when $x=7$", 1, [r"B1ft: $24.8$"], d=1),
        P(r"Find the residual for the data point $(6, 21)$", 2, [r"M1: $21-(8+2.4 \times 6)$", r"A1: $-1.4$"], d=2),
    ]),
    Q("FS2-02", "fs2-regression", title="Testing the PMCC", parts=[
        P(r"For 10 pairs of data, $S_{xx}=50$, $S_{yy}=80$ and $S_{xy}=48$. Calculate the product moment correlation coefficient and test, at the 5% level, whether there is positive correlation.", 5,
          [r"M1: $\frac{48}{\sqrt{50 \times 80}}$", r"A1: $r=0.759$", r"B1: $\mathrm{H}_0: \rho=0$, $\mathrm{H}_1: \rho>0$", r"B1: Critical value $0.5494$",
           r"A1: Reject $\mathrm{H}_0$: evidence of positive correlation"], d=2),
    ]),
    Q("FS2-03", "fs2-regression", title="Spearman's rank correlation", parts=[
        P(r"Two judges rank six competitors. Calculate Spearman's rank correlation coefficient and test, at the 5% level, whether the judges agree.", 6,
          [r"M1: Finds the differences $d$", r"A1: $\sum d^2=4$", r"M1: $1-\frac{6\sum d^2}{n(n^2-1)}$", r"A1: $0.886$", r"B1: One-tailed critical value $0.8286$",
           r"A1: Reject $\mathrm{H}_0$: evidence of positive agreement between the judges"], d=3,
          figs=[T(["Competitor", "A", "B", "C", "D", "E", "F"], [["Judge X", "1", "2", "3", "4", "5", "6"], ["Judge Y", "2", "1", "3", "4", "6", "5"]])]),
    ]),
    # ================================================================== FS2: continuous distributions
    Q("FS2-04", "fs2-continuous", title="A probability density function", calc=False, parts=[
        P(r"$X$ has probability density function $f(x)=kx(4-x)$ for $0 \leq x \leq 4$, and 0 otherwise. Find $k$", 2, [r"M1: $k\int_0^4 (4x-x^2) \, dx=1$", r"A1: $k=\frac{3}{32}$"], d=2),
        P(r"Write down $\mathrm{E}(X)$", 1, [r"B1: $2$ (by symmetry)"], d=1),
        P(r"Find $\mathrm{Var}(X)$", 3, [r"M1: $\mathrm{E}(X^2)=\frac{3}{32}\int_0^4 (4x^3-x^4) \, dx$", r"A1: $\frac{24}{5}$", r"A1: $0.8$"], d=3),
        P(r"Find $P(X<1)$", 2, [r"M1: $\frac{3}{32}\int_0^1 (4x-x^2) \, dx$", r"A1: $\frac{5}{32}$"], d=2),
    ]),
    Q("FS2-05", "fs2-continuous", title="A cumulative distribution function", calc=False, parts=[
        P(r"$X$ has cumulative distribution function $F(x)=\frac{1}{8}(x^2-1)$ for $1 \leq x \leq 3$. Find the median of $X$", 2, [r"M1: $\frac{1}{8}(m^2-1)=\frac{1}{2}$", r"A1: $\sqrt{5}$"], d=2),
        P(r"Find the probability density function of $X$ and write down the mode.", 2, [r"B1: $f(x)=\frac{1}{4}x$ for $1 \leq x \leq 3$", r"B1: Mode 3"], d=2),
        P(r"Find $P(1.5<X<2.5)$", 2, [r"M1: $F(2.5)-F(1.5)$", r"A1: $0.5$"], d=1),
    ]),
    Q("FS2-06", "fs2-continuous", title="Continuous uniform distribution", calc=False, parts=[
        P(r"$X \sim \mathrm{U}[2, 10]$. Write down $\mathrm{E}(X)$, $\mathrm{Var}(X)$ and $P(X>7)$", 3, [r"B1: $6$", r"B1: $\frac{64}{12}=\frac{16}{3}$", r"B1: $\frac{3}{8}$"], d=1),
        P(r"A 1 m rod is broken at a random point. Find the probability that the shorter piece is less than 0.2 m long.", 2, [r"M1: Break within 0.2 m of either end", r"A1: $0.4$"], d=3),
    ]),
    Q("FS2-07", "fs2-continuous", title="Linear combinations of normal variables", parts=[
        P(r"Apples have masses $A \sim \mathrm{N}(150, 10^2)$ grams and empty boxes $B \sim \mathrm{N}(400, 20^2)$ grams. A box is filled with 6 apples. Find the probability that the total mass exceeds 1350 g.", 5,
          [r"M1: Mean $400+6 \times 150=1300$", r"M1: Variance $20^2+6 \times 10^2$", r"A1: $1000$", r"M1: Standardises: $\frac{50}{\sqrt{1000}}$", r"A1: $0.0569$"], d=3),
        P(r"Two apples are chosen at random. Find the probability that the first is more than 20 g heavier than the second.", 2,
          [r"M1: $A_1-A_2 \sim \mathrm{N}(0, 200)$", r"A1: $0.0786$"], d=3),
    ]),
    Q("FS2-13", "fs2-continuous", title="Expectation, variance and the cdf", calc=False, parts=[
        P(r"$X$ has probability density function $f(x)=\frac{2}{9}x$ for $0 \leq x \leq 3$. Find $\mathrm{E}(X)$ and $\mathrm{Var}(X)$", 4,
          [r"M1: $\int_0^3 \frac{2}{9}x^2 \, dx$", r"A1: $2$", r"M1: $\mathrm{E}(X^2)=\frac{9}{2}$", r"A1: $\frac{1}{2}$"], d=2),
        P(r"Find the cumulative distribution function of $X$, and hence $P(X>\mathrm{E}(X))$", 3, [r"B1: $F(x)=\frac{x^2}{9}$", r"M1: $1-F(2)$", r"A1: $\frac{5}{9}$"], d=2),
    ]),
    # ================================================================== FS2: estimation, confidence intervals, tests
    Q("FS2-08", "fs2-estimation", title="Confidence interval with the t-distribution", parts=[
        P(r"A random sample of 16 from a normal distribution has $\bar{x}=52.3$ and $s=4.8$. Find a 95% confidence interval for the mean.", 4,
          [r"M1: $\bar{x} \pm t \times \frac{s}{\sqrt{16}}$", r"B1: $t_{15}=2.131$", r"A1: Width $2.557$", r"A1: $(49.7, 54.9)$"], d=2),
        P(r"Comment on a claim that the mean is 55", 1, [r"B1ft: 55 is outside the interval, so the claim is doubtful"], d=2),
    ]),
    Q("FS2-09", "fs2-estimation", title="Unbiased estimates and a 90% interval", parts=[
        P(r"A sample of 10 gives $\sum x=120$ and $\sum x^2=1580$. Find unbiased estimates of the population mean and variance.", 3,
          [r"B1: $\bar{x}=12$", r"M1: $s^2=\frac{1}{9}\left(1580-\frac{120^2}{10}\right)$", r"A1: $15.6$"], d=2),
        P(r"Assuming normality, find a 90% confidence interval for the mean.", 3, [r"M1: $12 \pm t_9 \times \sqrt{\frac{s^2}{10}}$", r"A1: $t_9=1.833$", r"A1: $(9.71, 14.3)$"], d=3),
    ]),
    Q("FS2-10", "fs2-estimation", title="A paired t-test", parts=[
        P(r"Eight people's reaction times were measured before and after training. The differences (before minus after) have mean 1.5 and standard deviation $s_d=2.1$. "
          r"Test, at the 5% level, whether training reduces reaction time, stating any assumption.", 5,
          [r"B1: $\mathrm{H}_0: \mu_d=0$, $\mathrm{H}_1: \mu_d>0$; differences normally distributed", r"M1: $t=\frac{1.5}{\frac{2.1}{\sqrt{8}}}$", r"A1: $2.02$",
           r"B1: $t_7=1.895$", r"A1: Reject $\mathrm{H}_0$: evidence that training reduces reaction time"], d=3),
    ]),
    Q("FS2-11", "fs2-estimation", title="An F-test", parts=[
        P(r"Two independent samples from normal distributions give $s_1^2=18.4$ ($n_1=9$) and $s_2^2=6.2$ ($n_2=11$). Test, at the 10% level, whether the variances differ.", 5,
          [r"B1: $\mathrm{H}_0: \sigma_1^2=\sigma_2^2$, $\mathrm{H}_1: \sigma_1^2 \neq \sigma_2^2$", r"M1: $F=\frac{18.4}{6.2}$", r"A1: $2.97$", r"B1: $F_{8,10}$ upper 5% point $3.07$",
           r"A1: Do not reject $\mathrm{H}_0$: no evidence the variances differ"], d=3),
    ]),
    Q("FS2-12", "fs2-estimation", title="A two-sample t-test", parts=[
        P(r"Sample A: $n=8$, $\bar{x}=24.1$, $s^2=4.0$. Sample B: $n=10$, $\bar{x}=21.9$, $s^2=5.0$. Assuming normal populations with a common variance, test at the 5% level whether the means differ.", 7,
          [r"B1: $\mathrm{H}_0: \mu_A=\mu_B$, $\mathrm{H}_1: \mu_A \neq \mu_B$", r"M1: Pooled $s_p^2=\frac{7(4.0)+9(5.0)}{16}$", r"A1: $4.5625$",
           r"M1: $t=\frac{2.2}{\sqrt{4.5625\left(\frac{1}{8}+\frac{1}{10}\right)}}$", r"A1: $2.17$", r"B1: $t_{16}=2.120$", r"A1: Reject $\mathrm{H}_0$: evidence the means differ"], d=4),
    ]),
]
