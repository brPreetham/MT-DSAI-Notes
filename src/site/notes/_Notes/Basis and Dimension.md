---
{"dg-publish":true,"permalink":"/notes/basis-and-dimension/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.300+05:30","updated":"2026-12-29T16:26:03.300+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 05"],"Module":["15. Linear Algebra – Vector Space Geometry "],"SubModule":["04."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Basis 
> Intuitive: Basis is smallest set of vectors which spans the entire vector space.
> Minimal set of vectors whose linear combinations can produce the entire vector space. 
> It is the **BASIS** on which entire vector space can be built.
> 
> Formal: A set of vectors $cal(B)={v_1,v_2,...,v_d} in V$ that satisfies the following conditions
> 1. $"Span"(cal(B)) = V$ - Large enough to reach every vector in V
> 2. $B$  is linearly independent - Small enough to have Zero redund

> [!Abstract] Dimension ($dim(V)$)
> Exact number of vectors d in any basis of V

> [!NOTE] Notation and Formula
> $$
> & cal(B) = {v_1,v_2,...,v_d} : " An ordered basis for V" \ \
> & [x]_cal(B) = mat(c_1;c_2; dots.v; c_k) in RR^d : "The coordinates Vector of x relative to Basis " cal(B) "where " x = c_1 v_1 +c_2 v_2 + ... + c_k v_k \ 
> &  "         ... which is expressing x interms of " cal(B) \ \
> & dim(RR^n) = n \ \
> & dim({0}) = 0
> $$


---
# Breakdown

## The Two Sided Goldilocks principle

- Too few vectors (k<d) : Easy to be linearly independent but impossible to span V (Unreachability)
- Too many vectors (k>d) : Easy to be span V but impossible to be linearly independent (Redundancies)
- Just right (k=d) : Spans V and Linearly independent ==> Basis.

## Three Fundamental Basis Theorems:

### 1. Basis Invariance Theorem

- There may be many bases for a vector space V
- But every single basis of the bases contains exactly same number of vectors (d)
- Invariant d makes dim(V) well defined.
- Ex: every d-dimensional space requires exactly d basis vectors.

### 2. Unique Coordinate representation Theorem

- Upon fixing ordered basis $cal(B) = {v_1,v_2,...,v_d}$
- Every vector $x in V$ can be written as a linear combination of $cal(B)$ in one and only one unique way.
	- (Plain English : This says that there is only one coordinate for a vector/point in a basis system)
-  Side effect : This let us treat any abstract d-dimensional vector space (polynomial, matrices, signals) identical to $RR^d$ via its coordinates $[x]_cal(B)$

### 3. The "2 for 1" Shortcut Theorem 

- if dim(V) = d is known and set $cal(B)$ contains exactly d vectors:
	- if $cal(B)$ is linearly independent, 
		- it automatically span V  
			- i.e it is a basis of V
	- if $cal(B)$ spans V 
		- it is automatically linearly independent 
			- i.e it is a basis of V

---
# Case Studies

> [!example] Finding a basis and dimension of a Subspace in $RR^3$
> Let $W={mat(x;y;z) in RR^3 : x -2y +3z = 0}$ .
> Find basis for W and dim(W).
> x - 2y + 3z = 0
> x = 2y - 3z 
> 
> x = $mat(2y - 3z; y;z)$
> 
> x = $mat(2y ;y;0) + mat(-3z; 0; z)$
> 
> x=$y mat(2;1;0) + z mat(-3;0;1)$
>
> Basis =$cal(B) =  {mat(2;1;0) , mat(-3;0;1)}$
> 
> We can express the solution to the equation interms of these two vectors
> dim(B) = 2


---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  