---
{"dg-publish":true,"permalink":"/notes/f-distribution/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.606+05:30","updated":"2026-12-29T16:26:03.607+05:30","dg-note-properties":{"Subject":["AMES"],"Status":["Done"],"Module":["13.Inferential Statistics – ANOVA & Chi2 "],"SubModule":["02."],"Semester":["Sem 1"],"Session":["Session 04"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["F Distribution"]}}
---

# Abstract

> [!Abstract] F distribution
>  Continuous , right skewed probability distribution.
>  Formed  by taking ratios of 2 independent Chi2 random Variables  divided by their respective degrees of freedom
>  Foundational sampling distribution for comparing two population variances and test multi group means in Anova.


> [!NOTE] Notation 
> $$   
> & F_("d1,d2") = (Z_1"/d1")/ (Z_2"/d2")  "  " forall "  " Z_i ~ chi_(d_i)^2  \ \
> & "F variate Y is denoted by " \ \
> & Y ~ F_("d1,d2")    "   OR   "  Y ~ F("df1,df2") \ \
> $$



----
# Breakdown

![F Distribution.png\|500](/img/user/_Attachments/F%20Distribution.png)

## Characteristics
- Non-negative 
	- As its ration chi2 variates which themselves are non-negative.
- Two parameter shape(d1,d2)
	- Order matters  $F_("d1,d2") != F_("d2,d1")$
	- Right skewed for smaller df
	- Symmetric for larger dfs.
- Well suited for analysis of Variances between Normal variates.
	- Variance are $s^2  sigma^2 ~ chi^2$  and hence their ratios will be in F.


---
# Case Studies

> [!example] Example : Conceptual Construction ($d_1 = 4, d_2 = 10$)
> -  Take U ~ $chi_4^2$ with a value of 6.0), and an independent V ~ $chi_10^2$ with a value of 12.0 
> - Divide each by its degrees of freedom and take the ratio:  
> 	- $F =  (6.0 / 4) / (12.0/10) = 1.5/1.2 = 1.25$
> - For this $F_(4,10)$ distribution, the theoretical long-run average is $mu = 10/(10 - 2) = 1.25$


---
# Diverse

## Tidbits
- Left tail trick : F tables list only upper tail/right tail critical values. 
	- Lower/left tail values can be found by $F_((1-alpha),"d1,d2") = 1 "/" F_(alpha,"d2,d1")$
## F Table

- F table have to deal with two separate DF value combination and hence there is a separate F table for each alpha value.

<iframe src="/img/user/_Attachments/F-Table.pdf" width="100%" height="900px" title="200" style="border:1px solid #ccc;"></iframe>


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  