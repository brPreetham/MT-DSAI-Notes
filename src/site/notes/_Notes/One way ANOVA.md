---
{"dg-publish":true,"permalink":"/notes/one-way-anova/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.884+05:30","updated":"2026-12-29T16:26:03.885+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["13.Inferential Statistics – ANOVA & Chi2 "],"SubModule":["04.01 ANOVA"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["One Way ANOVA","Analysis of Variance"]}}
---

# Abstract

> [!Abstract] One Way ANOVA 
>  ANOVA test (Test for equal means) for 
>  - A Single categorical independent variable (factor) with k levels/treatments  
> 	 - Ex: Four Machines A, B, C, D - Category/Factor -> Machine   Level/Treatments -> 4
>  - on continuous quantitative dependent variable.
> 	 - Ex: Average defect rate across four machines ->Continuous/Quantitative Variable : Mean Defect rate 

> [!NOTE] Notation and Formula
> $$
> & "SST" = sum_(j=1)^k sum_(i=1)^n_j (x_"ij" - accent(x,-)) ^ 2  " ... Sum of Squared differences Total(of all observations w.r.t Grand mean)" \ 
> & "      SST" = sum_(j=1)^k sum_(i=1)^n_j (x_"ij"^2) - N accent(x,-) ^ 2  " ... Shorcut for calculation" \ \
> & "SSB" = sum_(j=1)^k n_j (accent(x,-)_j - accent(x,-)) ^ 2  " ... Sum of Squared differences Between (Grannd mean w.r.t treatment means)" \ 
> & "      SSB" = sum_(j=1)^k n_j (accent(x,-)_j ^2) - N accent(x,-) ^ 2  " ...Shortcut for calculation" \ 
> & "           SSB" = N_J sum_(j=1)^k (accent(x,-)_j ^2) - N accent(x,-) ^ 2  " ...Special Case - Shortcut for calculation when nj = NJ for all values of j" \ \
> & "SSW" = sum_(j=1)^k n_j (x_"ij" - accent(x,-)_j) ^ 2  " ... Sum of Squared differences of With-in (Treatment Observations w.r.t treatment mean)" \ 
> & "     SSW" = "SST - SSB"   " ... Short cut evaluation" \ \ 
> & "Where " \ \
> & k : "Number of treament groups/factor levels" \
> & n_j :"Sample size in group j (each group size might be different)" \
> & N :"Total number of observation" sum_(j=1)^k n_j \
> & x_"ij" :" ith observation in the jth group/treatment" \
> & accent(x,-)_j :"Sample mean of Group j" \
> & accent(x,-) :"Grand Mean .. mean across all observations of all groups." \
> $$



---
# Breakdown

## Core concepts.

### Total differences = Difference within Treatment + Difference Across (between) Treatment

- SST = Overall Difference of each observation from Grand mean is given by  $(x_"ij"-accent(x,-))$ can be split as 
	- $(x_"ij"-accent(x,-)) = (accent(x,-)_j - accent(x,-)) + (x_"ij"  - accent(x,-)_j)$
- SSB = Difference between treatment is given by  $(accent(x,-)_j - accent(x,-))$
- SSW = Difference within treatment is given by $(x_"ij"  - accent(x,-)_j)$

-  Thus :  SST = SSW - SSB
### ANOVA Table

| **Source of Variation** | **SS**          | **df** | **MS (SS / df)**  | **F**   |
| ----------------------- | --------------- | ------ | ----------------- | ------- |
| **Between (Treatment)** | SSB             | k - 1  | MSB = SSB/(k - 1) |         |
| **Total**               | SST             | N-1    |                   | MSB/MSW |
| **Within (Error)**      | SSW = SST - SSB | N - k  | MSW = SSW/(N - k) |         |
### Degree of Freedom

- Across/Between Treatment df1: k -1 
	- k treatments  -> k-1 df 
- Within Treatment df2: N - k
	- SSW = sum of sum of squared difference with mean of  each of the treatments
	- We lose 1 df for calculating sum of squared difference with each mean
	- There are k such treatments so overall df = N -k
- Overall Sample/Population df = df1+df2 = N -1 
	- N observation -> N-1 df
	- df is additive.
## Process for testing One Way ANOVA
### Step 0: List given and Calculate Basic.
- Tabulate group/treatment data (j =1,2...k)
	- k: Treatment/Group Size
	- $n_j$: Treatment size 
	- $s_j^2$: Treatment Variances 
- $alpha$ : Significance level
- Calculate 
	- N = $sum n_j$ - Total sample size
	- $accent(x,-) = sum(x_"ij")/N$ - Grand Mean
	- CF =N $accent(x,-)^2$
	- $sum(x^2)$
	- Degrees of Freedeom
		- df1 = k -1  ... for Numerator
		- df2 = N - k  ... for Denominator
		- dfTotal = df2-df1 = N - 1 ... total df
### Step 1 : State H0 and H1
- H0 : $mu_1=mu_2=...=mu_n$
- H1 : Atleast one of the population mean $mu_j$ differs from others.

### Step 2 : Calculate SSB and SSW

- SST = $sum_(j=1)^k sum_(i=1)^n_j (x_"ij"^2) - N accent(x,-) ^ 2$
 
- SSB  = $sum_(j=1)^k n_j (accent(x,-)_j - accent(x,-))$    

- SSW = SST - SSB 
  
### Step 3  : Core calculation  - ANOVA Table  and T0 = Test- Statistic

| **Source of Variation** | **SS**          | **df**             | **MS (SS / df)**  | **F**   |
| ----------------------- | --------------- | ------------------ | ----------------- | ------- |
| **Between (Treatment)** | SSB             | df1 = k - 1        | MSB = SSB/(k - 1) | MSB/MSW |
| **Within (Error)**      | SSW = SST - SSB | df2=N - k          | MSW = SSW/(N - k) |         |
| **Total**               | SST             | dft = df1+df2= N-1 |                   |         |
### Step 4 : Look up T*

- From F-Table look up T*

### Step 5 : Reject if

- T0 > T*

---
# Case Studies

> [!example] Case Study 1: Comparing Three Study Techniques (k = 3, N = 12)
>  **Scenario:** Students are randomly split into 3 groups nj = 4 per group using different study methods, and their quiz scores (out of 20) are recorded. 
>  Test at α = 0.05:
> - **Method A:** 12, 14, 13, 13 --> $accent(x,-)_A$= 13 
> - **Method B:** 15, 17, 16, 16 --> $accent(x,-)_B$= 16
> - **Method C:** 11, 13, 12, 12 --> $accent(x,-)_C$= 12 
> 
> Step 0 : Givens
>  k =3 
>  N =12
>  nj =4
>  df1 = k -1 = 2
>  df2 = N - k = 9
>  a = .05
>  sum(X) = 164
>  sum(X^2) = 2282
>  $accent(x,-)$= 4/(4x3) (13+16_12) = (13+16+12) / 3 = 13.667
> 
>  
>  Step 1: State H0 and H1
>  H0 : $mu_A = mu_B = mu_C$
>  H1 : At least 1 of the means is different
>  
>  Step 2: Basic calculation (SST, SSB )  
>  - SST = $sum_(j=1)^k sum_(i=1)^n_j (x_"ij"^2) - N accent(x,-) ^ 2$
>  - SST = sum(X^2) - sum(x)^2 /N
>  - SST = 40.667
>   
>   - SSB  = $sum_(j=1)^k n_j (accent(x,-)_j - accent(x,-))^2$   
>   - SSB  = $sum_(j=1)^k n_j (accent(x,-)_j - accent(x,-))$   
>   - SSB  = 4 x(13 - 13.667)^2 + 4 (16-13.667)^2 +4(12-13.667)^2
>   - SSB  = 4 x ((13 +  16 + 12- 3x13.667))
>   - SSB  = 34.667
>   - 
>   - SSW = SST - SSB 
>   - SSW = 40.67 -34.67 
>   - SSW = 6
>  
>  Step 3 : Core calculation : Anova Table.

| **Source of Variation** | **SS**      | **df**  | **MS (SS / df)**       | **F**                               |
| ----------------------- | ----------- | ------- | ---------------------- | ----------------------------------- |
| **Between (Treatment)** | SSB = 34.67 | k-1=2   | SSB/dfb=34.67/2=17.335 | T0 =F = MSB/MSW = 17.336/.667=25.98 |
| **Within (Error)**      | SSW = 6     | N-k =9  | SSW/dfw = 6/9=.667     |                                     |
| **Total**               | SST = 40.67 | N-1 =11 |                        |                                     |
Step 4. Lookup Critical Value T* 
   T* = F(.05, df1=2,df2=9=) = 4.26 #AMESRevision  Look up .05 and .005 in the F table. 

Step: Rejet H0 if T0 > T*
yes T0 25.98 > T* 4.26 we rejcect H0
There is no statistically significant evidence at 5% significance to establish that all study methods produce the same result. 


> [!example] Case Study 2: Delivery Times Across Three App Platforms
> A restaurant manager in Bengaluru wants to know if the average delivery time (in minutes) differs 
> across three food delivery platforms (**Swiggy, Zomato, and Magicpin**).
> 
> They randomly sample **4 orders per platform** and record the delivery times below. Test at **α = 0.05**:
> 
> - **Platform A:** 22, 26, 24, 24 
> - **Platform B:** 30, 34, 32, 32 
> - **Platform C:** 25, 29, 27, 27

Answer : 
Step 0 : Given
k = 3
N = 12
nj=4
xbar = 27.667
sum(xij) = 332
sum(xij^2) =9340
a =.05
XbarA = 24
XbarB=  32
XbarC =  27

Step 1: State H0 and H1
 H0 : MeanA = MeanB =MeanC
 H1 : Atleast 1 of the three means is different from the other two treatment.

Step 2 : Basic Calculation.

SST  = Sum(x^2) - N xbar^2
SST  = 9340 - 12 x  27.667^2
SST  = 154.6445

SSB  = nj x sum(xbarj^2)  - N* xbar^2
SSB  = 4  x 2329  - 12* 27.667^2
SSB  = 130.4453

Step 3 : Core calculation : anova table


| Var Source         | SSx                     | df                  | MSx                             | T0=F                                 |
| ------------------ | ----------------------- | ------------------- | ------------------------------- | ------------------------------------ |
| Between Treatments | SSB=130.445             | df1= k -1 = 2       | MSB=SSB/df1 =130.445/2 =65.2225 | T0=F= MSB/MSW = 65.225/2.668=24.4472 |
| Within Treatments  | SSW = SST-SSB = 24.1992 | df2= n-k = 12 -3 =9 | MSW=SSW/df2 = 24.1992/9 =2.688  |                                      |
| Total              | SST = 154.6445          | dft = N-1 = 11      |                                 |                                      |

Step 4: Look up T*
 
 T* = F(.05, df1=2, df2=9) = 4.26

Step 5: reject H0 if T0 > T*
Yes T0 (24.4472) > T*(4.26)
We reject H0. There is no statistically significant evidence to claim that mean delivery times across delivery platforms are the same. #AMESRevision 
We reject H0. There is  statistical  evidence at 5% significance to conclude **at least one delivery platform has different mean delivery time as compared to others.**  --> Preferred wording.

> [!Example]  Battery Life Across Four Smartphone Brands
> A tech reviewer tests the screen-on battery life (in hours) of **four smartphone brands** (**Brand A, Brand B, Brand C, and Brand D**).
> Due to device availability, the sample sizes are slightly unequal . 
> Test at **α = 0.05** whether the mean battery life differs across the four brands:
> - **Brand A (n₁ = 4):** 10, 12, 11, 11
> - **Brand B (n₂ = 4):** 13, 15, 14, 14
> - **Brand C (n₃ = 4):** 9, 11, 10, 10
> - **Brand D (n₄ = 3):** 12, 14, 13

Answer: 
Step 0 : List givens and calculate Primitives.
a = .05
k = 4
N = 15
sum(x) = 179
sum(x^2) = 2183
xbar = 11.93333
CF = N*(xbar)^2 = 2136.0667
xbarA=  11
xbarB= 14
xbarC= 10
xbarD= 13 

Step 1 : State H0
H0 : MeanA = MeanB = MeanC= MeanD
H1 : Atleast one of the 4 brand doesn't have mean equal to others.

Step 2: Calculate Basics.
SST = sum(x^2) - CF
SST = 2183 - CF = 2183 -2136.0667= 46.933333

SSB = Sum(nj x sum(xj)) - CF  
SSB = Sum(nj x (xbarj)^2) - CF  
SSB = 4x11^2  + 4x 14^2 + 4 x 10^2 + 3 x 13^2 - 2136.0667
SSB = 4x11^2  + 4x 14^2 + 4 x 10^2 + 3 x 13^2 - 2136.0667
SSB = 38.933333

SSW = SST -SSb
SSW = 46.93333  -38.93333 = 8

Step3 : Core calculation 1 way anova table


| Var Source | SSx               | dfx            | MSx                    | T0=F                                        |
| ---------- | ----------------- | -------------- | ---------------------- | ------------------------------------------- |
| Between    | SSB = 38.93333    | df1= k-1=4-1=3 | MSB=SSB/df1= 38.9333/3 | F= MSB/MSW = 38.9333 x 11/(3 x  8) = 17.844 |
| Within     | SSW = SST-SSB = 8 | df=N-k=15-4=11 | MSW=SSW/df2 = 8/11     |                                             |
| Total      | SST = 46.93333    | df =df2+df2=   |                        |                                             |

Step 4: look up F table T*=F* 
T* =F * = F(.05, df1=3,df2=11)
T* = 3.59

Stepp 4 : Reject H0 if T0 > T*

Yes  T0(17.844) > T*(3.59)
Hence we reject H0
There is statistical evidence at significance level of 5% to conclude that atleast one of 4 means are different from the other.

---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  