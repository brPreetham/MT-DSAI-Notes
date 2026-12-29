---
{"dg-publish":true,"permalink":"/notes/bernoulli-distribution/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.307+05:30","updated":"2026-12-29T16:26:03.307+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["07."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Binomial Distribution","BPD","BD","Binomial Process"]}}
---


# Abstract

> [!NOTE] Bernoulli Distribution
> Discrete Probability distribution with the following characteristics
>
> 1. Fixed Binary Probabilities: Probability of success and failure are given by p and q=1-p respectively
> 2. Single Trial : Contains Single trial/observation
> 3. Success/Failure : Models a single yes-or-no trial with two possible outcomes - Success (1) or Failure(0).

> [!success] Notations and PMF Formula
> $$
> & P(X = k) = p^k * q^(1-k) \ \
> & "Where:" \
> & k in {0,1} i . e  "Sample Space" \
> & p " is the Probability of success" \
> & q =(1-p) " is the Probability of failure"
> $$



---

# Breakdown

## Mean - Expected Value

> [!success] Notations and Formula
>
> $$
> & mu = E[X] = p
> $$

See [[_Notes/Bernoulli Distribution#Derivation of Mean\|#Derivation of Mean]] below.

## Variance & Standard Deviation

> [!success] Notations and Formula
>
> $$
> & "Variance" = sigma ^2 = p q \ \
> & S . D = sigma  = sqrt(p q) = sqrt( p(1-p))
> $$

See [[_Notes/Bernoulli Distribution#Derivation of Variance and SD.\|#Derivation of Variance and SD.]] below.

---

# Case Studies

---

# Diverse

## Derivation of Mean

> [!success] Derivation of Mean
>
> $$
> & E[X] = sum_(k in {0,1}) k * P(X=k) \ \
> & E[X] = 0 * P(X=0) + 1 * P(X=1)  \ \
> & E[X] = P(X=1) = p^1* q^(1-1) \ \
> & E[X] =  p
> $$

## Derivation of Variance and SD.

> [!Derivation]
>
> $$
>  & "Var"(X) = E[X^2] - E[X]^2  \
>  &  "As" X in {0,1}  -> X^2 in {1,0} =>  E[X] = E[X^2] \
>  & "Var"(X) = E[X] - E[X]^2 \
>  & "Since ..." E[X] = p \
>  & "Var"(X) = p - p^2 = p(1-p) = p q \
>  & "Var"(X) = sigma^2 =p q \
>  &  sigma = sqrt(p q) = sqrt(p (1-p))
> $$

## Practical application.

1. Modelling defects in a manufacturing QA - Help estimate probabilities of given number defects.

---

# References

Derived From :: [[_Notes/Discrete Probability Distribution\|Discrete Probability Distribution]] [[_Notes/Probability Distribution of a Random Variable\|Probability Distribution]]
Related To :: [[_Notes/Binomial Distribution\|Binomial Process]] [[_Notes/Poisson Distribution\|Poisson Distribution]]  
Leads To ::  
Opposes ::

