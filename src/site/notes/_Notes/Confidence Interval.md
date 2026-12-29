---
{"dg-publish":true,"permalink":"/notes/confidence-interval/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.401+05:30","updated":"2026-12-29T16:26:03.402+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["10.Inferential Statistics - Estimations & Confidence Interval"],"SubModule":["04."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["CI"]}}
---

# Abstract

> [!NOTE] Confidence Interval
> CI is a type of interval estimate in which we state range of plausible value for the estimator and associated confidence level of finding the actually parameter in the range.  


> [!NOTE] Notation and Formula
> $$ 
> & "CI" = "Point Estimate" plus.minus "Margin of Error"  "   at a given confidence level"\ \
> & "CI" = "Point Estimate" plus.minus "Critical Value for given confidence level" * "Standard Error"   \ \
> & "CI" = accent(x,-) plus.minus z_(alpha "/2") * S . E   \ \ 
> & "CI" = accent(x,-) plus.minus z_(alpha "/2") *  sigma/sqrt(n)   \ \ 
> & "Where" \ \ 
> & accent(x,-)  "  is sample mean" \
> & alpha " is the significance level (probability of interval missing the true population parameter)" \  
> & z_(alpha"/2")  " is critical value from the standard normal distribution for the given value of " alpha \
> & sigma  " is Popultion Standard Deviation" \
> & n  " is the sample size" \
> & sigma /sqrt(n)  " is the standard error S. E" \  
> $$

> [!NOTE] Notation and Formula for Proportions.
> $$ 
> & "CI" = accent(p,\^) plus.minus z_(alpha"/2") * S . E  \ \
> & "CI" = accent(p,\^) plus.minus z_(alpha"/2") *  sqrt(accent(p,\^) (1-accent(p,\^)))/sqrt(n)  \ \
> & "Where" \ \ 
> & accent(p,\^)  "  is sample proportion" \
> $$


---
# Breakdown

## Significance level ($alpha$)

- Significance level denoted by $alpha$ 
- Level above which the values are considered statistically SIGNIFICANTLY different than those with in CI.
- Probability of Miss - Probability of Sampling method missing the true population parameter
- Probability of Sampling method capturing the population parameter is thus (1-$alpha$)

## Confidence Level

Confidence level is a measure how often the method of coming of CI captures the true parameter over repeated samples.

> [!NOTE] Confidence Level - Correct interpretation
> A confidence of  X% : 
>    
>   Does NOT imply X% probability of the CI having the population mean.
>   
>   It means X % of CIs built from samples of same size from the same population will contain population mean.
> 


| Confidence Level | $alpha$ , $alpha/2$ | Critical Value $z_alpha/2$<br>(from Std Normal Distribution - Z Table) | Interval Width  |
| ---------------- | ------------------- | ---------------------------------------------------------------------- | --------------- |
| 90%              | .1 , .05            | 1.645                                                                  | Narrower        |
| 95%              | .05 , 0.025         | 1.960                                                                  | Standard Choice |
| 99%              | .01 , .005          | 2.576                                                                  | Wider           |

![ConfidenceIntervals.jpg\|800](/img/user/_Attachments/ConfidenceIntervals.jpg)


## Margin of Error 

Margin of error is given by
$$
& "Margin of Error" = z_(alpha"/2") * S.E \
& "Where " \
& "S.E is "   sigma / sqrt(n)
$$
 since $z_(alpha/2)$ is fixed the margin of error reduces 
    as n (i.e size of my samples) increase 
    Variation in population (SD) decreases

We can calculate the  sample size n to produce  given margin of error 

$$
& "Calculating sample size to produce a given margin of error."  \ \
& "Margin of Error" = E = Z_(alpha"/2") * sigma/sqrt(n) \ \
& "OR" \ \
& n = Z_(alpha"/2")^2 * (sigma/E)^2
$$

---
# Case Studies

> [!example] Examples
> A sample of 64 students has mean study time xˉ=6.5 hours and known population standard deviation σ=2 hours.
> What is the 90% , 95% and 99% CIs.
> CI  = Point Estimate +/- Margin of Error
> Margin of Error  = $z_(alpha/2)$ * SE
> SE = $sigma/sqrt(n)$ 
>  SE = 2/sqrt(64) = 2/8 = .25
>  
>  ME(90%) = 1.645 \* .25 = .41125
>  ME(95%) = 1.96 \* .25 = .49
>  ME(99%) = 2.576 \* .25 = .644
>
> CI (90%) = 6.5 +/-  .41125
> CI (95%) = 6.5 +/-  .49
> CI (99%) = 6.5 +/-  .644
> 


---
# Diverse




----
# References
Derived From ::  [[_Notes/Interval Estimation\|Interval Estimation]]
Related To ::  
Leads To ::  [[_Notes/Hypothesis (Inferential Statistics)\|Hypothesis (Inferential Statistics)]]
Opposes ::  [[_Notes/Point Estimate\|Point Estimate]]