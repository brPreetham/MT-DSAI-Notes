---
{"dg-publish":true,"permalink":"/notes/spectral-theorem-and-positive-semi-definite-matrices/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.081+05:30","updated":"2026-12-29T17:17:41.765+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 05"],"Module":["16. Linear Algebra – Spectral Theory "],"SubModule":null,"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Spectral Theorem ($A = Q Lambda Q^T$)
> Every real **[[_Notes/Matrix - Types and Operations#Types of Matrices\|Symmetric Matrix]]** (i.e $A=A^T in RR^(n times n)$)
>  - has real eigen values.
>  - can be diagonalized by an **[[_Notes/Matrix - Types and Operations#Types of Matrices\|Orthogonal Matrix]]** (i.e $Q : Q^T Q = I$)
>  
> Intuitive: Meaning that its eigenvectors form a complete, mutually perpendicular [[_Notes/Orthogonality and Orthogonal Projections\|Orthonormal]] basis

> [!Abstract] Positive Semi-Definite Matrix
> Symmetric Matrix $A = A^T in RR^(n times n)$ is PSD if 
> 
> Intuitive: All the eigen values of A are non-negative ($lambda_i >= 0$)
> 
> Formal : Quadratic form $x^T A x >= 0$ for every vector $x in RR^n$

> [!Abstract] Positive Definite Matrix
> Symmetric Matrix $A = A^T in RR^(n times n)$ is PSD if 
> 
> Intuitive: All the eigen values of A are Positive ($lambda_i > 0$).
> 
> Formal : Quadratic form $x^T A x > 0 ... forall x !=0$ 

> [!NOTE] Notation and Formula
> $$
& "Let : "  A : A = A^T in RR^(n times n) \
&  "With Eigen Values " lambda_1, lambda_2 ... lambda_n   \
&  "Diagonal Matrix " Λ = "diag"(lambda_1, lambda_2 ... lambda_n ) \
&  "Eigen vectors " v_1 v_2 ... v_n\ 
&  "Unit Normalized Eigen vectors (q = v/|v|):" q_1 q_2 ... q_n\ 
&  "Normalized Eigen Vector Matrix " Q = [q_1 q_2 ... q_n]a \ \ \
&  "Spectral Decomposition of A is :"  \ 
&  A = Q Lambda Q^T = ∑_(i=1) ^ n lambda_i q_i q_i^T \ \
&  "Quadratic Form: "  \ 
&  f(x) = x^T A x= sum_(i=1) ^n ∑_(i=1) ^ n a_(i j) .q_i. q_i^T  "   ... "x "is a vector " x in R^n\ \
&  "Definiteness Notation:" \
&  "PSD: " A succ.eq 0  "  PD:"   A ≻  0 
> $$


---
# Breakdown

## Link to diagonalization formula

- [[_Notes/Diagonalization\|Diagonalization]] formula  : $A=P D P^(-1)$
- In this case Q is (normalized) eigen vector matrix as opposed to P in the case of Diagonalization.
	- Thus $A = Q D Q^(-1)$
- Note that D = $Lambda$  diagonal vector of eigen values.
	- Thus $A = Q Lambda Q^(-1)$
- Also $Q^(-1) = Q^T$  for Orthonormal Eigen vectors
	- Thus $A = Q Lambda Q^(T)$
- $Q Lambda Q^(T) = sum_(i=1) ^ n sum_(j=1) ^n  lambda_j q_i q_j^T$
- But $q_i q_j^T = 0 ... forall i!=j$  for orthonormal eigen vectors in Q.
	- Thus $Q Lambda Q^(T) = sum_(i=1) ^ n  lambda_i q_i q_i^T$

##  **Zero Inversion Decomposition** $Q=Q Lambda Q^T$

- Transformation( represented by Matrix A) is decomposed as combination of  3 individual simpler transformation
	1. $Q^T$ - This is rotating given vector x onto eigen co-ordinates
		- This would have to be an inversion of Q but $Q^(-1) = Q^T$ 
		- Eliminates hard problem of finding $Q^(-1)$
	2. $Lambda$ -  Scaling x in individual directions by eigen value of the dimension
	3. $Q$ -  Rotating the result back into the Standard Co-ordinates.

## Check for Symmetric matrix is PSD ($A succ.eq 0$) or PD ($A succ 0$)

| #   | Test Type                | PSD                                          | PD                                                         |
| --- | ------------------------ | -------------------------------------------- | ---------------------------------------------------------- |
| 1   | Eigen Value Test         | Non Negative eigen Values<br>$lambda_i >= 0$ | Positive eigen Values<br>$lambda_i > 0$                    |
| 2   | Quadratic Form Test      | $x^T A x >=0$                                | $x^T A x >0$                                               |
| 3   | Gram Matrix Factor Test  | A =$B^T B$ for some matrix B                 | A =$B^T B$ for Full Rank matrix B                          |
| 4   | Leading Principle Minors | -                                            | IFF determinants of top k x k<br>sub-matrices are positive |
|     |                          |                                              |                                                            |


---
# Case Studies

> [!example] Spectral decomposition.
> A = $mat(2,2;2,5)$
> Check A is symmetric - only symmetric matrices can be spectrally decompose .
> Workout Eigen Values of  A
> $lambda_1 + lambda_2 = t r(A) = 3+4 =7$ ... [[_Notes/Properties of Eigenvalues#Properties of $lambda$\|Trace Identity Property]]
> $lambda_1 times lambda_2 = det(A) = 2 times 5 - 2 times 2 =6$ ... [[_Notes/Properties of Eigenvalues#Properties of $lambda$\| Determinant Identity Property]]
> $lambda_1 = 6, lambda_2=1$  distinct positive eigen values ==> Positive definite matrix. 
> 
> Workout Eigen Vectors of A
> $(A - lambda I) v = 0 $
> for $lambda_1 =6$
> 
>  $mat(2-6,2;2,5-6) v = 0$
>
>  $mat(-4,2;2,-1) v = 0$
>  
>  $v_1 = mat(1;2)$
>  
>  $q_1 = 1/sqrt(1^2 + 2^2) mat(1;2)$ ... Normalizing
>  
>  $q_1 = 1/sqrt(5) mat(1;2)$ 
>  
for $lambda_2 =1$
> 
>  $mat(2-1,2;2,5-1) v = 0$
>
>  $mat(1,2;2,4) v = 0$
>
>  $v_2 = mat(-2;1)$
>  
>  $q_2 = 1/sqrt(5) mat(1;2)$ ... Normalizing
> 
> Verify if v1.v2 = 0
> 
> $mat(1;2) .mat(-2;1) = 1 times -2  + 2 times 1 =0$
> 
> Form Q  and 
> 
> $Q =  1/sqrt(5) mat(1;2) mat(-2;1)$j
> $Q =  1/sqrt(5) mat(1,-2;2,1)$
> 
> Form $Lambda$
> $Lambda = mat(6,0; 0,1)$
> 
> Spectral decomposition A = $Q Lambda Q ^T$
> 
> 
> $A = mat(2,2;2,5) = 1/sqrt(5) mat(1,-2;2,1)  mat(6,0; 0,1)  1/sqrt(5) mat(1,2;-2,1)$
> 
> $A = mat(2,2;2,5) = 1/5 mat(1,-2;2,1)  mat(6,0; 0,1)   mat(1,2;-2,1)$

---
# Diverse

In the 19th century, physicists studying quantum mechanics and optics observed that atoms emit light only at specific frequencies (called spectral lines). When mathematicians like David Hilbert developed the underlying linear algebra and functional analysis to model these physical systems, they found that those observable frequencies corresponded directly to the eigenvalues of specific symmetric or Hermitian operators. Thus the name of the theorem.


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  