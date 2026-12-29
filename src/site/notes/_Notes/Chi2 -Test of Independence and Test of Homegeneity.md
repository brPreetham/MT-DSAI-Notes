---
{"dg-publish":true,"permalink":"/notes/chi2-test-of-independence-and-test-of-homegeneity/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.339+05:30","updated":"2026-12-29T16:26:03.339+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["13.Inferential Statistics – ANOVA & Chi2 "],"SubModule":["03.02 Chi2 Tests"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Chi2-Test of Idependence","Chi2-Test of Homogeneity"]}}
---

# Abstract

> [!Abstract] Chi2 - Test of Independence & Test of Homogeneity
> A two way contingency table test used to analyze categorical counts across rows and columns.
> -  Test of Independence : Determines association/independence of two categorical variables measured from single population/sample 
> -  Test of Homogeneity : Determines whether 2 or more independent populations/subgroups share same distribution across single categorical variable.


> [!NOTE] Notation and Formula
> $$
> & chi^2  = sum_(i=1)^r sum_(j=1)^c (O_"ij" - E_"ij")^2/E_"ij" " ... Test statistic" \ \
> & chi^2  = sum_(i=1)^r sum_(j=1)^c O_"ij"^2/E_"ij" - N   "  ... shortcut evaluation better suited for calculations" \ \
> & "Where " \ \
> & r    " ... Number of Rows in Contingency table" \ 
> & c    " ... Number of Columns in Contingency table" \ 
> & O_"ij"  " ... Observed count in ith row and jth col" \
> & E_"ij" = R_i times C_j "/" N  " ... Expected count in ith row and jth col" \
> & R_i = sum_(j=1)^c O_"ij" " ... Marginal total for row"  \
> & C_j = sum_(j=1)^r O_"ij" " ... Marginal total for col"  \
> & N = sum R_i = sum C_i " ... Grand total sample Size" \
> & d.f = (r-1) (c-1)" ... degrees of freedom" 
> $$

---
# Breakdown

## Test for Independence vs Homogeneity

- Same test static and math applies to both 
-  Data collection and phrasing of hypothesis change.

| Feature               | Test of Independence                                                            | Test of Homegeneity                                                                         |
| --------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| Sampling Design       | 1 sample drawn from 1 population<br>2 categorical variable recorded per subject | Multiple independent samples (one per subgroup/treated)<br>1 categorical variable recorded  |
| Sample total          | Grand Total (N) fixed in advance<br>Row and Col totals are random               | Row (or Col) totals for each sub group are fixed in advance                                 |
| Null Hypothesis<br>H0 | Var A and Var B are independent (not associated)                                | The distribution of categorical variable is the same<br>/homogeneous across the populations |
| Alt Hypothesis<br>H1  | Var A and Var B depedent(associated)                                            | Atleast one population has a different distribution.                                        |

# Why df = (r-1)x(c-1)?

- Eij = Ri x Cj  
	- (r-1) df  row wise
	- (c-1) df  col wise
	- (r-1)(c-1) df RxC wise.

## Process  - Hypothesis testing 

0. Prepare  - Document
	- Setup Rows and Cols of contingency table.
	- df = (r-1)(c-1)
	- N = Rows(or Col) Or GrandTotal 
1. State H0 and H1 and $alpha$ 
2. Calculate expected frequency
	- Ei = Ri x Cj / N   for each cell of table 
3. Compute test statistic x2 
	- $chi^2 = sum O_i^2 / E_i - N$
4. Lookup  p-value for test statistic  for df=(r-1)(c-1) Or  critical value $chi_(alpha,(r-1)(c-1))^2$ from the table.
5. Reject H0 if 
	- p > $alpha$
	- $chi^2 > chi_(alpha,d.f)^2$

---
# Case Studies
## Test of Independence (Single Sample, Two Variables) 

