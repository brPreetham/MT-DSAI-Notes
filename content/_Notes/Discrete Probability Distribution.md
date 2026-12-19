---
Semester:
  - Sem 1
Subject:
  - AMES
Session:
  - Session 02
Module:
  - 08.RandomVariables & Probability Distribution
SubModule:
  - "01.02"
Status:
  - Done
DueDate:
tags:
  - "#MTech"
  - "#DSAI"
  - "#AMES"
aliases:
  - Probability Mass Function
  - PMF
---
# Abstract

> [!NOTE] Discrete Probability Distribution
> A [[Probability Distribution of a Random Variable|Probability Distribution]] that describes the probabilities of the values taken by a [[Random Variable in Probability#Discrete RV|Discrete RV]]


> [!NOTE] Probability Mass Function
> The function that describes that probability distributions of Discrete RV is called Probability Mass Function (PMF)

> [!Formula] Notation of PMF
> $$
> P(X=x) = p_X (x)  \ \ 
>  "OR" \ \   
>  P(X=x) = f(x)
> $$
> 

---
# Breakdown

```mermaid
graph TD
A["<a class='internal-link' href='Discrete Probability Distribution'>Discrete Proabability Distribution</a>"]
B["<a class='internal-link' href='Uniform probability distribution'>Uniform Probability Distribution</a>"]
C["<a class='internal-link' href='Bernoulli Distribution'>Bernoull</a>"]
D["<a class='internal-link' href='Binomial Distribution'>Binomial </a>"]
E["<a class='internal-link' href='Poisson Distribution'> Poisson </a>"]

A --> B
A --> C
A --> D
A --> E
```

## Why "Mass" for PMF ??

In discrete distribution each value of X is a Discrete/Quantum values which has a non-zero Mass unlike the [[Continuous Probability Distribution]] where each value of the RV is a point value without any associated Mass. 

The discrete distribution represents this a Non-Zero Area blocks as opposed to thin zero area lines of continuous distribution

![[PMF_PDF_CDF.jpg]]


## Properties of  Valid PMF

### Calculation

$$
P(X=x) = "Frequency of the RV having value x " / "Summation of frequencies of RV having any value"
$$
### Non-Negativity or range

$$
 0 lt.eq  p_X (x) lt.eq 1
$$

### Total Probability Sums to 1

$$
 sum_(forall x)  p_X (x) eq 1
$$

### Zero Probability Outside the Support

$$
  p_X (x) eq 0   "  ... " forall x in.not Omega 
$$
---
# Case Studies

> [!example] Examples
> X = Values of dice roll
> PMF = pX(x) = f(x) = 1/6
> 


---
# Diverse

Standard discrete distributions. 
1. [[Bernoulli Distribution]]
2. [[Binomial Distribution]]
3. [[Poisson Distribution]]

## Bernoulli vs Binomial vs Poisson. 
 ![[Comparison - Bernoulli vs Binomial vs Poisson#Breakdown]]


----
# References
Derived From ::  [[Probability Distribution of a Random Variable|Probability Distribution]]
Related To ::  [[Random Variable in Probability]]
Leads To ::  [[Binomial Distribution]] [[Poisson Distribution]] [[Bernoulli Distribution]] [[Expected Value of Random Variable(Probability)|Expected Value]] [[Variance of a Random Variable]]
Opposes ::  