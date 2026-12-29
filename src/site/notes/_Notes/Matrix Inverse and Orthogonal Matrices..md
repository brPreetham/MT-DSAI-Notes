---
{"dg-publish":true,"permalink":"/notes/matrix-inverse-and-orthogonal-matrices/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.774+05:30","updated":"2026-12-29T16:26:03.775+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["14. Linear Algebra – Computational Mechanics "],"SubModule":null,"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract]  Inverse Matrix ($A^(-1)$)
>  of a square matrix is an unique square matrix ($A^(-1)$) that "undoes" the linear transformation performed by A.
>  
>  $A A^(-1) = I$


> [!Abstract] Orthogonal Matrix (Q)
> A square matrix whose columns (or rows) form an **Orthonormal Set**  - Column has unit length and each column is perpendicular to each other 
> 
> Its inverse is its transpose.  i.e  $Q in R^(n times n) | Q ^T = Q ^(-1) <==> Q^T Q= Q Q^T = I_n$


---
# Breakdown

## Inverse Matrix

### Conditions for invertibility

Inverse only applicable to square matrices; and only under following conditions.
1. Must be Square matrix : $A in R^(n times n)$
2. $det(A) != 0$
3. $A x = b$ must has Unique Solution  for every b
4. Cols(or rows) are linearly independent $A in R^(n times n)  "then Rank"(A) =n$
5. 0 is not an eigen value of A

### Properties
1. **Uniqueness** : Number of $A^(-1)$ for any A is either 0 or 1.
2. **Double Inverse**: $(A^(-1))^(-1) = A$
3. **Sock over Shoe** :$(A B)^(-1) =  B^(-1)A^(-1)$
4. **Transpose-Inverse Commutative** : $(A ^(T))^(-1) = (A ^(-1))^(T)$

## Orthogonal Matrices - Importance for Data Sciences

-  $A^(-1) -> O(n^3)$;  $Q^(-1) -> O(1)$   - Flip row and cols.
- $arrow(v) Q$ preserves vector length/norms and angles.
	- Q performs pure rotation or reflections.

---
# Case Studies

> [!example] 2 x 2 - Matrix - Inverse.
> $A = mat( 4, 7 ; 2, 6 ; )$
> - Check non-zero determinant : det(A) = ad -bc = 24-14 = 10!= -
> -  Swap leading diagonal element $mat( 6, 7 ; 2, 4 ; )$
> -  Negate off diagonal elements $mat( 6, -7 ; -2, 4 ; )$
> -  divide by determinant $mat( 6/10, -7/10 ; -2/10, 4/10 ; ) = mat( .6, -.7; -.2, .4; )$
> - Verify $A A^(-1)$ 
>   $$ mat(4, 7 ;2, 6 ;) mat( .6, -.7; -.2, .4;) = mat(2.4-1.4,-2.8+2.8;1.2-1.2, -1.4+2.4) = mat(1,0;0,1)$$


> [!example] Orthogonal Matrix (2D rotation by $theta$)
>  $Q = mat(cos(theta),-sin(theta);sin(theta),cos(theta))$
>  
>  Checking $Q^T Q = I_2$
>  
>   $Q = mat(cos(theta),-sin(theta);sin(theta),cos(theta))  mat(cos(theta),sin(theta);-sin(theta),cos(theta)) = mat(cos^2 (theta) + sin^2 (theta),-0;0,cos^2 (theta) + sin^2 (theta)) = mat(1,0;0,1)$


---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  [[_Notes/Gaussian Elimination and RREF\|Gaussian Elimination and RREF]]
Opposes ::  