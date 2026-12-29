---
{"dg-publish":true,"permalink":"/notes/gaussian-elimination-and-rref/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.678+05:30","updated":"2026-12-29T16:26:03.678+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["14. Linear Algebra – Computational Mechanics "],"SubModule":["04."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Gaussian Elimination and REF
>  A systematic elementary matrix row transformation algorithm to simplify LSOE in augmented matrix \[A|b] form into a Row Echelon Form(REF)
>  REF can be used to solved the LSOE via back substitution.
>  REF is a staircase like matrix with only 0s below leading pivot row entries

> [!Abstract] Gaussian-Jordan Elimination and RREF
>  GJE further extends elimination to convert the REF to Row Reduced Echelon Form (RREF)
>  RREF augmented matrix has only leading pivot row entries as non-zero elements.
>  RREF encodes the solution to LSOE directly.

> [!NOTE] Notations  for GE and REF/RREF
> $$
> &  R_i <-> R_j  : "Swap row i and j" \ 
> &  R_i <- c R_i + d R_j ... ∀  c != 0 : "Linear Transform rowi and rowj and assign the result back to row i" \ 
> & "Pivot Position" : "Location of the first non-zero entry(leading entry) in each non-zero row of an echelon form" \
> & "Basic/Pivot Variables" : "Unknowns corresponding to the columns in each non-zero row of an echelon form" \
> & "Free Variables" : "Location of the first non-zero entry(leading entry) in each non-zero row of an echelon form"
> $$


---
# Breakdown

## REF vs RREF Rules 
- REF.
	1. All zero rows sit at the bottom of the matrix.
	2. The leading entry of row below should be to the right of pivot in the row above.
	3. All entry below a pivot element in a column  should be zeros.
- RREF
	4. Every pivot value need to be normalized to 1 => Leading 1s
	5. Every leadin 1 is the only non-zero entry in the column.
- Uniqueness Theorem : Many REFs possible. RREF for LSOE is unique

## RREF  to Solution
- No Solution(Inconsistent) : 
	- A row might appear in the form \[0,0...0|c] for nonzero c 
	- contradicts c = 0 vs  c!=0 as the reduced equation suggests
	- inconsistency => No solution.
- Unique solution :
	- Every variable column has pivot (no free variable)
	- No contradictory rows
- Infinitely many solutions.:
	- no Contradictory rows.
	- At least 1 variable column lacks a pivot

---
# Case Studies
#AMESRevision 
> [!example] Examples
> Solve the system:
> $$ &cases(x_(1)+ 2 x_(2)- x_(3)= 3, 2 x_(1)+ 4 x_(2)+ x_(3)= 9) &$$
> Step1: Augmented Marix
> $$ mat(delim:"[",1,2, -1,3;2,4,1,9; augment: #(vline: 3))$$
> 
> Step2 : Forward Phase -> REF- Eliminate below thefirst pivot using R2<= R2 -2R1
> 
>$$mat(delim:"[",1,2, -1,3;
>               0,0,3,3; 
> augment: #(vline: 3))$$
> 
> Step3: Backward Phase
>$$mat(delim:"[",1,2, -1,3;
>               0,0,3,3; 
> augment: #(vline: 3))$$
> $$R_2 <- R_2 / 3 \
> R_1 <- R_1+R_2 \
>&mat(delim:"[",1,2,0,4;
>                0,0,1,1; 
> augment: #(vline: 3)) ... R R E F ( "Unique")$$
> 
> Step 4 :  Interpret Solution
> - Basic Variables: x1, x3
> - Free Variables - no Pivot: x2 =t 
> - Rewrite LSOE : x1 +  2 * x2 = 4  => x1 = 4 -2t  and x3=1
> - Vector solution
>   $$&x= vec(4-2t,t,1) \ 
>   &x= vec(4,0,1) + vec(4-2t,t,1) \
>    &x= vec(4,0,1) + t times vec(-2,1,0)$$



---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  [[_Notes/Matrix Rank and Solution Structure\|Matrix Rank and Solution Structure]]
Opposes ::  