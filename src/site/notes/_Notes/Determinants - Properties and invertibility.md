---
{"dg-publish":true,"permalink":"/notes/determinants-properties-and-invertibility/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.449+05:30","updated":"2026-12-29T17:19:41.182+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["14. Linear Algebra – Computational Mechanics "],"SubModule":["07."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Determinants - Properties and invertibility
> Properties that can be exploited 
> to quickly calculate determinants for large matrices in O($n^3$) 
> without cofactor expansion
> 

---
# Breakdown

##  Properties of Determinants

| #   | Rule/Property                        | Determinant                                                  | Comment                                                                                                                                                                 |
| --- | ------------------------------------ | ------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | **Triangular and Diagonal Matrices** | $det(T)= product_(i=1)^n t_(i i) = t_(1 1)t_(2 2)...t_(n n)$ | Product of elements on main diagonal                                                                                                                                    |
| 2   | **Scaled Transformation**            | $det(c A) = c^n det(A)$ for scalar c                         | c scales each of the n dimensions<br>determinant scales A by \|A\| <br>hence $det(A) = c^n A$                                                                           |
| 3   | **Multiplicative property**          | $det(A B) = det(A) det(B)$                                   | Each dimension get transformed once by A and then by B. <br>Hence, their scales mutliply.                                                                               |
| 4   | **Transpose**                        | $det(A^T) = det(A)$                                          | Rows <--> Cols -> Areas/Vols wont be impacted.                                                                                                                          |
| 5   | **Matrix Power**                     | $det(A^(k)) = (det(A))^k$                                    | Extension of Multiplicative rul                                                                                                                                         |
| 6   | **Inverse**                          | $det(A^(-1)) = 1 "/" det(A)$                                 | Inverse transformation will scale back - Hence division<br>Also extension of Matrix power                                                                               |
| 7   | **Inversibility**                    | $"A if inversible iff" det(A) !=0$                           | i.e if the transformation doesn't result in loss of information<br>/ reduction in dimension in o/p space  and thus cannot <br>reconstruct back the original information |
| 8   | NON Linearity                        | $det(A+B) != det(A) + det(B)$                                | if A and B are vector sum A+B is not sum of their magnitudes                                                                                                            |

## Effect of Gaussian Elimination (Row operations) on determinants

- det(A)  may not be same as det(REF(A))
- Each row operation used to simplify A --> REF(A) modifies each row element thus impact determinants of REF(A)
- det(A) can be calculated  given 
	- REF(A) 
	- Row operations used to simplify A -->REF(A)
- Following is how row operation affect the det(A)
$$
"Given" A = mat(R_1;R_2;⋮ ; R_n)
$$

| #   | Row Operation <br>Name | Notation           | New determinant<br>value    | Comment                                                                                                                                                                            |
| --- | ---------------------- | ------------------ | --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Swap row<br>           | A' = Ri <-> Rj     | det(A) = **-1** * det( A' ) | Flips sign of the determinant                                                                                                                                                      |
| 2   | Scale Row              | A' = Ri <- cRi     | det(A) = c * det(A')        | Multiplies the determinant                                                                                                                                                         |
| 3   | Row Replacement        | A' = Ri<- Ri + cRj | det(A) = det(A')            | No change. Geometrically this is equivalent<br>to volume/area preserving shear force.<br>Rectangles gets transformed to Parallelograms<br>but the area (determinant) remains same. |

## Zero determinant triggers

Any of the following conditions => 0 determinant.
1. Zero Row or Zero Cols
2. Identical rows (cols) => Row(Col) reduced to 0 but subtracting 
3. Scalar Multiple rows (cols) => Row(Col) reduced to 0 by linear combination

## Invertibility

- Not all matrices are invertible.
- Following statements mean the same and can be interchangeably used. 
	- $A^(-1)$ does exist 
	- $det(A) != 0$ 
		- Transformation preserves dimensions
		- => Thus can  be reversed.
	- rank(A) = n ; rank deficient
		- All rows intact
		- No information loss.
	- RREF(A) = $I_n$
		- All rows intact and non-zero
	- Ax= 0 has only trivial solution (i.e x =0)
	- Ax= b has only unique solution for every b
	- cols (or rows) linearly independent.

