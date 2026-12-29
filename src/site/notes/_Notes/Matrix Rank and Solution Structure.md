---
{"dg-publish":true,"permalink":"/notes/matrix-rank-and-solution-structure/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.777+05:30","updated":"2026-12-29T17:14:15.025+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["14. Linear Algebra – Computational Mechanics "],"SubModule":["05."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Rank 
> rank(A) : number of pivot (non-zero) rows in the REF or RREF of A.
> Also the Max number of linearly independent rows of A - All other col is linear combination of independent.s
> REF/RREF is method of eliminating dependent rows i.e removing redundant information from LSOE.

> [!Abstract] Nullity
> Nullity(A) : Number of free variables (cols without pivots ) in Ax = 0
> Represents the degrees of freedom in the solution space.


> [!NOTE] Notation and Formula
> $$
> &   0 <= "rank"(A) <= "min"(m,n) &\ \
> &  "rank"(A) + "nullity"(A) = n  = "Pivots + Free Variables = Total Columns" \ \
> &  x_"general" = x_p + x_h = "particular Soln" + "homogenous soln" &
> $$


---
# Breakdown

## Row Rank == Col Rank

- Theorem of LA states that
	- Number of linearly independent Rows  == number of linearly independent Col for LSOE A.
- Max number of independent Rows of cols (i.e pivots) is min (m,n)

## Full Rank Martrices

- All Cols are linearly independent => All Cols have pivots
- Zero free variables => nullity(A) = 0
- rank (A(mxn)) = min(m,n)
- Have unique solutions
## Rank Deficient Matrices

- rank(A)  < min(m,n) ; nullity(A) > 0
- Alteast 1 of the col is linear combo of other cols

## Solution properties using rank
1. Consistent / Unique Solution : Rank(A) = Rank(\[A|b]) = n
2. Consistent / Many Solution : Rank(A) = Rank(\[A|b]) < n
3. Inconsistent  / No Solution : Rank(A) < Rank(\[A|b]) 
	- => \[b] = 0 => non-zero = 0 --> Inconsistent system 

---
# Case Studies

> [!example] Rank - Nullity & Solution 
> Suppose a (3 x 4) system (m = 3, n = 4) reduces to the REF:
> $$A = mat(1,3,0,-2,5;0,0,1,4,-1;0,0,0,0,0; augment: #(vline: 4))$$
> rank(A) = 2
> rank(\[A|b]) = 2  (rows without 0s in REF)
> nullity(A) = 2  (2 cols without pivots) = number of free variables. 
> m,n = 3,4
> r = r(a|b ) < n => consistent infinite solution. 
> 
> free variables = x2, x4
> 
> General Solution =
> x3 = -4 * x4 - 1
> x1 = 5-3*x2 + 2* * x4
> $$ &x = mat(5-3x_2 + 2x_4;x_2;-4x_4 -1;x_4) \
>    &x = mat(5;0;-1;0) + x_2 mat(-3;1;0;0) + x_4 mat(2;0;-4;1) \
>    &x_p = mat(5;0;-1;0) \
>    &x_h = x_2 mat(-3;1;0;0) + x_4 mat(2;0;-4;1) \
>    &x = x_p + x_h
> $$





---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  [[_Notes/The Four  Fundamental Subspaces\|The Four  Fundamental Subspaces]]  [[_Notes/Determinants\|Determinants]]
Opposes ::  