---
{"dg-publish":true,"permalink":"/notes/systems-of-linear-equations-geometric-and-algebraic-views/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.118+05:30","updated":"2026-12-29T16:26:04.118+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["14. Linear Algebra – Computational Mechanics "],"SubModule":["01."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["System of Linear Equations","SOLE"]}}
---

# Abstract

> [!Abstract] Systems of Linear Equations 
> A collection of m linear equations involving the same set of n unknown variable ($x_1,x_2 ... x_n$)
> Solving the system => Finding all variable that satisfy every equation simultaeneousl y.


> [!NOTE] Scalar Equation Form
> $$
> & a_(1 1)x_(1)+ a_(1 2)x_(2)+ ...+ a_(1 n)x_(n) = b_(1) \ 
> & a_(2 1)x_(1)+ a_(2 2)x_(2)+ ...+ a_(2 n)x_(n) = b_(2) \ 
> & dots.v \ 
> & a_(m 1)x_(1)+ a_(m 2)x_(2)+ ...+ a_(m n)x_(n) = b_(m)
> $$

> [!NOTE] Matrix Vector Form 
> $$
> & A X = b  " .... " A in R^(m×n) , X in R^n\ \
> $$

> [!NOTE]  Augmented Matrix Form
> $$
> & ⦏  A |  b ]  ∈  R^(m×(n+1))
> $$

---
# Breakdown

## Visualizing LSOE : Ax = b

1. Row picture -  Geometric objects
	- Each row represent a geometric object 
		- line in 2D 
		- plane in 3D 
		- Hyperplane in nD 
	- Intersection point(s) -> Solution for x
2. Colum Picture - Linear Combination of vectors
	- Single Col of coefficients => Column vector (a1,a2,..an)
	- Col variables => Weight (Scaled)
	- Constants Vector => b
	- Solving =>Finding 'weights' such that
		- Linear/scaled combo of  Column vector and Constant vector  = 0
$$
&"Matrix View :" 
mat(a_11; a_21; ... ; a_(m 1))  x_1 + mat(a_12; a_22; ... ; a_(m 2)) x_2 +...+ mat(a_1n; a_2n; ... ; a_(m n)) x_n - mat(b_1; b_2; ... ; b_(m)) = 0 \ \ \
&" Column Vector View :" 
arrow(a_1) x_1 + arrow(a_2) x_2 +...+ arrow(a_n) x_n - arrow(b) = 0
$$

## Solution possibility of LSOE

1. **Consistent & Unique** : Hyperplanes intersect at single point
	- ex: 2 lines intersecting at a point , 3 planes at point
2. **Consistent & Infinite**: Hyperplanes intersecting along a line 
	- ex: 2 overlapping lines, 2 or more planes along a line.
3. **Inconsistent / No Solution** : Non-intersecting geometric objects
	- ex: Parallel hyperplanes, 3 lines forming triangle = > no single solution for all 3 equations.

## Homogeneity of LSOE

1. **Homogeneous**: $A X=0$  
	- Always consistent : x = 0  => Trivial solution
	- Non trivial solution x !=0 may or may not exist
2. **Non-Homogeneous**: $A X= b  , b !=0$ 
	- May have 0,1 or infinite solution.

---
# Case Studies

> [!example] Translating Between Row, Column, and Augmented Views
> - Consider the 2 × 2 system:
> 		$\ 2 x_1 − x_2 = 1  \ 1 𝑥_1 + 𝑥_2 = 5$
> 		
> - Row Picture : Two lines in x1,x2 plane instersecting at single point (x1,x2) = (2,3)
> - Col Picture:
> 		$\ x_(1) vec(2,1) + x_(2) vec(- 1, 1)  = vec( 1, 5)$ 
> 	-  Solution: Scale 1st column vector by a weight 2 and add it to 2nd column vector scaled by weight 3 to get the constant vector(1,5)
> 		$\ 2 vec(2,1) + 3 vec(- 1, 1) =vec(2 times 2 + 3 times  -1 , 2 times 1 + 3 times 1) = vec( 1, 5)$ 


---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  [[_Notes/Matrix - Types and Operations\|Matrix - Types and Operations]] [[_Notes/Gaussian Elimination and RREF\|Gaussian Elimination and RREF]]
Opposes ::  