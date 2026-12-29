---
{"dg-publish":true,"permalink":"/notes/diagonalization/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.454+05:30","updated":"2026-12-29T16:26:03.455+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 05"],"Module":["16. Linear Algebra – Spectral Theory "],"SubModule":["03."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Diagonalization ( $A= P D P^(-1)$ )
> is a process of expressing the square matrix $A in RR(n times n)$  as product of its 3 specific factors.
> 1. P : Invertible Matrix of Eigen Vectors of A.
> 2. D : [[_Notes/Matrix - Types and Operations#Types of Matrices\|Diagonal]] Matrix with eigen values of A on the leading/main diagonal ( 0s everywhere else )
> 3. $P*(-1)$ : Inverse of  eigen vector Matrix P
> 


> [!NOTE] Notation and Formula
> $$
>  "Eigen Vector Matrix :"\ 
> &  P = [ v_1  v_2 ... v_n] \ \
>  "Diagonal Matrix :"\ 
> &  D = "diag"(λ_1, lambda_2, ..., λ_n) = mat(λ_1, 0 , ..., 0; 0, λ_2, ... 0 ; dots.v , dots.v , dots.down, dots.v; 0, 0, dots.h , λ_n)\ \
>  "Eigen Decomposition Formula :"\ 
> &  A = P D P^(-1)  <==> D = P^(-1) A P \ \
>  "Usage in Computing kth Powers of matrix in O(1) time complexity :"\ 
> &  A^k = P D^k P^(-1) , " ... where " D^k = "diag"(λ_1^k, lambda_2^k, ..., λ_n^k) 
> $$


---
# Breakdown

## Proof of $A = P D P^(-1)$

$$
& "Let : "  A in RR^(n times n), \
&  "With Eigen Values " lambda_1, lambda_2 ... lambda_n \ \
&  "And Eigen Vector Matrix " P = [v_1 v_2 ... v_n] \ \
& A P = A [v_1, v_2 ... v_n] \ \
& A P =  [A v_1, A v_2 ... A v_n] \ \
& "By defintion" ... A v = lambda v  \ \
& A P =  [A v_1, A v_2 ... A v_n] =  [lambda v_1,lambda v_2 ... lambda v_n] \ \
& A P =  [lambda v_1,lambda v_2 ... lambda v_n]  = [v_1, v_2 ... v_n] mat(λ_1, 0 , ..., 0; 0, λ_2, ... 0 ; dots.v , dots.v , dots.down, dots.v; 0, 0, dots.h , λ_n)\ \
& A P =  [v_1, v_2 ... v_n] mat(λ_1, 0 , ..., 0; 0, λ_2, ... 0 ; dots.v , dots.v , dots.down, dots.v; 0, 0, dots.h , λ_n) = P D\ \
& A P =  P D\ \
& A  =  P D P^(-1)\ \
$$

##  Diagonalizable Matrix - Condition

Given matrix $A in RR^(n times n)$, A is diagonalizable IFF
-  Sufficient Condition: It has n distinct eigen values ($lambda$ ) of A 
	- Automatically means n L I eigen vectors. ==> Which is the necessary condition
- Necessary Condition: It has n L I eigen vector
	- Even if any of the n eigen values are non-distinct   we MAY have n LI eigen vectors.

## Geometric Intuition of $A x = P D P^(-1) x$

- Eigen vector matrix P geometrically represent a translation from Eigen Coordinate system to Standard Coordinate system.
	- eigen vectors as expressed in the standard co-ordinates. 
	- They may be always unitary in eigen world but standard coordinate/our world they means something else.
	- Thus P represents a translation eigen language to our standard coordinate language
- $P^(-1) x$ : Translates x "back" from standard coordinates to Eigen Basis/Coordinates system.
- $D(P^(-1)) x$ : Scales each eigen coordinate  independently by $lambda_i$ - i.e scaling along the associated eigen vector basis oonly
- $P(D(P^(-1))) x$ :  Translates Eigen Coordinates back to standard coordinates or undoes whatever translation $P^(-1)$ did to begin with.


---
# Case Studies

> [!example] Examples
> Contents


---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  