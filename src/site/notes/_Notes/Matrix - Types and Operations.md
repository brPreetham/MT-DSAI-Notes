---
{"dg-publish":true,"permalink":"/notes/matrix-types-and-operations/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.772+05:30","updated":"2026-12-29T16:26:03.773+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["14. Linear Algebra – Computational Mechanics "],"SubModule":["02."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Matrix 
> Rectangular array of numbers(scalars) arranged in rows and columns.
> Compact storage structures for data/equation
> Linear operators that transform vectors from one space to another.


> [!NOTE] Notation and Formula
> $$
> &  A in R^(m times n) : "Matrix A with m rows and n cols" \
> &  a_(i j)  : "Element in matrix at ith row and jth col" \
> &  I_n  : "n x n identity matrix. Only diagnol elements are  1s and rest are zero" \
> &  0_(m × n)  : " Zero Matr - m x n matrix with all elements set to 0s" 
> $$


---
# Breakdown

## Types of Matrices

1. **Square Matrix** : m x n matrix with m == n
2. **Triangular Matrix** : 
	- **Upper Triangular**: All entries below the leading diagonal are 0 ($a_(i j) = 0 forall i>j$)
	- **Upper Triangular**: All entries above the leading diagonal are 0 ($a_(i j) = 0 forall i<j$)
3. **Diagonal Matrix** : Matrix where non-diagonal entries are zero ($a_(i j) = 0 forall i!=j$)
	- Upper triangular + lower Triangular
4. **Symmetric** : Elements of either side of leading diagonal are mirror images (i.e $a_(i j)=a_(j i) , A=A^T$)
	- Symmetric matrix are transpose of themselves
5. **Skew Symmetric**: Equals to to negative of its Transpose ($A^T=-A$)
6. **Orthogonal Matrix** : A matrix Q such that its product with its transpose is an identity matrix  
	- $Q: Q^T Q = I  <==> Q^T = Q^(-1)$

## Matrix Operations

### Addition / Subtraction
- A + B = C  --> Cij = Aij+Bij
- A - B = C  --> Cij = Aij-Bij
### Scalar Multiplication
- k A = C   --> Cij = k Aij
### Matrix Multiplication
- Only applicable between matrices where 
	- number of cols in first matrix == Number of rows in second
-  $A in R^(m times k)  "and" B in R^(k times n)  " Product " C =A B in R^(m times n) "where" c_(i j) = sum_(p=1)^k a_(i p) b_(p j)$ 
### Transpose
- Rows become columns and column becomes row.
- $A^T = B "where " b_(i j) = a_( j i)$
## Trace (Square Matrices only)
- Valid for Squar matrices only
- Sum of elements leading diagonal
- $"tr"(A) = sum_(i=1) ^n a_(i j)$

## Determinant (Square Matrices only)
- Valid for Square matrices only
- Results in a scalar values
$$& det( mat(delim:"|",a, b ;c, d ;) ) = a d - b c &\
& det( mat(delim:"|",a, b ,c; d, e, f ; g,h,i) ) = a(e i- f h) - b(d i - f g) + c(d h - e g)&$$
### Rank of matrix
- rank(A) = number of linearly independent rows(or cols) in the matrix
- Linearly dependent rows(or cols) can be expressed a linear combination of other rows(or cols) in the matrix.

## Algebraic properties. 


| Op       | Commutative     | Associative       | Distributive | Transpose Reverasl |
| -------- | --------------- | ----------------- | ------------ | ------------------ |
| Multiply | AB != BA        | A(BC)  = (AB)C    |              |                    |
| Addition | A+B=B+A         | A+(B+C) = (A+B)+C | A(B+C)=AB+AC |                    |
| Trace    | tr(AB) = tr(BA) |                   |              | tr($A^T$)=tr(A)    |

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