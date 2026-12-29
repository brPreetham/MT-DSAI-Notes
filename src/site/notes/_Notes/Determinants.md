---
{"dg-publish":true,"permalink":"/notes/determinants/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.453+05:30","updated":"2026-12-29T16:26:03.453+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["14. Linear Algebra – Computational Mechanics "],"SubModule":["06."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Determinants
> A scalar value associated with and valid for a square matrix(A).
> Measures volume (or area) scaling factor of the linear transformation of A.
> Indicates whether the transformation collapse space to lower dimensions


> [!NOTE] Notation and Formula
> $$
> &  det(A) = | A |  "  ... Represents determinant of matrix A"\ \
> & M_(i j) : " ... Minor entry of " a_(i j) " is the Determinant of (n-1) x (n-1) matrix formed by deleting ith row and jth col" \
> & C_(i j) : " ... Cofactor of entry " a_(i j) " the signed minor " C_(i j) = (-1)^(i+j) M_(i j) \ 
> & det([a]) = a \ 
> & det(mat(delim:"|",a,b;c,d)) = a d - b c \ 
> & det(mat(delim:"|",
> a,b,c;
> d,e,f;
> g,h,i)) = a (e i - f h) - b ( d i - f g) + c (d h -e g) \ 
> & "Cofactor (laplace) Expansion (n x n):"  \
> & "Along Row i" :det(A)  = sum_(j=1)^n a_(i j) C_(i j) = sum_(j=1)^n (-1)^(i+j) a_(i+j) M_(i j) \
> & "Along Col j" :det(A)  = sum_(i=1)^n a_(i j) C_(i j) = sum_(i=1)^n (-1)^(i+j) a_(i+j) M_(i j) \
> $$


---
# Breakdown

## Geometric meaning - Scaling factor

- Matrix A - represents a transformation of n D space.
- det(A) - represents a scaling effect of the transformation on the  n D space.

| det(A) = d     | Input Space<br>Dimension | Output Space<br>Dimension | Information /<br>Volume / Area       | Transformation<br>Inversibility |
| -------------- | ------------------------ | ------------------------- | ------------------------------------ | ------------------------------- |
| abs(d)>1       | n                        | n                         | Expands                              | Inversible                      |
| abs(d) = 1     | n                        | n                         | Preserved                            | Inversible                      |
| 0 < abs(d) < 1 | n                        | n                         | Compressed                           | Inversible                      |
| d = 0          | n                        | (n-k) , 0<= k < n         | Lost  - Collapsed to lower dimension | NON-Inversible                  |

| det(A) = d | Spatial Orientation | Meaning                                                  |
| ---------- | ------------------- | -------------------------------------------------------- |
| d > 0      | Preserved           | Positives value stays positive ; negative stays negative |
| d < 0      | Reversed            | +ve <--> -ve                                             |
| d = 0      |                     |                                                          |

## Calculating Determinant

- Determinant can be calculate for any row  or col as a basis - result will be same.
- The sign associated with the row / col must be taken into account. 
	- Assumes the following checkerboard pattern	
			 $mat( +, -, +, dots.h.c ; -, +, -, dots.h.c ; +, -, +, dots.h.c ; dots.v, dots.v, dots.v, dots.down ;)$

> [!Tip] Pro Tip.
> Pick the row or col with most 0s for determinant calculation
> Minor under 0 need not be calculated as its get multiplied by 0 anyways.


---
# Case Studies

> [!example] Examples
> Compute Determinant of A
> $$ A = mat( 
> 2, 0, 3 ; 
> -1, 4, 2 ; 
> 5, 0, 1 ; )$$
> 
> Step1 : Pick col / wor with most zero
> - Picking col 2
> 
> Step 2: Write expansion
> - det(A) = - 0 * M12 + 4 * M22 - 0 * M32  
> 
> Step 3: Simplify
> - det(A) = 4 x M22 = 4 * (2x1 - 5x3) = 4 * (2 - 15)
> - det(A) = 4 * (-13) = -52





---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  [[_Notes/Determinants - Properties and invertibility\|Determinants - Properties and invertibility]]  [[_Notes/Properties of Eigenvalues\|Properties of EigenValues]]
Opposes ::  