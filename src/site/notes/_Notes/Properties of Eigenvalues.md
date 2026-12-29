---
{"dg-publish":true,"permalink":"/notes/properties-of-eigenvalues/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.974+05:30","updated":"2026-12-29T16:26:03.975+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 05"],"Module":["16. Linear Algebra – Spectral Theory "],"SubModule":["02."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Properties of Eigenvalues
> Core algebraic identities of eigenvalues follow matrix operations rules and 
> two multiplicity measures determine if the matrix has complete set of LI Eigenvectory


---
# Breakdown

## Distinct $lambda =>$ LI

- Theorem: if  eigen values are distinct then eigen vectors are LI
	- $lambda_i != lambda_j  forall i,j in ( 1,2...k) ==> c_1 v_1 + c_2 v_2 ... c_k  v_k = 0  forall c_i in R , i in (1,2 ... k)$
- Consequence: if an n x n matrix has **n distinct** eigen values, it is guaranteed to have full basis of n LI eigen vector.

## Multiplicity

The number of eigen values for a transformation is called multiplicity 
AM - Algebraic Multiplicity = Number of root values of $lambda$
GM - Geometric Multiplicity = Number of LI eigen $vectors$

Each eigen value is associated with an eigen vector

When an Eigen Value repeats (so AM($lambda$) > 1), it **might** or **might NOT** produce a full set of eigen vectors
- **Full Eigenspace** ( GM ($lambda$) = AM($lambda$)) : Even the repeated eigen value contributes it full quote of LI eigen vectors
- **Deficient Eigenspace** ( GM ($lambda$) < AM($lambda$)) : At least one of the eigenvector is "missing"==>  Matrix cannot be [[_Notes/Diagonalization\|Diagonalized]]
## Properties of $lambda$

| #   | Name                    | Rule                                                                     | Comments                                                                  |
| --- | ----------------------- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------- |
| 1   | Trace Identity          | $sum_(i=1) ^ n λ_i = "tr" (A) = sum_(i=1) ^ n a_(i i)$                   | **Use 1 & 2 to do a good quick check<br>after computing eigen values**    |
| 2   | Determinant identity    | $∏_(i=1) ^ n λ_i = det(A)$                                               | Any $lambda = 0 ⟹ det(A) = 0 ⟹$<br>Singular A $==>$ Non-invertible matrix |
| 3   | Multiplicity Inequality | $1 <=AM(lambda) <= GM(lamda)$                                            |                                                                           |
| 4   | Matrix Power            | A^k v  =  lambda ^k v                                                    |                                                                           |
| 5   | Matrix Inverse          | A^(-1) v  =  lambda ^(-1) v                                              |                                                                           |
| 6   | Matrix Scalar Shift     | (A + c I )v  =  (lambda +c) v                                            |                                                                           |
| 7   | Transpose               | A and $A^T$ Has the same eigen values - usually different eigen vectors. |                                                                           |



---
# Case Studies

> [!example] Find the eigenvalues of 
> A =$mat(5,2;2,5)$
> 
> by trace indentity . eigen values should add to trace
> l1 + l2 = 10
> by determinant indentity . product of eigen values  = det(A)
> l1*l2 = 21
>  that gives us L1 =3 , l2 =7

> [!example] Comparing AM($lambda$) vs GM($lambda$)
> B = $mat(3,1;0,3)$
> 
> eigen value for upper triangular matrix is product of diagnoal entries, $lambda_1, lambda_2=3$
> AM(3) = 2 
> 
> find eigen vectors
> (B-$lambda I_2$)v= 0
> 
> $mat(3,1;0,3) - mat(3,0;0,3) = mat(0,1;0,0) v = mat(0;0)$
> 
> $mat(0,1;0,0) v = mat(0;0)$
> 
> this is in the form Av = 0.. we solve for v by reducing the A to RREF
> 
> But A = $mat(0,1;0,0)$ is already in RREF
> 
> Thus  
> v2 = 0 , v1 = free variable.
> v =$mat(v_1;0)$
> 
> for v1=1  v =$mat(1;0)$ is the eigen vector
> There is only 1 eigen vector 
> 
> GM(3) = 1
> GM:1< AM:2 . B is missing a aigenvector and is not [[_Notes/Diagonalization\|diagonlizable]]
> 


> [!example] Comparing AM($lambda$) vs GM($lambda$)
>  Given A = $mat(4,1;2,3)$  find $A^k$
>  Approach : we will use diagonalization formula $A^k = P D^k P^(-1)$
>  - Find eigen values $lambda_1, lambda_2$
>  - Find eigen vector $v_1, v_2$
>  - Diagonalizability
> 	 - Determine if A is diagonalizable by checking eigen values are distinct.
> 		 - If not determine if $v_1,v_2$ are linearly independent. 
>  - Compute P using v1 and v2, 
>  - Compute $P^(-1)$
>  - Compute D using $lambda_1, lambda_2$
>  - Compute  $A^k = P D^k P(-1)$
>  -
>  Given A = $mat(4,1;2,3)$  
>   a. Find eigen values
>  $det( (A - I lambda)) = 0$
>  
>$det(mat(4-lambda,1;2,3-lambda) )= 0$  
>   Solve for $lambda_1, lambda_2$ = 5,2  ==> Distinct values so A is diagonalizable. 
>
> b. Find eigen vector 
>   Solve for v by plugging in each values of lambda into (A -$lambda$I)v = 0.
>   $mat(4-lambda,1;2,3-lambda) v = 0$
>     for $lambda_1 = 5 , v_1 = mat(1;1)$
>     for $lambda_2 = 2 , v_1 = mat(1;-2)$
> c. Compute P
>    $P = mat(1,1;1,-2)$
>
> d. Compute $P^(-1)$
>    $P^(-1) = mat(-2,-1;-1,1) /det(A)$
>
>    $P^(-1) = -1/3 * mat(-2,-1;-1,1)$
>    $P^(-1) = 1/3 * mat(2,1;1,-1)$
>
>e. COmpute D 
>
>  $D = mat(5,0;0,2)$
>
>f> compute $A^k = P D^k P^(-1)$
> 
>    $A^k = mat(1,1;1,-2) mat(5,0;0,2) (1/3 * mat(2,1;1,-1))$
>
>    $A^k = 1/3 mat(1,1;1,-2) mat(5,0;0,2)  mat(2,1;1,-1)$
>
>    $A^k = 1 / 3 mat( 2 times 5^k + 2^k , t^k - 2^k ; 2 times 5^k - 2^(k+1), 5^k+2^(k+1))$
>
> 


---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  