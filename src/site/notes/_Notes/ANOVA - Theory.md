---
{"dg-publish":true,"permalink":"/notes/anova-theory/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.283+05:30","updated":"2026-12-29T16:26:03.284+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["13.Inferential Statistics – ANOVA & Chi2 "],"SubModule":["04.00 ANOVA"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["ANOVA","Analysis of Variance"]}}
---

# Abstract

> [!Abstract] ANOVA 
>  - Parametric Hypothesis testing framework based on F distribution
>  - Tests means of 3 or more independent groups/population.
>  - Works by comparing Variances across groups to Variance within each of the groups 
>  - Can only tell if means differ - cannot pin point which population is different

---
# Breakdown

## Assumptions (Mnemonic - LINE / INE)

1. Independence of  observations.
2. Normality : Populations are Normally distributed.
3. Equal Variance (homoscedsticity / Homogeneity of Variance)
	- All k population should  share same underlying variance 
	- In practice - Smax/Smin <= 2
## Hypothesis setup

- Null hypothesis - H0
	- H0 : $mu_1 = mu_2 = ... = mu_k$
- Alt Hypothesis - H1
	- H1 : Mean of atleast on population differs from other.

## Test statistic 

- Uses variances 
	- Variance across groups
	- Variance with in
- Based on the F distribution 
	- Variances are squared value sums 
	- Ration of variance follow F distribution 
	
$$
 T_0 = "Variance Across Groups" / "Variance within Groups" ~ F("df1,df2")
$$
## Why use Variance to test Means

- Variance tells if differences between group averages is real or random noise
	- Variation With-In each group is due to Noise only 
		- Pure random natural variation/scatter across population/sample 
	- Variation Across groups is Noise + Variance in the signal 
		- Captures Not only random variations but inherent nature of the group  
	- If the inherent nature of each groups are the same
		- Then only the random noise stays across and with the group.
		- And F - Ratio (Test Statistic) $approx$ 1  
		- else Test statistic >> 1

## ANOVA vs Two Sample test.

- Why not run 2 sample test for all k samples?
- k samples => K(k-1)/2 combination.
- Each combo has $alpha$ % risk of TypeI error 
	- (k(k-1))/2 x alpha is the total probability of type I error.

---
# Case Studies

> [!example] Case Study 1: Conceptual Signal-vs-Noise Comparison
> - **Scenario:** You test three different fertilizer brands (A, B, C) on plant growth and get identical group means in two separate trials: A = 10 cm, B = 14 ,C = 18cm
> - **Trial 1 (Low Within-Group Noise):** Plants within each group vary by only ± 0.5 cm. Because the internal noise is tiny compared to the 4 cm jumps between means, F is huge F >> 1 → **Reject H₀** (the fertilizers genuinely differ). 
> - **Trial 2 (High Within-Group Noise):** Plants within each group vary wildly by ± 12 cm. Because the natural scatter is massive, the 4 cm gaps between averages could easily happen by random luck, making F small (F ≈ 1) → **Fail to reject H₀**

> [!example] Case Study 2: Check for equal variance. 
> - Four teaching methods yield sample standard deviations of s₁ = 4.2, s₂ = 5.1, s₃ = 3.8, and s₄ = 7.0. 
> - Check ratio: smax/smin = 7/3.8 = 1.84 
> - Since 1.84 ≤ 2.0, the equal variance (homoscedasticity) assumption is reasonably satisfied.

---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  