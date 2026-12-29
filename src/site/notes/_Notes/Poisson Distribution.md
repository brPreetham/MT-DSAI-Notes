---
{"dg-publish":true,"permalink":"/notes/poisson-distribution/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.927+05:30","updated":"2026-12-29T16:26:03.929+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["09. "],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Poisson","PD","PPD"]}}
---

# Abstract

> [!NOTE]  Poisson Distribution
> Discrete Probability distribution with the following characteristics. 
> 1. Constant Avg Rate of Events: Events occur at constant average rate which doesn't change during a given interval
> 2. Independent Events: Each  Trial/Event is independent of all other Events
> 3. No Simultaneous: Two events cannot happen in the exact same instant.
> 4. Fixed Interval: Models the probability of given number of events happening in a fixed interval of space or time.
> 
> While Binomial counts successes over fixed number of Trial.
> Poisson counts number of occurrence of an event over continuous window without fixed limits on trial

> CISI - Abbreviation -  Constant avg Rate, Independent Trials, No Simultaneous Events, Fixed Interval

> [!success] Notations and PMF Formula
> $$
> & P(X = k) = (lambda ^k e^(-lambda))/ (k!) = (lambda ^k )/ (e^(lambda) k!) \ \
> & "Where:" \ \
> & k " is the exact Number of events we are interested in observing  " \
> & e " is Euler's constant" ( tilde.eq 2.71828)  \
> & lambda "  is the known Average rate of occurrence of events in the given interval" \ \
> & lambda  = n p  "   ...Calculate the rate when probablity of occurrence is given instead of rate"\ \
> & "Where : " \ 
> & n " is the window size in which we are trying to observe k event" \
> & p " is the probability of occurrence of each event"  \
> 
> $$


---
# Breakdown

##  Binomial --> Poisson

$$
& lim_(n arrow.r infinity , p arrow.r 0) "Binomial" -> "Poisson" \ \ 
$$


## Poisson --> Normal 

$$
& lim_( lambda  arrow.r "Large" > 10 ) "Poisson" -> "Normal" \ \ 
$$


## Mean - Expected Value 

> [!success] Notations and Formula
> $$
> & mu = E[X] = lambda 
> $$

See derivation below.

## Var & Standard Deviation 

> [!success] Notations and Formula
> $$
> & "Variance" = sigma ^2 = lambda  \ \
> & "S D" = sigma  = sqrt( lambda )
> $$

See derivation below.


---
# Case Studies

> [!example] Poisson Process - Call Center Arrivals
>  Support desk receives average of 3 calls/hour.
>  What is the probability of receiving exactly 2 call in next hour
> 
> $lambda$= Constant Avg Event occurrence rate = Rate of receiving calls = 3
> k = Exact number of events we are interested in observing over an hour  = 2
> 
> P(X=2) = $lambda$ ^k * e ^(-$lambda$) / k!
> P(X=2) = 3^2 * e^ (-3) / 2! = 9 * e^(-3 ) /2 = .2240 =22.4 %
>
> [!NOTE]
> >  The result is not intutive - Avg call rate is 3 but getting 2 calls is 22% doesn't make sense. We are talking about getting exactly 2 calls in the hour. But it might happen that we might get exactly 0, 3, 4 , 1, 10000  call in the hour as k become bigger and bigger probabibility gets smaller and smaller. However we should Sum up all the probabilities and get 1. i.e P(Exactly 0 calls)  + P(Exactly 1 call) .... P( tending to infinity calls) = 1


---
# Diverse
## Derivation of Mean

> [!success] Derivation of Mean
> $$
> & mu = E[X] = sum_(k=0) ^ infinity  k * P(X=k) \ 
> & E[X] = sum_(k=0) ^ infinity  k * (lambda ^k e  ^(-lambda ))/k! \ 
> & E[X] = sum_(k=0) ^ infinity  (lambda^k e^(-lambda ))/(k-1)! \
> & E[X] = sum_(k=0) ^ infinity lambda e^(-lambda ) (lambda^(k-1))/(k-1)! \
> & E[X] = lambda e^(-lambda ) sum_(k=0) ^ infinity  (lambda^(k-1))/(k-1)! \
> & "The infinite series  " sum_(k=0) ^ infinity  (lambda^(k-1))/(k-1)! "  is called Taylor series"\
> &  sum_(k=0) ^ infinity  (lambda^(k-1))/(k-1)!  " evaluates to " e^lambda "as " k arrow.r infinity  \ \
> & E[X] = lambda e^(-lambda ) sum_(k=0) ^ infinity  (lambda^(k-1))/(k-1)! \
> & E[X] = lambda e^(-lambda ) e^lambda \ \
> & E[X] = lambda 
> $$

## Derivation of Variance and SD.

> [!Derivation] 
> TODO


## Practical application.
1. Modelling defects in a manufacturing QA - Help estimate probabilities of given number defects.

----
# References
Derived From ::  [[_Notes/Discrete Probability Distribution\|Discrete Probability Distribution]]    [[_Notes/Probability Distribution of a Random Variable\|Probability Distribution]]
Related To ::  [[_Notes/Bernoulli Distribution\|Bernoulli Distribution]] [[_Notes/Binomial Distribution\|Binomial Process]] 
Leads To ::  
Opposes ::  