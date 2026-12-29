---
{"dg-publish":true,"permalink":"/notes/probability-distribution-of-a-random-variable/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.955+05:30","updated":"2026-12-29T16:26:03.956+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["02."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Probability Distribution"]}}
---

# Abstract

> [!NOTE] Probability Distribution 
> is a mathematical description of frequency or likelihood of occurrence of each value in the [[_Notes/Samples Space of Probabilistic Experiement\|Sample Space]] of a [[_Notes/Random or Probabilistic Experiment\|Random Experiment]]. 
>  OR more Formally.
>  It is a table, function or graph which describes probability of occurrence of each value associated with the [[_Notes/Random Variable in Probability\|Random Variables]]

> [!Formula] Notation
> Probability of RV X taking the value x is described by the function f(x)
> $$
> P(X=x) = f(x)
> $$


---
# Breakdown

## Intuition

> [!NOTE] Intuition
> Simply put it states the probability of occurrence  of given value of the Random Variable among all the values that it can taken


## Types of Probability Distribution.

```mermaid
graph LR
A[Probability Distribution]

D[Discrete Probability Distribution]
E[Continuous Probability Distribution]

F[Bernoulli Distribution]
G[Binomial Distribution]
H[Poisson Distribution]
I[Uniform Distribution]

J[Uniform Distribution]
K[Normal Distribution]


A --> D
A --> E

D --> F
D --> G
D --> H
D --> I

E --> J
E --> K

class A,D,E,F,G,H,I,J,K internal-link;
```


---
# Case Studies

> [!example] Rolling of a dice
> X = Face value of the die
> $Omega$ = {1,2,3,4,5,6}
> P(X=x)  = f(x) = 1/6
> i.e each value is equally like. 


---
# Diverse




----
# References
Derived From ::  [[_Notes/Random Variable in Probability\|Random Variables]]
Related To ::  
Leads To ::  [[Probability Mass Function\|Probability Mass Function]]  [[Probability Density Function\|Probability Density Function]]  [[Cumulative Distribution  Function\|Cumulative Distribution  Function]]
Opposes ::  