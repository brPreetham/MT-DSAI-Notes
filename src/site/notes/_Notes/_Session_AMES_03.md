---
{"dg-publish":true,"permalink":"/notes/session-ames-03/","tags":["#MTech","#DSAI","AMES"],"created":"2026-12-29T16:26:03.260+05:30","updated":"2026-12-29T16:26:03.261+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":null,"SubModule":null,"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","AMES"],"aliases":["SessionNotes3"]}}
---


continuous distribution

- Uniform - Basically all values or RV is equally likely. Flat distribution
- Normal

# continuous probability distribution

- probability distribution of CRV
- function - p d f
- probability is area under curve for a given interval
  - for a given point area under curve is always 0

# Normal distribution

- Formula - f(x)
  pdf = f(x) = e^()(x-mu)^2/(2sigma^2))* 1/(sigma sqrt(2 pi))
  where - inf < x,u < + inf sigma > 0

- ~N(mu, var) - Describes a normal distribution with a certain mean and variance
  X ~N(u, sigma2) -
- E\[X]
  integral (-inf, inf) x f(x) dx = u

- Var(X) = E\[X^2]- E\[X]^2

- ALso called Gaussian distribution
- mean = mode = median
- Most frequent observation are found in the center and further decreases away towards extremes
- Classic bell shaped curve - symmetric

- Characteristics.
  - symmetric
    X~N(m ,sigma2) p(X>a) = p(X < -a)
  - ~N(0,1) - std nrml distribution
    u =0 , var = 1
  - z scores of the RV follows a standard normal distribution
    - for X ~ N(u,sigma2)if Z = (x-u)/sigma then Z ~ N(0,1)
    - Spread 68% , 95%, 99/7% in 1,2,3 sigma respectively

Diff shapes of normal distribution

- N(u1,var), N(u2,var) -- shape same but offset by the mean on the x axis
- N(u,var1), N(u,var1) -- Same central value but shape varies as variance is different.

- X ~ Binomial(n,p) ---> Normal(np, npq) for np>= 5 and nq>= 5
  - with u = np and var = (npq)

Ex:
Monthly bank ac balance = X ~ N(500,100)
what is P(X X > 513.5) - balance greater than 513.5

pdf = f(x) = e^()(x-mu)^2/(2sigma^2))* 1/(sigma sqrt(2 pi))

P(X>a) = integral ( a, inf) p.d.f
P(X>513.5) = integral(a,inf) .... .. Becomes very difficult to solve

To make life simpler we can use the normal table or z table which gives the cumulative probability distribution for fixed values x

TO use the z table we need to convert the X to Z

Z = (x-u)/Sigma = (513.5 - 500)/sqrt(100) = 13.5/10 = 1.35

P(X >513.5) = P(Z > 1.35 ) =

from z table we get the P(Z < 1.35 ) = .9115 --> Cumulative probability that Z < 1.35
P(Z > 1.35) = 1 - .9115 = .0885 = 8.85%

- Normal Table for P(Z<=x)

# Sampling distribution

- Lets say that we can draw k samples of size n from popn of N size = > k = C(N,n)
- Obtain mean ($mu_x$) and var for each samples.
- The distribution of mean of samples is called Sampling distribution of sample mean (DSM)
  - follows normal distribution for large k.
- mean of the popln == mean of samples ($mu_x = mu$) - Estimated mean of popln
- SD of sampling means =$sigma /sqrt(n)$

# Central limit theorem

- States :
  - For random samples of large size n (n>30)
  - from a single population with mean ($mu$) and sd $sigma$
  - sampling distribution of "means" is a normal distribution with
    - mean ($mu$)
    - SD ($sigma/sqrt(n)$)
  - Z = $(accent(X,-) - mu) / (sigma / sqrt(n))$ ~ N(0,1) - ZScore follow a normal distribution with mean 0 and var 1 ie standard normal distribution.
    - sampling error / Standard error.
- As the number samples increases (> 100) the DSM -> normal distribution.
  (sigma / sqrt(n)) == standard error -- decrease when we increase the sample size

# Proportion

- Categorical variable statistic.
- p = x/n - no of observation of desired category vs total observation.
  - how is it different from probability
    - its nothing but probability
    - Calling it proportion instead of probability makes more sense for a Categorical variable
