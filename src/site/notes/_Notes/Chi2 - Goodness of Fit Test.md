---
{"dg-publish":true,"permalink":"/notes/chi2-goodness-of-fit-test/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.336+05:30","updated":"2026-12-29T16:26:03.336+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["13.Inferential Statistics – ANOVA & Chi2 "],"SubModule":["03.01 Chi2 Tests"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Chi2 Goodness of fit test","Goodness of Fit tests"]}}
---

# Abstract

> [!Abstract] Chi2 - Goodness of Fit Test
> A one variable categorical hypothesis test based on chi2 distribution.
> Determines whether observed frequency from samples fits/matches the expected/claimed/theoretical probability distributions across the several categories.


> [!NOTE] Notation and Formula
> $$
> & chi^2  = sum_(i=1)^k (O_i - E_i)^2/E_i = (sum_(i=1)^k O_i^2/E_i) - N \ \
> & chi^2  = (sum_(i=1)^k O_i^2/E_i) - N   "  ... shortcut evaluation better suited for calculations" \ \
> & "Where " \ 
> & k  =  "Number of Categories" \ 
> & N  =  "Number of observations / Sample size" \ 
> & O_i = "Observed count in category i" \
> & E_i = "Expected count in category i" \
> & d.f = k - 1 - m  \
> & m = "Number of *Calculated Population Parameters* - *Sample Statistic* calculated from the given sample for substituing unknow Population Parameter" 
> $$



---
# Breakdown

## Setting up H0,H1

- H0 - Assumes Status Quo -  The population follows specific proportion distribution (p1,p2..pk)
- H1 - Population  doesn't follow specified proportion in at least 1 category
- Thus we are trying to fit the observed onto expected.

# Why df = k -1 - m ?

-  why k -1 
	- Once we know proportion for k-1 categories the kth category has to fill in the gap to make sum of proportions = 1
	- Hence the number of free variable is the system reduces from k observation to k-1 observations as kth has to comply.
- why  -m  (The Calculated Parameter constraint)
	- m  stand for the number of  "Sample statistic" that we calculate from sample data for usage in lieu of unknown "Population Parameter"
	- normally Population parameters are given but in case of unknow we have to rely on sample data to calculate unknown
	- Every such calculate parameter is calculated we are loosing a "free variable" in the system - hence the reduction in the df.
		- Every such calculation forces data to comply to an additional constraint  hence reducing the number free variables /df 

## Process  - Hypothesis testing 

0. Prepare  - Document
	- $alpha$  - Significance level
	- k  - Number of categories
	- df - k-1
	- pi -  Probabilities for all categories i in (1..k)
	- N -  Samples size or number of observations
1. State H0 and H1 and $alpha$ 
2. Calculate expected numbers for each category 
	- Ei = n x pi   for all k categories.
3. Compute test statistic x2 
	- $chi^2 = sum (O_i-E_i)^2 / E_i$
4. Lookup  p-value for test statistic  Or  critical value $chi_(alpha,d.f)^2$ from the table.
5. Reject H0 if 
	- p > $alpha$
	- $chi^2 > chi_(alpha,d.f)^2$

---
# Case Studies
## With m = 0

> [!example] Case Study 1: Testing a Claimed Distribution (Marketing Mix)
> A beverage company claims its variety packs contain **50% Cola, 30% Lemon, and 20% Orange**. 
> You sample n = 200 cans and observe **84 Cola, 68 Lemon, and 48 Orange**. 
> Test at $alpha$ = 0.05.
> 
> Answer:
> Step 0. Document variables
> a = .05
> n = 200
> k = 3
> m = 0
> df = 3-1-0  =2 
> pc,pl,po = .5, .3, .2
> Oc,Ol,Oo = 84,68,48
> 
> Step 1 : hypothesis
>   H0 :   pc,pl,po = .
>   H1 : atleast one flavor proportion is not matching the claim
>   
>  Step 2 : Calculated Expected
>  Ec,El,Eo  = n x pc , n x pl , n x po
>  Ec,El,Eo  = 200 x .5 , 200 x .3 , 200 x .2
>  Ec,El,Eo  = 100 , 60 , 40
>  
>  Step 3 : Calculate test statistic T0
>  X2 = SUM( Oi - Ei)^2/ Ei
>  X2 = (84-100)^2/100 + (68 - 60) ^ 2 / 60   + (48-40)^2/40
>  X2 = 5.2267
>  
>  Step 4 : Lookup T* = X2(.05, 2)
>   T*  = 5.99 
>   
>   Step 5: Reject H0 if |T0| > T*
>   No T0  5.2267 ! > T* 5.99
>   We fail to reject H0
>   There is on statistically Significant difference observed in the samples under .05 significance level to indicate company proportions are different than claimed.
>  

## With m != 9

> [!example] Case Study 1: Testing incoming call for Poisson distribution
> Suppose you record the number of customer support calls per minute over N = 100 minutes** 
> We  want to test if the data follows a Poisson distribution at alpha = 0.05:
> - **0 calls:** 22 minutes 
> - **1 call:** 34 minutes 
> - **2 calls:** 26 minutes 
> - **3 calls:** 12 minutes 
> - **4 calls:** 6 minutes (assume 0 minutes had 5+ calls)
> 
>  Approach: Assuming data follows poisson we calculate the expected frequencies for each group/category using poisson distribution principles. 
>  We then compare the same to actual observation. But for poison we need $lambda$ (constant rate) which is not given and thus we will calculate from data
>  This calculation will force us to loose 1 more degree of freedom   m =  1
>  
> Answer:
> Step 0. Document variables
> a = .05
> n = 100
> k = 5 - there is 5 categories
> 
>  $lambda$ = number of call per minute = ((0x22) + (1x34) + (2x26) + (3x12) + 4x6)/100 = 1.46
>  $lambda$ = 1.46
>  Poisson probability for each category at $lambda$ = 1.466
> p0,p1,p2,p3,p4 = .2322, .3391, .2475, .1205, .0607,  
> O0, O1,O2,O3,O4 = 22,34,26,12,6    ---> We can already see that observed closely follows poisson preditions.
> m =1
> df = k -1 -m = 3
>  
> Step 1 : hypothesis
>   H0: p0,p1,p2,p3,p4 = .2322, .3391, .2475, .1205, .0607,  
>   H1 : atleast one call categories  is not matching poisson probabilities
>   
>  Step 2 : Calculated Expected frequencies
> E0,E1,E2,E3,E4 = 100x.2322, 100x.3391, 100x.2475, 100x.1205,100x .0607,  
> E0,E1,E2,E3,E4 = 23.22, 33.91, 24.75, 12.05, 06.07,  
> O0, O1,O2,O3,O4 = 22,34,26,12,6   
> 
>  Step 3 : Calculate test statistic T0
>  X2 = SUM( Oi)^2/ Ei  - N
>  X2 = (23.22^2) /22 + (33.91 ^2)/34 + (24.75 ^ 2) / 26 + (12.05^2)/12 + (6.07^2)/6 - 100
>  T0 = X2 =0 .1290
>  
>  Step 4 : Lookup T* = X2(.05, 3)
>   T\*  = 7.81
>   
>   Step 5: Reject H0 if |T0| > T*
>   No T0  .1290 ! > T\* 7.81
>   We fail to reject H0
>   There is statistically Significant evidence  under .05 significance level to indicate that the call patter fit poisson distribution




---
# Diverse

- Goodness of fit doesn't tell us which is the offending category. It just tell if the expectation is met or not.



----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  