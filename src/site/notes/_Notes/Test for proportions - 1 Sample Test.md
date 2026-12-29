---
{"dg-publish":true,"permalink":"/notes/test-for-proportions-1-sample-test/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.124+05:30","updated":"2026-12-29T16:26:04.125+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["12.Inferential Statistics - Hypothesis Testing - Specific Tests"],"SubModule":["04."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["1-Sample Proportion Test"]}}
---

# Abstract

> [!NOTE] Paired Two sample tests
>  For qualitative data means and averages do not make sense hence we use proportions are used for summarizing the data. 
>  1 sample test of proportions, tests a proportions derived from a sample against a claimed population proportion.

---
# Breakdown

- [[Summary - Decision making methods \| Standard Hypothesis Testing Process]] is applied for proportions as well.
- Only the way test statistic is calculated is difference. 
- Null hypothesis take the form
	- H0 : The population proportion $lt.eq.gt$ to a claimed proportion P0
## Core Calculation : Test statistic T0

$$
& T_0 = (accent(p,hat) - P_0)/"SE" \ \
& "Where" \
& "SE"  = ("SD")/sqrt(n) "   ... Standard Error" \ \
& "SD"  = sigma = sqrt(P_0(1-P_0)) "   ... Population Standard Deviation" \  \
& "SD"  = sigma_p = sqrt(accent(p,hat)(1-accent(p,hat))) "   ... Sample Standard Deviation" \  \
& accent(p,hat)  " ... Sample proportion" \
& P_0  " ... Population proportion" \
& n  " ... Sample Size" 
$$ 
- Observe the similarity b/w Test statistic formula and 1 sample test statistic 

## Steps for testing

- Follow the  [[_Notes/Summary - Decision making methods\|Standard Method of hypothesis testing]] 
- NOTE: We only use z-tables for proportions. We never use t-tables. 
	- if P0 is not available we substitute with $accent(p,hat)$ for calculating the SD.

---
# Case Studies

## 1 sample test for proportions

> [!example] Examples
>From a sample 361 business owners had gone into bankruptcy due to recession. 
>On taking a survey, it was found that 105 of them had not consulted any professional for managing their finance before opening the business. 
>Test the null hypothesis that at most 25% of all businesses had not consulted before opening the business. 
>Test the claim using p-value technique. [Use α = 0.05].
>
>  Answer:
>  n = 361
>  p =  105/361 = .2909
>  P0 = .25
>  SE = sqrt( P0(1-p0)/n)
>  SE = sqrt( .25(.75) /361)
>  SE = sqrt( .25(.75) /361)
>  SE = .0228
>  
> 1. State 
>  H0: p <= .25    H1 : p > .25
>  
>  2. Chose  statistic 
>   z statistic always for proportions.
>  
>  3. Calculate Z0
>   t0 = (p-P0)/SE
>   t0 = (.2909 -.25) /.0228
>   t0 = 1.7939
>   
>   4. Look up T*(.05)
>   z* = z(.05) = +1.645
>   
>   5. Reject H0 if |t0| > |t*|
>   Yes  1.7939 > 1.645  so we reject the H0
>   We can conclude that more than of 25% business had consulted the finance professional before starting their business
>   

#AMESRevision  Solve 1 or two more problems on this topic.

> [!Example] Title
> A streaming platform claims that **70%** of its subscribers watch content primarily on a smart TV. 
> A product analyst suspects the actual proportion is **different** from 70%. 
> To test this, the analyst takes a random sample of **200 subscribers** and finds that **126** of them watch primarily on a smart TV. 
> Test the analyst's claim at a significance level of **α = 0.05**.
> 
> Answers: 
> P0 = .7
> p = 126/200  =  .63
> n = 200
> 
> 1. State Hypothesis 
>     H0: p == .7  H1: P != .7
> 2. Choose stats
> 	 Always z for proportions.
> 3. Calculate T0
> 	  SE  = sqrt(P0(1-P0)/n)
> 	  SE  = sqrt(.7(1-.7)/200) 
> 	  SE  =  sqer(.7 * (.3)/200)
> 	  SE  = .0324
> 	  
> 	  z0 = (p-P0) / SE
> 	  z0 = (.63-.7) / .0324
> 	  z0 = .07 / .0324
> 	  z0 =  -2.1605
> 1. Look up Critical value
> 	  z* = z (a/2) = z(.025)
> 	  z* = 1.96
> 2. Reject H0 if |z0| > Z*
> 	Yes 2.1605 > 1.96 Reject H0
> 	 We conclude that 70% doesn't watch on smart TV.




---
# Diverse


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  