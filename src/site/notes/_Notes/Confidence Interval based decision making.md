---
{"dg-publish":true,"permalink":"/notes/confidence-interval-based-decision-making/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.400+05:30","updated":"2026-12-29T16:26:03.400+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["11.Inferential Statistics - Hypothesis Testing Foundations"],"SubModule":["09. "],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["ConfidenceInterval Method","CI Method"]}}
---

# Abstract

> [!NOTE] Confidence Interval method
>  This method determines [[_Notes/Confidence Interval\|Confidence Interval]] for the sample and checks if the claimed population parameter value lies within the confidence interval.
>  
>  They Null hypothesis is rejected if claimed population parameter doesn't belong to the C.I.
>  
>  Same method applies to 1-tail or 2-tail tests as we check the inclusion in the CI.

---
# Breakdown

## Procedure 

| #   | Code              | Description                                                                                                                      | Formula / Example                                      |
| --- | ----------------- | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| 1   | H                 | State H0 & H1                                                                                                                    | H0: u = u0, H1: u != u0                                |
| 2   | T                 | Choose Test Statistic T to work with                                                                                             | z-statistic, t-statistic                               |
| 3   | T*                | Lookup critical value T* for given significance level                                                                            | T\* is either z\* or t\*                               |
| 4   | CI                | Calculate CI - <br>Std Error = S.E = $(s.d)/sqrt(n)$<br>Margin of Error = M.E = T\* x SE, <br>CI = $accent(x,-) plus.minus$  M.E | $$"CI" = accent(x,-) plus.minus T^* *  sigma/sqrt(n)$$ |
| 5   | $mu_0 in.not C I$ | **Reject H0** if  $mu_0 in.not C I$ **Fail to Reject H**0 Otherwise                                                              | \[Reject/Fail to Reject] H0                            |

---
# Case Studies

> [!example] Problem Statement (Two Tailed)
> Food delivery app claims its average delivery time is 30 minutes ($mu_0$ = 30) with a population standard deviation  5 mins.
> A test a sample of **25 orders** at a 5% significance level 
> Sample mean was = ($accent(x,-)$) = 32.5 
>  n = 25
>  $mu_0$  = 30
>  $sigma$  = 5
>  $alpha$ = 0.05

> [!example] Using Confidence interval
> 1. Establish H0 and H1
> >  H0 : $mu$ = 30  H1 : $mu$ != 30
>  2. Choose test statistic - T
>  > T = z = z-statistic as sigma is given
>  3. Determine z*(T*)
>  > z* = z(.05) = 1.96
>  4. Calculate CI
> > SE =$sigma$/sqrt(n)= 5/sqrt(25) = 1
> > ME= z*  x SE = 1.96 x 1 = 1.96
> > CI = x- +/- ME = 32.5 +/- 1.96 = \[30.54, 34.46]
>  5. Reject if u0 doesnt belong to CI.
> >   u0 = 30 doesn't belong to the CI
> > Hence we Reject the H0
> > And conclude that claim of 30 mins is invalid


---
# Diverse




----
# References
Derived From ::  [[_Notes/Hypothesis Testing - Decision Making Methods\|Decision making methods]]
Related To :: [[_Notes/Test Statistic based decision making\|Test Statistic based decision making]]  [[_Notes/Probability value based decision making\|p-value]] 
Leads To ::  [[_Notes/Summary - Decision making methods\|Summary - Decision making methods]]
Opposes ::  