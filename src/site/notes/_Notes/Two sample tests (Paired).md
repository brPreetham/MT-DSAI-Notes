---
{"dg-publish":true,"permalink":"/notes/two-sample-tests-paired/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.155+05:30","updated":"2026-12-29T16:26:04.155+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["12.Inferential Statistics - Hypothesis Testing - Specific Tests"],"SubModule":["02."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Paired 2-Sample Test","Paired Two Sample Test"]}}
---

# Abstract

> [!NOTE] Paired Two sample tests
>  Paired 2-Sample Test : Aid in Testing for dependence/correlation of two RVs from same system or distribution
>  A sample is a pair of n observations
>  
>  Ex: A energy drink  sales increase  correlation with  ad campaign with well know athlete

---
# Breakdown

## Pairwise data and difference

- Let (X,Y) be the Paired Random variables with $(mu_x, mu_y)$ as their individual mean.
- Let D = (X - Y) , random variable tracking the difference between X and Y. 
-  $mu_d = mu_x - mu_y$
- D follows a normal distribution just like X, Y

## Core Calculation : Test statistic T0

$$
& T_0 = (accent(d,-) - mu_d)/"SE" \ \
& "Where" \
& "SE"  = s_d/sqrt( n) "   ... Standard Error" \ 
& accent(d,-)  " ... Mean of D" \
& s_d  " ... Sample Standard deviation of D" \
& n  " ... Sample Size" \
$$ 

## Steps for testing

- Follow the  [[_Notes/Summary - Decision making methods\|Standard Method of hypothesis testing]] 

---
# Case Studies

## Paired Sample test.

> [!example] Examples
> An energy drink distributor claims that a new advertisement poster, featuring a life-size picture of a well-known athlete. 
> For a random sample of 10 outlets, the following data was collected. 
>  Before(X) : 33, 32, 38, 45, 37, 47, 48, 41, 45
>  After (Y)  : 42, 35, 31, 41, 37, 36, 49, 49, 48 
> Test that the null hypothesis that there the advertisement was effective in increasing the sales. Use alpha = 0.05
>  
>  Answer:
>  n = n
>  d = -9, -3, 7, 4, 0,11, -1, -8,-3
>  Ux = 40.67
>  Uy = 40.88
>  ud = -.21
>  dbar = -.2222
>  var = 43.694
>  s = 6.6101
>  SE = s/sqrt(9) = 6.6101/3 = 2.2034
>  
> 1. State 
>  H0: ud <= 0    H1 : ud > 0
>  
>  2. Chose T
>  Since sample population sd is not given we work with T distribution.
>  df = v = n-1= 8
>  
>  3. Calculate Z0
>   t0 = dbar - ud / SE  
>   t0 = -.2222 - 0 / 2.2034
>   t0 = -.0998
>   
>   4. Look up t*(.05)
>  Since this is a right tailed test we lookup for a =0.05
>   t* = t(.05, df=8) = -1.860
>   
>   5. Reject H0 if |t0| > |t*|
>   NO  .1093 !> 1.860  so we fail to Reject H0
>   We cannot conclude that ad campaign has made statistically significant difference 
>   



---
# Diverse


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  