---
{"dg-publish":true,"permalink":"/notes/the-t-distribution/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.140+05:30","updated":"2026-12-29T16:26:04.141+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["09.Inferential Statistics - Sampling & Distribution"],"SubModule":["03."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["T-Distribution","Students T Distribution"]}}
---

# Abstract

> [!NOTE] Normal Distribution or Gaussian Distribution
> A continuous , bell shaped probability distribution (aka student's t distribution) that is used to estimate population parameters when the sample size is small and the population  standard deviation $sigma$ is not known
> 
> T Distribution is a sampling distribution of means for smaller sample sizes (n<=30 in theory, n<=120 in practices). The sample size n (actually n-1 = degrees of freedom) affects the shape of the probability distribution.  
> For larger sample size the (n>120) T-Distribution becomes more and more like a Normal Distribution.



> [!NOTE] Notation
>  X ~ t($nu$)  = $t_nu$ => Notation for t distribution. Where $nu$  = n-1 is degrees of freed
>  $lim(nu->infinity)   t(nu) -> N$   --->  For larger sample size the sample distribution becomes more and more like Normal distribution.


--- 
# Breakdown

## Degrees of Freedom

- The single parameter that governs the exact shape of the t-distribution. 
- $nu$ = df = n -1 , n: sample size

## Characteristics

- Just like Normal distribution it is symmetric around mean (mean == median = mean = 0)
- Heavier tails and flatter peaks when compared to normal distribution when compared to normal distribution
- Shapes controlled by degrees of freedom ($nu$)
- Different $nu$ shift the curve along the y axis
- Small n and thus $nu$  produces flat peak, heavy tails, larger critical values. 
- Larger n : $ s --> sigma$ tails slim down and peak raises.
- limiting cases
	- v --> infinity - t(v) --> N
	- v = 1 - t(v) --> Cauchy Distribution

![TheTDistribution.png\|649](/img/user/_Attachments/TheTDistribution.png)


## t Table - Cumulative probability

- [[_Notes/Normal Table\|Z-Table]] is used to find the probability associated with a range of normal distribution. 
- This is done because integration between two values of the pdf become very hard. 
- So we convert the bounds of the RV to the corresponding z-score bounds and look up the probability values associated with bounds of the z values from the [[_Notes/Normal Table\|Z-Table]]

---
# Case Studies

---
# Diverse


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  