---
# Case Studies

> [!example] 4 x 4 Matrix determinant
> Find det(A)
> $$ mat(
  0, 2, 1, 4 ;
  1, -1, 3, 2 ;
  2, -2, 7, 5 ;
  0, 0, 0, 3 ;
)
> $$
> Reducing the matrix to REF - Low Triangular.
> R3 <- R3 - 2R1; detfactor = 1
> $$ mat(
  0, 2, 1, 4 ;
  1,-1, 3, 2 ;
  0, 0, 1, 1 ;
  0, 0, 0, 3 ;
)
> $$
> R1 <-> R2  ; detfactor  = -1
> $$ mat(
  1,-1, 3, 2 ;
  0, 2, 1, 4 ;
  0, 0, 1, 1 ;
  0, 0, 0, 3 ;
)
> $$
> 
> Upper triangular matrix and is in REF
> Calculating the determinant  by product of all elements of main leading row of REF 
> Multiply detfactor with det(A)
> det(A) = 1 * 2 * 1 * 3  *  detfactor = 6 * -1 
> det(A) = -6
> 
> 


> [!example] 
> A : 4x4 marix
> det(2A) = -48
> B : A
> B :  C2  <--  -3C2  from A
> B :  1/2 x (A) 
> What is det(B)
>
> Answer
> det(2A) = -48
> 2^4 * det(2) = -48
>  det(2) = -48/ 2^4 
>  detfac = -3 * (1/2) ^ 4
> 
>  det(B)  = detfac * det(A)
>  dt(B) = -3 * (1/2)^4 * -48 / 2^4
>  dt(B) = 9/16 
 

> [!example] Example
> M is 5x5 matrix
> det(M) =12
> 
> M' = M
> M' : R1 <-> R2 
> M' : R5 <- R5 + 2R2 
> M' : R3 <- kR3
> 
> det(M') = -30
> find k?
> 
> Answer:
> detFac = -1 * 1* k =-k
> det(M') =  detFac * det(M) = -30
> det(M') =  -k * 12 = -30  => k = 30/12 = 5/2

> [!example] Example
> A,B  (nxn) matrices with n >= 2. What identies hold good for A and B.
> a. $det(A^2 B^2) = det(A B) ^2$
> b. $det(A + B) = det(A) +det(B)$
> c. $det(A B - B A) = 0$
> b. $det(A^2 + B^2) = det(A)^2 +det(B)^2$
> 
> Answer:
> a. $det(A^2 B^2) = det(A^2) det(B^2) = det(A)^2  det(B)^2 = (det(A) det(B))^2 = det(A B)^2$
 

> [!example] Example
> P is 3x3 invertible matrix
> $P^(-1) = 1/4 P^T$
> What are possible values of det(P).
> 
> Answer:
> $det(P^(-1)) = 1/det(P)$
> $det(P^T) = det(T)$
> $P^(-1) = 1/4 P^T$
> $det(P^(-1)) = det(1/4 P^T)$
> $1/det(P) = 1/4^3 det(P^T)$
> $1/det(P) = 1/4^3 det(P)$
> $4^3=  det(P)^2$
> $sqrt(4^3) =  det(P)$
> $det(P) = +/- 8$


> [!example] Example
> $$ T = mat( U,X;0,L) in R*(6 times 6) \
> U in R^(4 times 4) = mat(2,0,0,0;0,-1,0,0; 0,0,3,0; 0,0,0,1/2) \
> L in R^(2 times 2) = mat(-4,0,;0,5) \
> X in R^(4 times 2) \
> "Find " det(T) ?
> $$
> Answer: Since it an upper triangular matrix
> $$ det(T) = ∏_(i=1)^6 t_(i i) \
>  det(T) = 2 * -1 * 3  * 1/2* -4 * 5 
>  det(T) = -6  * 1/2* -4 * 5  = 60
> $$ 


---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  