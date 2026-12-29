---
{"dg-publish":true,"permalink":"/notes/covariance-matrix/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.419+05:30","updated":"2026-12-29T16:26:03.419+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 05"],"Module":["17. Linear Algebra – Data Sciences and Engineering Applications"],"SubModule":["01."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

//# Abstract

> [!Abstract]  Covariance Matrix ($sum$)
> Square matrix $A in RR^(d times d)$  that summarizes variance and covariance of d features from a sample of n observations
>  - Diagonal Entries lists the Variance of each Feature
>  - Off-Diagonal Entries lists the Covariance between the Features.


> [!NOTE] Notation and Formula
> $$
> &  X in RR^(n times d) : "Raw/Sample data matrix of n observations and d features"\ \
> &  bold(mu) in RR^d : "Vector of feature means from Sample" ( mu_j = 1/n sum_(i=1)^n x_(i j))\ \
> &  X_c in RR^(n times d) : "Mean centered data Matrix" (X_c = X - 1 bold(mu)^T ", so that every column has mean 0")\ \
> &  sum ("or" S) in R^(d times d) : "Sample covariance matrix" \ \ 
> &  ∑ = 1/(n-1) X_c^T X_c = mat(delim:"[" ,"var"(X_1),"Cov"(X_1,X_2), ... , "Cov"(X_1, X_d); "Cov"(X_2, X_1),"Var"(X_2), ... , "Cov"(X_2, X_d); dots.v, dots.v, dots.down , dots.v; "Cov"(X_d,X_1),"Cov"(X_d,X_2), ... , "Var"(X_d))
> $$


---
# Breakdown

## Properties. 

| #   | Name                           | Formula                             | Implication                                                    |
| --- | ------------------------------ | ----------------------------------- | -------------------------------------------------------------- |
| 1   | Row = Col                      | $sum_(i j) = sum_(j i)  ... i != j$ | Symmetric Matrix.                                              |
| 2   | Strictly Positive Diagonal     | $sum_(j j) = s_j^2 > 0$             | Diagonal entries are feature variance (square entity) hence >0 |
| 3   | Total Variance is Matrix trace | $"tr"(sum) = sum sum_(i i)$         | Diagonal entries is feature Variance.                          |
| 4   | No Correlation                 | $sum_(j k) = 0  ... i != j$         | No correlation B/w feature i and feature j                     |
| 5   | Positive Correlation           | $sum_(j k) > 0  ... i != j$         | Features i and j move together (Positively)                    |
| 6   | Negtive Correlation            | $sum_(j k) < 0  ... i != j$         | Features i and j move in Opposite directions (Negatively)      |

## Positive Semi-Definite Matrix ($sum succ.eq 0$)*

$sum$ is  symmetric. To check for PSD/PD we use [[_Notes/Spectral Theorem and Positive Semi-Definite Matrices#Check for Symmetric matrix is PSD ($A succ.eq 0$) or PD ($A succ 0$)\|PSD Check with Quadratic Form Test]]

For any vector $u in RR^d$, we apply calculate quadratic form 

$u^T sum u = 1/(n-1) u^T X_c^T X_c  u  = 1/(n-1) (u^T X_c^T) (X_c  u) = 1/(n-1) (u X_c) ^T (X_c  u) = 1/(n-1) ‖ X_c u ‖_2^2 >= 0$

 $sum succ.eq 0$ and hence is PSD => by [[_Notes/Spectral Theorem and Positive Semi-Definite Matrices\|Spectral Theorem]] $sum$ is guaranteed to have 
	 - Real, Non negative Eigen Values
	 - Full set of orthogonal Eigen Vectors.

## Geometric Meaning - Data cloud Ellipsoid

- Think of n data point in $RR^d$ forming an elongate football shaped cloud around the origin
	- if $sum$ is diagonal Matrix (i.e 0 off-diagonal entries) 
		- Football's axes aligns with standard co-ordinates.
		- Features do not share any relationship with each other 
		- Totally independent.
	- if $sum$ has non-zero diagonal entries  - 
		- Football's axes is titled at an angle 
		-  Features are correlated 
		-  Features carry redundant information 
		-  Linearly dependent features

---
# Case Studies

> [!example] Compute $sum$ from a 4 x 2 dataset
> Raw data matrix  X = $mat(2,10; 4, 8; 6,6 ; 8 , 4)$

Calculate means centered matrix Xc 
u1 = 5 , u2= 7

$X_c = mat(-3,3; -1, 1 ; 1,-1 ; 3 , -3)$

$X_c^T = mat(-3,-1,1,3; 3,1,-1,-3)$


$sum = 1/(n-1) X_c^T  X_c= 1/3 mat(-3,-1,1,3; 3,1,-1,-3) mat(-3,3; -1, 1 ; 1,-1 ; 3 , -3)$


$sum = 1/3 mat( 20 -20; -20,20) = mat( 20/3, -20/3; -20/3,20/3)$

---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  