> [!example] Case Study 1: Testing Independence
> 
>**Scenario:** You randomly survey (N = 200) commuters and record both their 
>**Primary Commute Mode** (Metro vs. Car) and **Stress Level** (Low vs. High) to see if commute mode
> and stress are related (\(\alpha = 0.05\)).
> 
> 

 Answer:

 Step 0. Document variables

| Observed | Metro | Car | total |
| -------- | ----- | --- | ----- |
| Low      | 70    | 40  | 110   |
| High     | 30    | 60  | 90    |
| Total    | 100   | 100 | 200   |
df = (r-1)(c-1) = (2-1)(2-1) =1
 
 Step 1 : hypothesis
   H0 : There is no association b/w mode of travel and stress level
   H1 : There is dependence b/w mode of travel and stress level
   
  Step 2 : Calculated Expected

| Expected | Metro               | Car                | total |
| -------- | ------------------- | ------------------ | ----- |
| Low      | 100x110/200 = 55    | 100x110/200 = 55   | 110   |
| High     | 100 x 90 / 200 = 45 | 100 x 90 /200 = 45 | 90    |
| Total    | 100                 | 100                | 200   |
  
  Step 3 : Calculate test statistic T0
  X2 = SUM (Oij ^2/ Ei ) - N

| Expected | Metro    | Car       |
| -------- | -------- | --------- |
| Low      | 70x70/55 | 40x40x 55 |
| High     | 30x30/45 | 60x60/ 45 |
  SUM(Eij) = 218.1818
  T0 = 218.1818 - 200 = 18.1818
  
  Step 4 : Lookup T* = X2(.05, 1)
   T*  = 3.84
   
   Step 5: Reject H0 if |T0| > T*
   Yes T0  18.18.18 ! > T* 3.84
	reject H0
   Mode of commute and stress level have a statistically significant association at significance level of .05
  

## Test of Homogeneity (Multiple Samples, One Variable)

> [!example] Case Study 2: Test of Homogeneity (Multiple Samples, One Variable)
> A streaming company wants to know if the distribution of subscription tiers (**Basic, Standard, Premium**) is the same across three cities (**Bengaluru, Mumbai, and Delhi**).
> They take three separate random samples of fixed sizes: **150 users in Bengaluru**, **150 users in Mumbai**, and **100 users in Delhi** 
> N = 400 total. Test at alpha = 0.05.
> 
> 

Step 0 : Given

| Observed | Basic | Standard | Premium | RTotal |
| -------- | ----- | -------- | ------- | ------ |
| BLR      | 45    | 65       | 40      | 150    |
| Mum      | 35    | 70       | 45      | 150    |
| Del      | 40    | 45       | 15      | 100    |
| CTotal   | 120   | 180      | 100     | 400    |
N =400
df = (r-1)(c-1) = 2 x 2  = 4

Step1 : State H0
H0 : The subscription tier distribution is homogenous across cities
H1 : The subscription tier distribution is NOT homogenous across cities

Step2 : Calculate Expected

| Expected | Basic            | Standard          | Premium           |
| -------- | ---------------- | ----------------- | ----------------- |
| BLR      | 150x120/400 =45  | 150x180/400 =67.5 | 150x100/400=37.5  |
| Mum      | 150x120/400 =45  | 150x180/400 =67.5 | 150x100/400 =37.5 |
| Del      | 100 x 120/400=30 | 100x180/400=45    | 100x100/400=25    |
Step 3 : Calculate T0
T0 =x2 = SUM( O^2 / E) -N 
T0 =x2 = 411.4074 -400 = 11.4074 

Step 4: Lookup T* 
T* = X2(.05,4) = 9.49

Step 5 : Rejct if T0 > T*
Yes T0 11.4074 > T* 9.49
We reject H0 - There is statistically signifcant evidence at 5% significance level to show that the distribution is NOT Homogenous

---
# Diverse

- Association != Causation - Even if the test rejects H0. It only proves statistical association not causation - unless data is from randomize control trial

----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  