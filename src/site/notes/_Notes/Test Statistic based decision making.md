---
{"dg-publish":true,"permalink":"/notes/test-statistic-based-decision-making/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.134+05:30","updated":"2026-12-29T16:26:04.135+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["11.Inferential Statistics - Hypothesis Testing Foundations"],"SubModule":["07."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Test Statistic"]}}
---

# Abstract

> [!NOTE] Test Statistic Method
>  Test statistic is simply a statistic of sample we choose to work with for testing. 
> 
> z-statistic and t-statistic are two such example of Test statistic.
>  
>  Use the value of test statistic to make the decision of rejecting H0
>  

---
# Breakdown

##  z-score vs z-statistic vs t-statistic

- z-score - applicable to any population in general.
- z-statistic - specific case of z-score applied to sample distribution of sample means
- t-statistic - specific case of z-statistic  when $sigma$ is unknown and we use sample SD (s) instead 
	- Note: [[_Notes/Variance\|Bessel's Correction]] - n-1 for calculating variance/sd of sample
	- for n > 30  t ~= z
$$
(" z-score  ") = z =((x - mu))/sigma  \  \ ("z-statistic") = z =((accent(x,-) - mu))/((sigma"/"sqrt(n)))  \  \
("t-statistic") = t =((accent(x,-) - mu))/((s"/"sqrt(n))) 
$$

## Procedure 

| #   | Code         | Description                                                                          | Formula / Example                                                                                                                                                                                                                                                                                                                     |
| --- | ------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | H            | State H0 & H1                                                                        | H0: u = u0, H1: u != u0                                                                                                                                                                                                                                                                                                               |
| 2   | T            | Choose Test Statistic T to work with                                                 | z-statistic, t-statistic                                                                                                                                                                                                                                                                                                              |
| 3   | T0           | Compute the value of Test Statistic T0                                               | $$T_0=z =((accent(x,-) - mu))/((sigma"/"sqrt(n))) "or" t =((accent(x,-) - mu ))/((s"/"sqrt(n)))$$                                                                                                                                                                                                                                     |
| 4   | T\*          | Lookup critical value  T\* = T($alpha$)<br> - For two tailed case T\* = T($alpha/2$) | From t-table or z-table<br>z\*= z @ .10 = 1.645<br>t\* = t @ .05,df=24 = 2.064 (looking up 2-tailed )<br>NOTE: t-table comes for 1-tailed and 2-tailed variants<br>if using 2-tailed t table for 1-tailed problems then<br>t*= t($alpha$/2) otherwise is t($alpha$). Viceversa when using 1-tailed <br>t-tables for 2-tailed problems |
| 5   | \|T0\| >= T* | **Reject H0** if  \|T0\| >= T\* <br>**Fail to Reject H**0 Otherwise                  | (Reject/Fail to Reject) H0                                                                                                                                                                                                                                                                                                            |
|     |              |                                                                                      |                                                                                                                                                                                                                                                                                                                                       |


---
# Case Studies

> [!example] Problem Statement
> Food delivery app claims its average delivery time is 30 minutes ($mu_0$ = 30) with a standard deviation sigma = 5 mins.
> A test a sample of **25 orders** at a 5% significance level 
> Sample mean was = ($accent(x,-)$) = 32.5 
>  n = 25
>  $mu$  = 30
>  $sigma$  = 5
>  $alpha$ = 0.05

> [!example] Using Test statistic (z-statistic)
> 1. Establish H0 and H1
> >  H0 : $mu$ = 30  H1 : $mu$ != 30
>  2. Choose test statistic - T
>  > T = z-statistic = z
>  3. Determine z0(T0)
> > SE =$sigma$/sqrt(n)= 5/sqrt(25) = 1
> > z0  = ($accent(x,-)$ - $mu$ ) / SE = 2.5/1.0 = 2.5
>  4. Lookup z* = $z_(a"/2")$ from the tables for alpha of 5%
>  > z*= z(.05/2)  = z(.975) = 1.96
>  5. Reject if z0 > z*
> >   2.5 > 1.96
> > Hence we Reject the H0

> [!example] Using t-statistic
> If $sigma$ was not know then we resort to samples SD (s)
> Then we have to use t-statistic and t-table instead of z-statistic and z-table
> Let us say computed s = 5. Then 
> 1. Establish H0 and H1
> >  H0 : $mu$ = 30   H1 : $mu$ != 30
>  2. Choose test statistic T
>  >  T = t-statistic = t
>  3.  Determine t0 (T0)
> > SE = s/sqrt(n) = 5/sqrt(25) = 1
> > t0 = ($accent(x,-)$ - $mu$ ) / SE = 2.5/1.0 = 2.5
>  4. Lookup t\*(T\*) from the t-table for alpha of 5% for df =n-1=24
>  > t\* = t($alpha/2$=.05/2, df=24)  =  2.064
>  5. Reject if t0 > t*
> > 2.5 > 2.064
> > Hence we Reject the H0




---
# Diverse



----
# References
Derived From ::  [[_Notes/Hypothesis Testing - Decision Making Methods\|Decision making methods]]
Related To ::   [[_Notes/Probability value based decision making\|Probability value based decision making]]  [[_Notes/Confidence Interval based decision making\|Confidence Interval based decision making]] 
Leads To ::  [[_Notes/Summary - Decision making methods\|Summary - Decision making methods]]
Opposes ::  