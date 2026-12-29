---
{"dg-publish":true,"permalink":"/notes/the-four-fundamental-subspaces/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.137+05:30","updated":"2026-12-29T17:15:21.433+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 05"],"Module":["15. Linear Algebra – Vector Space Geometry "],"SubModule":["05."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] The Four  Fundamental Subspaces
> Every matrix $A in RR^(m times n)$ naturally defines **four core vector subspaces**
> - Two subspaces  belonging in **Input space** $RR^n$ 
> - Two subspaces  belonging in **Output space** $RR^m$ 
>
>The four sub-spaces completely determine what the linear transformation **Ax can reach and what information it throws away** 

> [!Abstract] The Column Space  $C(A) subset.eq RR^m$
> The span of all columns of A - Set of **All possible outputs  $b = Ax$** 

> [!Abstract] The Null /Kernel Space $N(A) subset.eq RR^n$
> The set of **all input vectors x**  that A maps to zero vector / zero sub-space

> [!Abstract] The Row Space $C(A^T) subset.eq RR^n$
> The span of all rows of A (i.e cols of $A^T$) 

> [!Abstract] The Left Null / Cokernel Space $N(A^T) subset.eq RR^m$
> The set of all  vectors  that map to zero when multiplying A from the left ($y^T A = 0^T <==> A y^T= 0$)

> [!NOTE] Notation and Formula
> $$
> &"Column Space :" C(A) = {A x : x in RR^n} ⊆ RR^m\ \
> &"Null Space :" N(A) = { x in RR^n : A x = 0} ⊆ RR^n\ \
> &"Row Space :" C(A^T) = { A^T y : y in RR^m } ⊆ RR^n\ \
> &"Left Null Space :" N(A^T) = { y in RR^m : A^T y = 0} ⊆ RR^m\ \
> $$


---
# Breakdown

## Analogy - Civil engineering

- Imagine a civil engineer working with a client to design a structure
- Client specifies his inputs as a set formal requirements 
	- The inputs are mish mash of  structural "features"
- Engineer **outputs** a structural design from requiremnts 
	- Design highlights the main features of structure
	- Each feature gets some weightage based on overall balance of the design
	- There may be more than one designs (outputs)
		- Different design gives different weightage to different feature and overall balance

**Transformation Matrix** : The engineer that transform inputs to designs.
**Row Space** : Set of all possible combination of input requirements for the same structure.
**Col Space**: Set of all possible design for the structure
**Null Space**: Invalid inputs that don't relate to the structure or structural engineering.
	- Clients may provide inputs that doesn't have anything to do with structure
	- Such inputs have zero impact on the design.
	- These are "perpendicular" to the "plane of understanding/inputs" of engineer.
**Left Null Space**: Designs that engineer cannot even produce.
	- A electronics/mechanical/electrical engineering design that engineer will never be able to output
	- These designs are perpendicular to the capability of  civil engineer.

## Fundamental theorem of Linear Algebra  (Orthogonal Complements)

The four subspaces pair up to 2 perpendicular (orthogonal pairs) inside $RR^n$ and $RR^m$

1. **In input space $RR^n$** Every vector in $C(A^T)$ is perpendicular to every vector in N(A) 
   $$C(A^T) ⟂ N(A) , dim(C(A^T)) +dim(N(A))  = r+(n-r) = n$$
2. **In output space $RR^m$** Every vector in $C(A)$ is perpendicular to every vector in $N(A^T)$
   $$C(A) ⟂ N(A^T) , dim(C(A)) +dim(N(A^T))  = r+(m-r) = m$$

## Finding out Bases from RREF

Let $A in RR^(m times n) "with rank"(A) =r$  --> r pivots in RREF(A)

| #   | Name      | Subspace | $in$   | Dim <br>(d) | How to find a Basis from RREF(A)                                                                                                        |
| --- | --------- | -------- | ------ | ----------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Col       | $C(A)$   | $RR^m$ | r           | Take the r pivot cols from ORIGINAL Matrix A<br>(**Never from RREF(A)** As row transformations <br>does NOT preserve col relationships) |
| 2   | Null      | $N(A$)$  | $RR^n$ | n-r         | Solve Rx = 0 and extract n-r  special solutions<br>(set one free variable = 1, others =0)                                               |
| 3   | Row       | $C(A^T)$ | $RR^n$ | r           | Take the r non-zero rows of RREF(A) <br>(OR Rows of Original matrix A)                                                                  |
| 4   | Left Null | $N(A^T)$ | $RR^m$ | m-r         | Solve $A^T y =0$ (or find E such that E A = RREF(A)<br>and Read the the bottom m -r rows of E)                                          |

---
# Case Studies

> [!example] Find bases for all subspaces of 3x4 matrix.
> let A = $mat(
  1, 2, 0, 1 ;
  2, 4, 1, 3 ;
  3, 6, 1, 4 ;
) m = 3 n= 4$ 

#AMESRevision  Workout other examples as well. Especially left null.
Step1 : RREF 
R3 <- R3 -3xR1
R2 <- R2 -2xR1

let A = $mat( 1, 2, 0, 1 ; 0, 0, 1, 1 ; 0, 0, 1, 1 ;)$

R3 <- R3 -R2

let A = $mat( 1, 2, 0, 1 ; 0, 0, 1, 1 ; 0, 0, 0, 0 ;)$

r =2
Step 2 :  Basis of C(A) = Pivot cols of A = $cal(B)_C(A)={mat(1;2;3),mat(0;1;1)}$

Step 3: Null space.  Solve RREF(A)  for special solution for dim = n-r = 4-2 =2 variable.
Rx = 0  => $x_1 + 2 x_2 + x_4 = 0 , x_3 + x_4 =0$
$x_1= -2 x_2 - x_4, x_3 = -x_4$
Setting x2 to 1 and x4 to 0 yield : x1= -2, x2=1,x3=x4=0
Setting x2 to 0 and x4 to 1 yield : x1= -1, x2=0,x3=x4=1
$cal(B)_N(A) ={mat(-2;1;0;0), mat(-1;0;1;1)}$

step 4: Row space:
$cal(B)_c(A^T) ={mat(1;2;0;1), mat(0;0;1;1)}$

step 5: left null space: read the bottom m-r = 3 -2 =1 rows.
E = $mat(x,x,x;y,y,y;1,1,-1)$
E A = RREF .... at least the bottom row of the rref == 0 , 0 0 0


${} cal(B)_N(A^T) ={mat(1;1;-1)} {}$


---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  