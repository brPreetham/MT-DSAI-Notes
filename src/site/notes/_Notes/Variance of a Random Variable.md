---
{"dg-publish":true,"permalink":"/notes/variance-of-a-random-variable/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.205+05:30","updated":"2026-12-29T16:26:04.205+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["04."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Variance of a Random Variable"]}}
---

# Abstract

> [!NOTE] Variance of a Random Variable
> Its mathematical square of deviation of individual values from that of mean.
> 

> [!check] Notation/Formula
> $$ "Var"(X) = sigma^2 = sum_(i=1)^N (X_i - mu)^2 = sum_(i=1)^N (X_i - E[X])^2 $$

> [!check] Shortcut Formula
> $$ "Var"(X) = E[X^2] - E[X]^2  $$


---
# Breakdown

Variance measures the variability in the distribution of the RV.

## For [[_Notes/Discrete Probability Distribution\|Discrete Probability Distribution]]

$$
"Var"(X) = sum_("all" x) (x-E[X])^2.p_X (x)
$$

## For [[_Notes/Continuous Probability Distribution\|Continuous Probability Distribution]]


$$
"Var"(X) = integral_(a) ^ b  (x-E[X])^2.f_X (x) d x
$$


---
# Case Studies

> [!example] Examples
> X  - Rolling a dice 
> E[X] =  3.5
> Var(X ) = (1-3.5)^2 +(2-3.5)^2 + (3-3.5)^2 +(4-3.5)^2 + (5-3.5)^2 + (6-3.5)^2
> Var(X) = 2.5^2 * 2 + 1.5^2 *2 + .5^2 *2
>    = 12.5 + 4.5 + .5 = 17.5


---
# Diverse

## Relationship between Variance and [[_Notes/Expected Value of Random Variable(Probability)\|Expected Value]]

> [!tip] Derivation.
> $$
> "Var"(X) = sum(x-mu) ^ 2. f(x) \ \
> "Var"(X) = sum(x^2-2.x.mu + mu^2) . f(x) \ \
> "Var"(X) = sum(x^2.f(x) -2.x.mu . f(x) + mu^2.f(x)) \ \
> "Var"(X) = sum(x^2.f(x) -2.x.f(x).mu + mu^2.f(x)) \ \
> "Var"(X) = sum(x^2.f(x) -2.mu .mu + mu^2.f(x)) \ \
> "Var"(X) = sum(x^2.f(x)) - 2.mu ^2 + mu ^2 sum f(x) \ \
> "By Law of The Unconcious Statistician (LOTUS)......  " \ \  sum x^2.f(x) = E[X^2] \ \
> "By Definition...... " mu = E[X] \ \
> "Sum of all probs is 1..... "  sum(f(x)) = 1 \ \
> "Var"(X) = E[X^2] - 2. E[X]^2 + mu^2 \ \
> "Var"(X) = E[X^2] - 2. E[X]^2 + E[X] ^2 \ \
> "Var"(X) = E[X^2] - E[X]^2 
> $$

----
# References
Derived From ::  [[_Notes/Random Variable in Probability\|Random Variables]]
Related To ::  [[_Notes/Variance\|Variance]] [[_Notes/Mean\|Mean]] [[_Notes/Expected Value of Random Variable(Probability)\|Expected Value]]
Leads To ::  
Opposes ::  