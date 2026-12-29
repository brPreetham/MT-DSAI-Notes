---
{"dg-publish":true,"permalink":"/notes/test-for-proportions-2-samples-test/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.130+05:30","updated":"2026-12-29T16:26:04.131+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["12.Inferential Statistics - Hypothesis Testing - Specific Tests"],"SubModule":["05."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["2-Sample Proportion Test"]}}
---

# Abstract

> [!NOTE] Paired Two sample tests
>  2 sample test of proportions, tests proportions derived from 2 sample sets to conclude if they are equal and thus come from the same population.

---
# Breakdown

- [[Summary - Decision making methods \| Standard Hypothesis Testing Process]] is applied for proportions as well.
- Only the way test statistic is calculated is difference. 
- Null hypothesis take the form
	- H0 : Proportion from Sample 1 $lt.eq.gt$ Proportions from Sample 2
## Core Calculation : Test statistic T0

$$
& T_0 = ( p_1 - p_2)/"SE" \ \
& "Where" \
& "SE"  = sqrt(accent(P,-)(1-accent(P,-))(1/n_1 + 1/n_2)) "   ...Pooled Standard Error" \ \
& accent(P,-) = (n_1 p_1 + n_2 p_2)/(n_1 + n_2) " ... Pooled proportion" \
& p_1, p_2  " ... Sample proportions" \
& n_1, n_2  " ... Sample Sizes" 
$$ 
- Observe the similarity b/w Test statistic formula and 2 sample test statistic 

## Steps for testing

- Follow the  [[_Notes/Summary - Decision making methods\|Standard Method of hypothesis testing]] 
- NOTE: We only use z-tables for proportions. We never use t-tables. 
	- if P0 is not available we substitute with $accent(p,hat)$ for calculating the SD.

---
# Case Studies

## 2 sample test for proportions

> [!example] Examples
> Steve owns a kiosk which sells two magazines - A and B in a month. 
> He buys 100 copies of magazine A out of which 78 were sold and 70 copies of magazine B out of which 65 were sold. 
> Is there enough evidence to say that magazine is B is more popular? 
> Test the claim using p-value technique. [Use α = 0.05].
> 
>  Answer:
>  n1 = 100  , p1 = 78/100  = .78
>  n2 = 70   ,  p2 = 65/70 = .9286
>  a = .05
>  
>  Pbar  = (n1 p1 + n2 p2)/ (n1 + n2)
>  Pbar  = (78 + 65)/ (100 + 70)
>  Pbar  = .8412
>  
>  SE = sqrt(Pbar(1-Pbar)x(1/n1 + 1/n2))
>  SE = sqrt(.8412(1-.8412)x(1/100 + 1/70))
>  SE = .057
>  
> 1. State 
>  H0: p1 >= p2    H1 : p1 < p2
>  
>  2. Chose  statistic 
>   z statistic always for proportions.
>   left tailed test
>  
>  3. Calculate Z0
>   t0 = (p1-p2)/SE
>   t0 = (.78 -.9286) /.057
>   t0 = -2.6070
>   
>   4. Look up T*(.05)
>   z* = z(.05) = -1.645
>   
>   5. Reject H0 if |t0| > |t*|
>   Yes  2.6070 > 1.645  so we reject the H0
>   There is no significant statistical evident to claim Magzine A is as popular or more as magazine. And we can conclude B is more popular than A statistically.
>   

#AMESRevision  Solve 1 or two more problems on this topic.






---
# Diverse


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  