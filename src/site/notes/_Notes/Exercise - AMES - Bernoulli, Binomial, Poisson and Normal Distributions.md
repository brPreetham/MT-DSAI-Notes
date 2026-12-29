---
{"dg-publish":true,"permalink":"/notes/exercise-ames-bernoulli-binomial-poisson-and-normal-distributions/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.486+05:30","updated":"2026-12-29T16:26:03.487+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["99.02 Exercises"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---


One Amazon order has a 0.12 probability of being returned. Model return/not return as a Bernoulli random variable. Find P(X=1), P(X=0), the mean, and the variance.

> [!NOTE]
> Probability of returning = p = .12   X =1
> Probability of not returning = q = 1-p = .88  X=0
> P(X=k)  =  p^k * q^(1-k)   .. PMF formula for Bernoulli distribution.
> For Bernoulli E[X] = p and Var (X) = pq  and SD = sqrt(pq)
> P(X=1) = p^1 * q ^0 =  p = .12
> P(X=0) = p^0 * q ^1=  q =. 88
> E[X] = .12
> Var(X) = p*q= .88*.12 = .1056

The probability that an Amazon order is returned is 0.10. Assuming 10 independent orders with the same return probability, find the probability that exactly 2 are returned using the Binomial distribution.

> [!NOTE]
> Check the following 4 conditions to see if this is indeed Binomial 
> 	  Fixed Binary probability – Yes
> 	 Independent Trials – One return is not affecting the probability of different return – Yes
> 	 Fixed Number of Trial n – 10 in this case – yes. 
>     Exact number of outcome required- r – yes.
> All four conditions met .. This is indeed a Binomial distribution .
> Probability of returned order = p  = .10  q = 1-p = .9
> Number of trial  = n  = 10
> Exactly returned = r = 2
> The PMF for Binomial is given by   P(X=r) = c(n,r) * p^r*q^(n-r)
> P(X=2) = c(10,2) * .1^2 * .9^(8) = 10!/(2!*(10-2)!) *.01 *.4305 = .1937

For the setting in Question 22, find the probability that none of the 10 orders are returned. Also calculate the mean and variance of the number of returns.

> [!NOTE]
> P(X=0) = c(10,0) * p^0*q^10 = 10!/(10!*0!) * .1^0 * .9 ^10 = .3486
> For Binomial expected value and variance is given by the formula.
> E[X] = np = 10 * .1  = 1
> Var(X) = npq = 10 * .1 * .9 = .9

 Suppose the probability that a customer clicks a recommendation is 0.20. For 8 independent customers with the same click probability, find the probability that exactly 3 click the recommendation.

> [!NOTE]
> Check for Binomial  conditions 
> 1.	Fixed Binary probability – p = .2  : Yes. 
> 2.	Independent of Trial – Each customer clicking doesn’t affect the other – yes
> 3.	Number of trial fixed – n =8  - Yes. 
> 4.	Exact number of outcome required – r =3 : yes .
>    n = 8, p =.2, q=.8 , r =3
> P(X=3) = c(n,r) * p^r * q^(n-r) = 8!/(3!*5!) * .2^3 * .8 ^5 = 56 * .008 * .32768 = .1468

An Amazon support center receives an average of 4 calls per minute. Assuming a Poisson model, find the probability that exactly 2 calls arrive in the next minute.

> [!NOTE]
> Conditions for Poisson
> 1.	Constant avg rate  = Lambda = 4 per min  - Yes.
> 2.	Independent events  - one call doesn’t affect another – Yes. 
> 3.	No Simultaneous events – Yes 
> 4.	Fixed interval predict – yes    k = 2 calls in a min
> PMF Formula for Poisson distribution. 
> P(X=k) = lambda ^ k * e ^(-lambda) / k!
> P(X=2) = 4 ^2 * e ^4 / 2! = 16 * .01831/ 2! = .1465

 A warehouse receives an average of 6 urgent requests per hour. Assuming a Poisson model, find the probability of receiving no urgent requests in one hour. State the mean and variance.

> [!NOTE]
> Lambda = l =  6 per hour.
> k = no urgent request in one hour  =  0
> P(X=k) = l^k/ (k! e^l) 
> P(X=0) = 6^0 / (0! e^6) = 1/(e^6) = .0025
> For Poisson 
> E[X]  = lambda
> Var(X) = Lambda
> Hence Mean = Var =  6

Calculate 10C2 and 8C3 using the combination formula. Explain what 10C2 represents in a Binomial experiment involving 10 Amazon orders.

> [!NOTE]
> 10C2 = C(10,2) = 10!/(2!(10-2)!) =45   -> (ie. In context of question 22) This means there are 45 ways/combinations of returning 2 orders out of 10 orders 
> 8C3=C(8,3) = 8! /( 3! * 5!) = 56 


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  