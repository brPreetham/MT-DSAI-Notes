---
{"dg-publish":true,"permalink":"/notes/linear-independence/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.749+05:30","updated":"2026-12-29T16:26:03.750+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 05"],"Module":["15. Linear Algebra – Vector Space Geometry "],"SubModule":["03."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Linear Independence
> A set of vectors ${v_1,v_2,...,v_k}$ are **linearly independent** if **No Vector** in the set can be re-written as the linear combinations of the other vectors in the set.
> 
> Intuition : Every vector in the set brings in  an unique information about new geometric direction or dimension of the system. 

> [!Abstract] Linear Dependence
> A set of vector are linearly dependent if at least one vector in the set can be written a linear combination of the others.


> [!NOTE] Notation and Formula
> $$
> & "Linear Independence Criteria" \ \
> &  "Homogeneous Vector equation: " \ \
> &  c_1 v_1 + c_2 v_2 + ...+ c_k v_k = 0  \ \
> &  c_1 v_1 + c_2 v_2 + ...+ c_k v_k = 0 ==> c_1 = c_2 = ... = c_k = 0 " ... only trivial solution for the equation" \ \
> & "Quite obvisious as the LI vector cannot be expressed with any combo of the others" \ \
> & "Matrix Form:" \ \
> &  "Let  A " = [v_1,v_2...v_k] in RR^(m times k)  \ \
> &  A c = 0 " ... has only trivial solution c = 0 ==> ran(A) = k => O pivot in every column"
> $$


---
# Breakdown

## Linear dependence checks

1. Any set containing zero vector which is not a null set is linearly dependent
	- 0 vector can be easily expressed as c1 0 + 0 v1 = 0 for any nonzero c1
2. More vectors than the dimension.
	- if there are n dimension then only n vectors can bring in new information about each dimension
	- n+1 th vector will have redundant information about one of the n dimension.
3. for a square matrix A = vector are dependent if $$det(A) = 0 ==>  "Linear Dependence"$$


---
# Case Studies

> [!example] Test if v1 v2 and v3 are linearly independent
> $v_1 =mat(1;2;3) , v_2 = mat(2;5;7)  , v_3 = mat(1;3;4)$
> 
> Idea: Calculate the RREF and check for rank of matrix is 3
> $$ 
> mat(
  1, 2, 1 ;
  2, 5, 3 ;
  3, 7, 4 ; ) \ 
  R_3 <-R_3 - 3R_1 
  R_2 <- R_2 - 2R_1 
> mat(
  1, 2, 1 ;
  0, 1, 1 ;
  0, 1, 1 ; ) \ 
  R_3 <- R_3 - R_2 
> mat(
  1, 2, 1 ;
  0, 1, 1 ;
  0, 0, 0 ; ) \ 
  $$

> We see that rank(matrix) =2 < 3 . Thus we do not have information about all the dimension to work out a unique solution. 
> We will express one dimension in terms of the other. 
> Which means of the 3 one of the vectors is bringing in a redundant information that is already given by other 2 .
> WE can see it here already v2 = v1 + v3 or v1 -v2 + v3 = 0 , c = (1,-1,1)



 


---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  