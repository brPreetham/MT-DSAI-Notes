---
{"dg-publish":true,"permalink":"/notes/probability-value-based-decision-making/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.967+05:30","updated":"2026-12-29T16:26:03.968+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["11.Inferential Statistics - Hypothesis Testing Foundations"],"SubModule":["08."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["p-value","p-value method","probability value","Probability Value"]}}
---

# Abstract

> [!NOTE] p-value method
>  This method determines the probability (p-value) of chosen test-statistic being greater than or **equal to** computed value of test statistic and compares it to the significance level.
>  Note : Significance level itself is probability value.
>   
>  They Null hypothesis is rejected if the p-value is less than that of  the critical value. 
>  
>  Most widely used method for decision making hypothesis testing
>  

---
# Breakdown

## Procedure 

| #   | Code         | Description                                                                                                                                                                  | Formula / Example                                                                                                                                                            |
| --- | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | H            | State H0 & H1                                                                                                                                                                | H0: u = u0, H1: u != u0                                                                                                                                                      |
| 2   | T            | Choose Test Statistic T to work with                                                                                                                                         | z-statistic, t-statistic                                                                                                                                                     |
| 3   | T0           | Compute the value of Test Statistic T0                                                                                                                                       | $$T_0=z =((accent(x,-) - mu))/((sigma"/"sqrt(n))) "or" t =((accent(x,-) - mu ))/((s"/"sqrt(n)))$$                                                                            |
| 4   | p            | Calculate p-value <br> p  = 1 - P(T<= \|T0\|) ... for 1-tailed test<br> p  = 2 x (1 - P(T<= \|T0\|)) ... for 2-tailed test<br>Look up P(T<=\|T0\|) from the statistic table. | Lookup P(T<=T0) in t-table or z-table<br>NOTE: *t tables are specific to 1-tail <br>and 2-tail. No need to multiple by 2<br>if we lookup in corresponding tailed<br>t table* |
| 5   | p <= $alpha$ | **Reject H0** if  p<= $alpha$ **Fail to Reject H**0 Otherwise                                                                                                                | \[Reject/Fail to Reject] H0                                                                                                                                                  |


---
# Case Studies

> [!example] Problem Statement (Two Tailed)
> Food delivery app claims its average delivery time is 30 minutes ($mu_0$ = 30) with a population standard deviation  5 mins.
> A test a sample of **25 orders** at a 5% significance level 
> Sample mean was = ($accent(x,-)$) = 32.5 
>  n = 25
>  $mu$  = 30
>  $sigma$  = 5
>  $alpha$ = 0.05

> [!example] Using p-value
> 1. Establish H0 and H1
> >  H0 : $mu$ = 30  H1 : $mu$ != 30
>  2. Choose test statistic - T
>  > T = z = z-statistic as sigma is given
>  3. Determine z0(T0)
> > SE =$sigma$/sqrt(n)= 5/sqrt(25) = 1
> > z0  = ($accent(x,-)$ - $mu$ ) / SE = 2.5/1.0 = 2.5
>  4. Calculate p-value = P(T>T0) =2 x( 1 - P(T<= T0) )Look up P(T<=0) from the statistic table.
>  > p = 2 * (1 -P(T<=2.5)) = 2 * (1 - .99379) =2 * 0.00621 = 0.01242
>  5. Reject if p <= $alpha$
> >   .01242 <= .05
> > Hence we Reject the H0


---
# Diverse




----
# References
Derived From ::  [[_Notes/Hypothesis Testing - Decision Making Methods\|Decision making methods]]
Related To :: [[_Notes/Test Statistic based decision making\|Test Statistic based decision making]]  [[_Notes/Confidence Interval based decision making\|Confidence Interval based decision making]] 
Leads To ::  [[_Notes/Summary - Decision making methods\|Summary - Decision making methods]]
Opposes ::  