---
{"dg-publish":true,"permalink":"/notes/comparison-bernoulli-vs-binomial-vs-poisson/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.371+05:30","updated":"2026-12-29T16:26:03.372+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["10. "],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!NOTE] Comparison - Bernoulli vs Binomial vs Poisson
>  How does each of the three distribution compare with each other.


---
# Breakdown

|                                                  | Bernoulli                | Binomial                        | Poisson                                                                                        |
| ------------------------------------------------ | ------------------------ | ------------------------------- | ---------------------------------------------------------------------------------------------- |
| Fixed Binary Probability of event Occurrence (p) | $checkmark$              | $checkmark$                     | $checkmark$                                                                                    |
| Trial Independence                               | NA                       | $checkmark$                     | $checkmark$                                                                                    |
| No. of Trials (n)                                | 1                        | n (Fixed)                       | $infinity$<br>n - no of occurrence in the unit length of window                                |
| Constant Avg Rate of event occurrence ($lambda$) | NA                       | NA                              | $$ lambda = n p$$                                                                              |
| Prediction (k)                                   | 1 success (k=1)          | k success <br>out of n          | k occurrence <br>in an unit time/space                                                         |
| PMF (P(X=k))                                     | $$ p^k . q^((1-k))$$     | $$ ""_n C_r * p^k.  q^((1-k))$$ | $$ (lambda ^k e^(-lambda))/ (k!) "or " (lambda ^k )/ (e^(lambda) k!)$$<br>                     |
| Expected Value<br>$mu$ = E[X]                    | $$E[X] = p$$             | $$E[X] = n p$$                  | $$E[X] = lambda $$ (nothing but np)                                                            |
| Variance<br>Var(X)                               | $$"Var"(X) = p q$$       | $$"Var"(X) = n p q$$            | $$"Var"(X) = lambda $$ (nothing but npq - as n-> $infinity$ p->0 q->1 and npq-> np = $lambda$) |
| Standard Deviation ($sigma$)                     | $$ sigma  = sqrt(p q) $$ | $$ sigma  = sqrt( n p q) $$     | $$ sigma  = sqrt( lambda ) $$                                                                  |


---
# Case Studies

> [!example] Examples
> Contents


---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  