---
{"dg-publish":true,"permalink":"/notes/binomial-distribution/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.310+05:30","updated":"2026-12-29T16:26:03.310+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["08."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Binomial Distribution","BPD","BD","Binomial Process"]}}
---

# Abstract

> [!NOTE] Binomial Distribution (aka Binomial Process)
> Discrete Probability distribution with the following characteristics. 
> 1. Binary Outcomes : Each trial results in either success or failure at fixed probabilities (p, q=(1-p) respective probabilities.)
> 2. Independent Trials: Each Trials/Observation is independent of all other trial
> 3. n Fixed Number of Trials: The number of Trials/Observations in the experiment is fixed (represented by n)
> 4. k Success Probability: Predicts the probability of a specific number of successes(r) in fixed number trails(n)
> 

> BINK - Acronym for Conditions for Binomial Distribution

> [!success] Notations and PMF Formula
> $$
> & P(X = k "successes") = ""_n C_k * p^k * q^(n - k) \ \
> & "Where:" \ \
> & n " is Number of trials" \
> & k " is Number of trials out of n resulting in success" \
> & p " is the Probability of success" \
> & q =(1-p) " is the Probability of failure" \
> $$


---
# Breakdown

## Mean - Expected Value 

> [!success] Notations and Formula
> $$
> & mu = E[X] = n p
> $$

See derivation below.

## Var & Standard Deviation 

> [!success] Notations and Formula
> $$
> & "Variance" = sigma ^2 = n p q \ \
> & "S D" = sigma  = sqrt( n p q)
> $$

See derivation below.


---
# Case Studies

> [!example] Example of Binomial Proces
> Experiment : Series of 10 coin tosses of a fair coin.
> Find the probability of that trials resulting in 7 heads.
> 
> p = .5
> q = .5
> n = 10
> r = 7
> 
> P( 7 Heads ) = c(10,7) * p^7  *q^(10-7) = .117188



---
# Diverse

## Derivation of Mean

> [!Derivation] Derivation of Mean of Binomial Process
> $$
>  &  "Let" Y_i "be ith independent bernoulli trial of Binomial process" \ 
>  & E[Y_i] = p  "    ... from E[X] for Bernoulli distribution" \ \
>  & "Binominal distribution is collection" "of n independent Bernoulli trials." \ \
>  & "The Binomial RV X can be expreesed as" \ 
>  & X = Y_1+Y_2 + . . . + Y_n \
>  & E[X] = E[Y_1+Y_2 + . . . + Y_n] \
>  & E[X] = E[Y_1]+E[Y_2] + . . . + E[Y_n] \
>  & E[X] = n * p = n p
> $$


## Derivation of Variance and SD.

> [!Derivation] Derivation of Mean of Binomial Process
> $$
>  &  "Let" Y_i "be ith independent bernoulli trial of Binomial process" \ 
>  & "Var"[Y_i] = p q  "    ... from Var[X] for Bernoulli distribution" \ \
>  & "Binominal distribution is collection" "of n independent Bernoulli trials." \ \
>  & "The Binomial RV X can be expreesed as" \ 
>  & X = Y_1+Y_2 + . . . + Y_n \
>  & "Var"(X) = "Var"(Y_1+Y_2 + . . . + Y_n) \
>  & "Var"(X) = "Var"(Y_1) + "Var"(Y_2) + . . . + "Var"(Y_n) \
>  & "Var"(X) = p q + p q + . . . + p q \
>  & "Var"(X) = sigma^2 = n p q  \
>  & sigma = sqrt(n p q)  
> $$

## Practical application.
1. Modelling defects in a manufacturing QA - Help estimate probabilities of given number defects.

----
# References
Derived From ::  [[_Notes/Discrete Probability Distribution\|Discrete Probability Distribution]]    [[_Notes/Probability Distribution of a Random Variable\|Probability Distribution]]
Related To ::  [[_Notes/Bernoulli Distribution\|Bernoulli Distribution]] [[_Notes/Poisson Distribution\|Poisson Distribution]] 
Leads To ::  
Opposes ::  