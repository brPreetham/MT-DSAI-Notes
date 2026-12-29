---
{"dg-publish":true,"permalink":"/notes/hypothesis-inferential-statistics/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.692+05:30","updated":"2026-12-29T16:26:03.692+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["11.Inferential Statistics - Hypothesis Testing Foundations"],"SubModule":["01."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Hypothesis"]}}
---

# Abstract

> [!NOTE] Hypothesis 
> is a claim about the population parameter.
> 


> [!NOTE] Notation and Formula
> $$
> & H " represents Hypothesis" \ \
> & H_0 --> "Null Hypothesis" \ \
> & H_a "Or" H_1 --> "Research or Alternative Hypothesis" \ \
> $$


---
# Breakdown

```mermaid
graph TD

A[Hypothesis]
B[Alternative or Research hypothesis]
C[Null hypothesis]

A --> B
A --> C
```

In Hypothesis testing the statistician always works with a pair of hypothesis. The Null hypothesis and the alternative hypothesis.
Null hypothesis is the complement of Alt hypothesis. And the goal is always to prove or disprove Null hypothesis

## Types of Hypothesis
### Alternative / Research Hypothesis

- Hypothesis contradicts the Null hypothesis and claim the change
- Denoted by $H_a$  or $H_1$
- Alternative hypothesis has the burden of proof
### Null Hypothesis

- Hypothesis which claims no change - Hypothesis of no change - posits the status quo
- Denoted by $H_0$
- Goal is to prove or disprove the NULL hypothesis. 
- Has the benefit of doubt and thus
	- Statisticians always talk in terms  of  H0 and not refer to H1.
		- Rejecting the H0
		- Failing to reject H0  
 
---
# Case Studies

> [!example] Examples of Hypothesis
> H : Average diameter of bolts manufactured is 200cm
> H: Drug A is more effective

> [!example] Alt and Null hypothesis.
> Avg  number of bolts produced by the manufacture as per his claim is 60
> Let X : The number of bolts produced per day
> u : Avg number of bolts manufactured in a day
> H0 (no change) : u  == 60
> H1 (change) : u  != 60
> 
> The new virus test kit take 20 hours less time than the usual test kit that takes 34 hours for result.
> Let X : number of hours taken by the test kit to produce results
> u : The average time taken to produce the result
> H0 (no change) : u >= (34-20)
> H1 (no change) : u < (34-20)
> 
> Analyst claims that Apple inc share price has outperformed itself by 13.5% 
> Let X: Share price value
> u : average share price
> u0 : share price of 2019
> H0 : u0 <= 1.135 u
> H1 : u0 > 1.135 u




---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  