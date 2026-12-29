---
{"dg-publish":true,"permalink":"/notes/sampling-distribution/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.054+05:30","updated":"2026-12-29T16:26:04.054+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["09.Inferential Statistics - Sampling & Distribution"],"SubModule":["01."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!NOTE] Sampling Distribution
> is a distribution of (all possible values) of a statistic of all possible samples of given size drawn from the population.

> [!NOTE]
> This is generally done for mean of the samples. Sampling Distribution of Means. And is denoted by
> $$mu_accent(x,-)$$

---
# Breakdown

- Let say there a population of size N
- We choose a sample size of n
- Then we can draw k = C(N,n) samples from the population
- We then calculate a statistic (mean, var, zScore, sd..etc) and consider the statistic as an RV
- The result is a Sampling Distribution of the Statistic. 
	- In case if its mean - Sampling Distribution of Mean - Denoted by $mu_(accent(x,-))$
	- In case of Z Score - Sampling Distribution of Z-Scores -- which is a standard normal distribution. 
	- In case of proportions - Sampling Distribution of Proportion.

## Standard Error

Standard error is nothing but Standard deviation of Sampling Distribution. 
This measures how closely a sampling estimate represents the population parameter.

$$
& "Standard Error (S.E)"="Standard Deviation of Sampling Distribution" =  sigma / sqrt(n) \ \ 
& "Where" \
& n - "Sample Size"  \
& sigma - "Population S D"
$$
 
 Helpful in defining Margin of error  in [[_Notes/Confidence Interval\|Confidence Interval]]
 Helpful in Hypothesis testing


---
# Case Studies


---
# Diverse




----
# References
Derived From ::   [[_Notes/Probability Distribution of a Random Variable\|Probability Distribution]]
Related To ::  [[_Notes/Central Limit Theorem\|Central Limit Theorem]]
Leads To ::  
Opposes ::  