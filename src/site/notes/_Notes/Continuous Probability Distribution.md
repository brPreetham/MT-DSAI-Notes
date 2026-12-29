---
{"dg-publish":true,"permalink":"/notes/continuous-probability-distribution/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.407+05:30","updated":"2026-12-29T16:26:03.408+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["11. "],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["PDF","Probability Density Funtion"]}}
---

# Abstract

> [!NOTE] Discrete Probability Distribution
> A [[_Notes/Probability Distribution of a Random Variable\|Probability Distribution]] that describes the probabilities of the values taken by a [[_Notes/Random Variable in Probability#Continuous RV\|Continuous RV]]


> [!NOTE] Probability Density Function
> The function that describes how densely probabilities are packed around a given value of Continuous RV is called Probability Density Function (PDF)

> [!Formula] Notation of PMF
> $$
> P(X=x) = f_X (x)  \ \ 
>  "OR" \ \   
>  P(X=x) = f(x)
> $$
> 



---
# Breakdown

```mermaid
graph TD

E[Continuous Probability Distribution]

J[Uniform Distribution]
K[Normal Distribution]

E --> J
E --> K

class E,J,K internal-link;
```

## Density is NOT the actual Probability

Unlike PMF, the X values are zero point and the probability of hitting a zero point value is always 0. Thus height of f(x) is not the probability of occurrence of  X=x

Probability is calculated by considering a non-zero area under the curve by considering a range.
 This the probability that given value of x to occur between a and b.
$$P(a lt.eq  X lt.eq  b) = integral_a ^b f(x) d x $$

![PMF_PDF_CDF.jpg](/img/user/_Attachments/PMF_PDF_CDF.jpg)

## Properties of Valid PDF

### Non-Negativity

$$
 0 lt.eq  f_X (x) \ \
"unlike PMF density function can be > 1" \ \
"But when integrating f(x) for proability, the probability <= 1 a-b is small value"
$$

### Total Probability Sums to 1

$$
 integral_(-infinity) ^ infinity   f_X (x) d x eq 1
$$


---
# Case Studies



---
# Diverse

Famous Continuous distribution 
1. [[_Notes/Normal Distribution\|Normal Distribution]]
2. [[Exponential Distribution\|Exponential Distribution]]

----
# References
Derived From ::  [[_Notes/Random Variable in Probability\|Random Variables]] [[_Notes/Probability Distribution of a Random Variable\|Probability Distribution]]
Related To ::  [[_Notes/Discrete Probability Distribution\|Discrete Probability Distribution]]
Leads To ::  
Opposes ::  