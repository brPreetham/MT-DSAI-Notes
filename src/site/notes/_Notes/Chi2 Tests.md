---
{"dg-publish":true,"permalink":"/notes/chi2-tests/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.343+05:30","updated":"2026-12-29T16:26:03.344+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["13.Inferential Statistics – ANOVA & Chi2 "],"SubModule":["03.00 Chi2 Tests"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Chi2 Tests"]}}
---

# Abstract

> [!Abstract] Chi2 Tests
> Family of non-parametric hypothesis tests used for categorical (qualitative) data analysis 
> Measures how closely observed sample frequencies match the expected frequencies under H0


> [!NOTE] Notation and Formula
> $$
> & chi^2  = sum (O_i - E_i)^2/E_i  "  OR  " sum (O_(i,j) - E_(i,j))/E_(i,j) "   ... Test Statistic"\ \
> & "df"  =  "Number of Independent Categories" - "Number of parameters estimated from data" \ \
> & "Where " \ \
> &  O_i , O_(i,j): "Observed Frequency (Count in category i or row i and col j)"  \ 
> &  E_i , E_(i,j): "Expected Frequency (Theoretical count predicted assuming H0 is true)"  \ 
> &  k : "Total number of categories (or intersection of row and cols)"  \ 
> &  N,n = sum O_i = sum E_i  : "Sample size " \ 
> $$


---
# Breakdown

##  Non-Parametric 

- Chi-2 Tests are for categorical data 
- No assumptions made about underlying population distribution (such as normality)
- Test based on counts and proportions.

## Test statistic $sum (O-E)^2/E$

 - $(O - E)$ : Difference in practical observation vs theoretical estimates
 - $(O - E)^2$ : Prevents -ve and +ve differences from cancelling out.
	 - This is what makes it Chi-2 distribution
 - E in denominator: Scaling differences w.r.t expected 

## Strictly Right tail 

- Chi2 are squared distribution  - Non-negative => Right tail only.

---
# Case Studies



---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  