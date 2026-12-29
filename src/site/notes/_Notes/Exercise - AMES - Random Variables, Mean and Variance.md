---
{"dg-publish":true,"permalink":"/notes/exercise-ames-random-variables-mean-and-variance/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.503+05:30","updated":"2026-12-29T16:26:03.503+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["99.01 Exercises"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---


Define X as the number of products purchased by a randomly selected Amazon customer. State whether X is a discrete or continuous random variable and explain why.

> [!NOTE]
> No of products purchased is a discrete and finite value . And hence it s Discrete RV.

Define Y as the delivery time, in hours, for a randomly selected Amazon order. State whether Y is discrete or continuous and explain why.

> [!NOTE]
> Y is a continuous random variable – The delivery time can assume any possible real number value between a given upper and lower bound. And there could be infinite number of delivery times b/w the bounds.

a random variable X has the distribution: X = 0,1,2,3 with probabilities 0.10,0.30,0.40,0.20 respectively. Verify that this is a valid probability distribution and calculate E(X).

> [!NOTE]
> Valid probability distribution sum upto 1 in this case (0.1+.3+.4+.2)  sum to 1 and thus this is valid distribution.
> E[X] = Sum x*P(X=x)  … for all values of X
> E[X] = 0*P(X=0) + 1*P(X=1) + 2*P(X=2) + 3*P(X=3)
> E[X] = 0*.1 + 1*.3 + 2*.4 + 3*.2 = .3 +.8+.6 = 1.7
> 

For the probability distribution in Question 18, calculate Var(X) and the standard deviation of X.

> [!NOTE]
> Var(X) = Sum P(X=x) * (E[X] – x)^2  .. for all x  or we can also use  Var(X) = E[X^2] – E[X]^2
> E[X^2] = 0^2*.1 + 1^2*.3 + 2^2*.4 + 3^2*.2 = 0+.3 +1.6+1.8 = 3.7
> Var(X)  = E[X^2] – E[X]^2 = 3.7 -1.7*1.7 = .81
> S.D = Sqrt(Var) = Sqrt(2) = .9

The number of items in a customer's Amazon cart X has probabilities P(X=1)=0.20, P(X=2)=0.35, P(X=3)=0.30, and P(X=4)=0.15. Find the expected number of items and variance.

> [!NOTE]
> E[X] = Sum x * P(X=x)  … for all values of x
> E[X] = 1 * .2  + 2*.35 + 3*.3 + 4*.15 = .2 +.7 +.9 +.6  = 2.4   .. Expected /Mean number of items per customer
> E[X^2] = 1*.2 + 4*.35 + 9*.3+16*.15 = .2 + 1.4 + 2.7 + 2.4  = 6.7
> Var(X)  = E[X^2] – E[X]^2 = 6.7 – 2.4*2.4= 6.7 – 5.76 = .94
> SD = Sqrt(Var((X)) = .9695


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  