---
{"dg-publish":true,"permalink":"/notes/eigen-values-and-eigen-vectors/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.472+05:30","updated":"2026-12-29T16:26:03.472+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 05"],"Module":["16. Linear Algebra – Spectral Theory "],"SubModule":["01."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Eigen Vectors (**v**)
>  A special non-zero vector (v) which can only be scaled (positively or negatively) without changing directions on application of a square linear transformation A $in RR^(n times n)$


> [!Abstract] Eigen Values  (**$lambda$**)
>  Scalar factor by which the eigen vector is scaled during square linear transformation.


> [!NOTE] Notation and Formula
> $$
>   "Fundamental EigenValue equation :"\ 
> &  A v = lambda v \ \
>   "Characteristic equation:" \ 
> &  det(A - lambda I_n) =0    \ \ 
>   "Characteristic Polynomial (n degree):" \ 
> &  p(lambda) = det(A - lambda I_n)  \ \
>   "Characteristic 2nd degree equation:" \ 
> &  lambda ^2 - "tr"(A) λ  + det(A) = 0 \ \
>   "Eigenspace " E_(lambda) \ 
> &   N( A -λ  I_n) : "Null space containing all eignevectors of " λ  " (plus 0)"
> $$


---
# Breakdown

## Geometric intuition - Invariant axis of a transformation.

- Most vector get knocked off the original line (stretched and rotated) upon transformation by A
- Eigen vectors are special invariant axes of the transformation - they stay pinned to their exact original span line even after transformation.
	- $lambda > 1$ : Stretches v outwards
	- $0<lambda < 1$ : Stretches v inward tot he origin
	- $lambda < 0$ : Flips v 180 along the same span line
	- $lambda = 0$ : Collapses to 0 vector.
	- $lambda = 0$ : Collapses to 0 vector.
	- Complex $lambda$ = a +/- bi: Represents rotation combined with scaling  
- NOT all transformation have eigenvectors in Real number space
	- There is always eigenvectors in the complex number space for any transformation. 

## det(A - $lambda$I) = 0

$$
& A v = lambda v  \
& A v = lambda I v  ... " I = Identity matrix" \
& A v - lambda I v = 0 \
& (A  - lambda I) v = 0 ... " v is non zero" \
& (A  - lambda I) v = 0  ==> (A- lambda I ) ... " has to be non-invertiable" \
& ==> det(A- lambda I) =0
$$

## Steps / Process - finding $lambda$ and v

1. Form matrix $A - lambda I$ 
	- Subtract $lambda$ from each diagonal entries of A
2. Solve det(A-$lambda$ I ) = 0 for all roots of $lambda$
3. Plug each root of $lambda$ back in (A - $lambda$I) v =0 and row reduce to find basis for eigen space N(A -$lambda$I)


---
# Case Studies

> [!example] Find eigenvalues and Eigenvectors for 2 x2 matrix.
>  A = $mat(4,1;2,3)$
#AMESRevision  Solve more examples.
Step 1 : Form matrix

L = A- $lambda$I  = $mat(4-lambda, 1; 2, 3-lambda)$

Step 2 : solve for $lambda$

det(L) = $lambda^2  - tr(A) lambda + det(A) = 0$
 $lambda^2  -  7lambda + 10 = 0$
$lambda$ = 5, 2 

Step 3 : solve for v by substituting $lambda$ in (A -I$lambda$)v =0

set $lambda$ = 5 

 $mat(-1,1;2,-2)v_1$= 0

$v_1 = mat(1;1)$

set $lambda$ = 2

 $mat(2,1;2,1)v_2$  = 0
 
$v_1 = mat(1;-2)$



---
# Diverse

- Eigen is a german word meaning (own / characteristic )
- David Hilbert coined the name eigenwert  - vert = value 


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  