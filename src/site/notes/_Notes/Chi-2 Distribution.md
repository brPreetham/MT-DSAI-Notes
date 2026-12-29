---
{"dg-publish":true,"permalink":"/notes/chi-2-distribution/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.333+05:30","updated":"2026-12-29T16:26:03.333+05:30","dg-note-properties":{"Subject":["AMES"],"Status":["Done"],"Module":["13.Inferential Statistics – ANOVA & Chi2 "],"SubModule":["01."],"Semester":["Sem 1"],"Session":["Session 04"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Chi2 Distribution","X2 Distribution","Chi Squared Distribution"]}}
---

# Abstract

> [!Abstract]  X2 / Chi-2 distribution
>  Continuous , right skewed probability distribution.
>  Formed  by summing squares of k independent Standard Normal Variables. 
>  Foundational sampling distribution for testing categorical data and sample variances.


> [!NOTE] Notation 
> $$   
> & chi_k^2 = sum_(i=1)^k Z_i^2 "   " forall "   "  Z_i ~ N(mu,sigma) \ \
> & "Chi-2 variate Y is denoted by " \ 
> & Y ~ Chi_k^2     "   OR   "  Y ~ X^2(d f) \ \
> & "Mean" = mu = E[chi^2] =  k \ 
> & "Variance" = sigma^2 = "Var"(chi^2) =  2k \ \
> & "Where " \
> &  k "& df"  " ... Degrees of Freedom" \ \
> $$



----
# Breakdown


![Chi Distribution.png](/img/user/_Attachments/Chi%20Distribution.png)

## Characteristics
- Non-negative 
	- As its sum of squares it is always positive 
- Single parameter shape(df)
	- Shape is controlled by entirely by  k / df 
	- For smaller df ( k = 1,2)
		- Exponential decreasing
		- Heavily righ skewed.
	- For Moderate df ( k between 3 - 10)
		- Uimodal  and right skewed
	- For K > 30
		- $X^2$ ~  N(k,2k) - Normal distribution.
- Right Tailed Nature in testing. 
	- non-negative => Right Tail only (No left tail)
	- Large deviations from Expected value => Large squared difference 
		- Useful property for Goodness of fit test
		- Useful property for Idepenecde tests
- Sum of Chi2 variate is also in Chi2 
	- Yi~ $Chi_k^2$   -->  $sum Y_i  ~ Chi_("k1+k2")^2$


---
# Case Studies

> [!example] Example : Conceptual Construction (\(df = 3\))
> - Take \(3\) independent readings from a standard normal process \(N(0, 1)\), getting \(Z_1 = -1.2\), \(Z_2 = 0.5\), and \(Z_3 = 2.0\). 
> - Squaring and summing them gives one realization from a $chi _3^2$ distribution:   
> 	- \( $chi ^2 =(-1.2)^2+(0.5)^2+(2.0)^2 = 1.44+0.25+4.00=5.69$\)
> - On average, repeating this process many times will yield a mean of \($mu$ = 3\) and a variance of \($sigma^2$ = 2(3) = 6\).


---
# Diverse

## Chi2 Table

- **Critical Value Table Note:** Unlike the standard normal Z-table (which gives area to the left), standard chi2 tables typically list critical values $chi_alpha^2$ corresponding to the **area to the right** ($alpha$).

![Chi2 Table.png\|800](/img/user/_Attachments/Chi2%20Table.png)

----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  