- Sampling distribution of proportions - distribution of proporation from the samples.
  - x follows Binomial dsitribution
    - represents the number of observations of desired category in the sample
    - let the sample size n
    - for Y = X/n P(Y=y) = P(X/n = x/n) is same as P(X=x) i.e P(x/n) = P(x)

# Inferential Statistics

Inferential Statistics

- Theory of Estimation - Estimates the parameter from the statistic
  - Point estimation - Method of estimation - based on the sample
  - Interval estimation - Provide intervals of estimation with certain confidence level
- Testing of Hypothesis :

## Point estimate

Take sample of size n from the population calculate the statics and the statistic is the estimate for the popln parameter.
This is point estimate.

Sample estimate is nothing but the point estimate.

Sampling error - diff between popn param and sample statistic. Sampling error inversely proportional to sample siz.e
z * sd/sqrt(n)

Ex: Avg income of 27 YO in london.

- Take a sample of n size of individuals of 27 YO.
  - Take a sample of 30 individuals
  - calculate the avg of their salary

- Pros and cons
  - Simple and straightforward
  - Bound to have sampling error ( sd/sqrt(n))

Sampling error = difference between sample statistic and popln parameter

## Interval Estimation

- Need
  - Point estimate is based on sample and thus statistic will vary based on choice of samples
  - Giving an interval of possible popln parameter narrows it down.

- INTerval estimate is a range or interval whithin which the parameter lies for as stated confidence level
- Based on CLT

### confidence level

- alpha == significance level
- 1 - alpha = confidence level - percentage of all possible point estimates that can be expected to include the actual popln parameter
- Higher confidence <--> wider the range
- 95% confidence level ==> 95% chance that my interval will include the popln mean
- Tail parts will include alpha chance that it will include true popln param.
  left tail = -alpha/2
  right tail = alpha/2

From CLT P(-Z_(-alpha/2)<= Z <= Z_(alpha/2)) = alpha

confidence leval alpha - Z_alpha/2 - Value of Z_alpha/2
90% .1 Z.05 - 1.645 from the ztable z will corresponding to 1-.05 = .95
95% .05 Z.025 - 1.96 inverse of z( 1-.025 ) = .975
99% .005 Z.005 - 2.575 inverse of Z(1-.005) = .995

P( Z(-alpha/2)) sigma/sqrt(n) < X < Z(alpha/2)) * Std Error ) = 1 - alpha

Ex:
avg 35% of ash with sd of 15%. Calc margin of error for 90% confidence level , n =100
alpha = confidence level = 10
alpha = .1 alpha/2 = .05

margin of error = Z_alpha/2 _Standard Error = z(.05)_ .15 /sqrt(100) = 1.645 *.15/10 = .0246

Given the margin of error we can workout the value of n to get the margin of error

ex
n =250
mean = 45000
sd = 4000
what is the 95% confidence interavl to estimate avg income.

margig of erro = mean +/- zalphaby2 _sigma/sqrt(n)
= 45000 +/- 1.96_ 4000/sqrt(250)
= 4500 +/-

## Confidence interval

## Confidence level

## Hypothesis testing

Hypothesis is claim about the popln parameter 
  ex: The avg diameter of bolts mfged is 200cm. 
  ex: The newly developed drug is effective. 

- Mfgr - Claim 25500 hours life of category
- How to reject/confirm the Claim - we cannot possibly test all the batteries.

- Null Hypothesis : Hypothesis to falsify the claim
  - Notation H0
  - w.r.t Above claim - !(25500 hours of battery life) = Battery life is not equal to 25500
  - H0 - new drug is not effective

- Alt hypothesis aka Research Hypothesis :  Hypothesis to confirm the claim
  - Notation Ha or H1
  - Above claim - (25500 hours of battery life) = Battery life is not equal to 25500
  - H1 - new drug is effective

Either null or alt hypothesis can be true. One false  => other is true.

Example: Pharma claims new drug cures cancer. 
H0 : Drug doesn't cure shit.
H1 : Drug is effective to cure cancer

Example : Claim : Drug reduces the recovery tim.e
u - average number of days required to recover.
u0  - avg day require to recover when using the new drug.

H0 : U > u0
H1 : U <= u0

Failed to reject Null hypothesis => H0 is false or H1 is true.


### Two Tail
 two tailed test metho din which critical region of a distributionis split in ites tow values wheteher a sample is >= 

### Left Tail

### Right Tail
