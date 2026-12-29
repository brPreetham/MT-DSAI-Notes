---
{"dg-publish":true,"permalink":"/notes/vector-space-and-subspaces/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.210+05:30","updated":"2026-12-29T16:26:04.210+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 05"],"Module":["15. Linear Algebra – Vector Space Geometry "],"SubModule":["01."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!Abstract] Vector Space 
>  Formally : A non-empty set V equipped with vector addition and scalar multiplication that is closed under linear combinations and obeys the 8 standard arithmetic rules 
>  Arithmetic rules : commutative , associative, distributive, additive Identity - zero vector 0, additive inverse, multiplicative identity 1
>  
> Intuitively : Universe of vectors that is completely closed w.r.t results of linear combination of vectors from the space. 
> Any linear combinations of the vectors from the universe produces another vector that belongs to the universe.
> 
 

> [!Abstract] Subspace 
> A non-empty subset W of vector space V that forms a valid vector space in it own right obeying the 8 standard rules of arithematic.
> 
> Intuition: Subset of vector space (and thus which obey all rules of Vector space) but is self contained and vector operations produce results with in the sub-space.

> [!NOTE] Notation and Formula
> $$
> &  V: "Ambient Vector Space"\ \
> &  W ⊆ V: "W is subspace of V"\ \
> &  0 : "The Zero vector (additive identity)"
> $$

---
# Breakdown

## 8 Vector space axioms
- For all $u,v,w in V$ and scalars $c,d in RR$ 

| #   | Axiom Name                                                                                          | Notationally.                                                 |
| --- | --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| 1   | Additive Commutativity                                                                              | $u + v = v+ u$                                                |
| 2   | Additive Associativity                                                                              | $(u + v) + w = u +(v +w)                                      |
| 3   | Distributivity (Scalar over vector)                                                                 | $c(arrow(u)+arrow(v)) = c arrow(v) + c arrow(u)$              |
| 4   | Distributivity (Vector over Scalar)                                                                 | $arrow(u) (c + d) = c arrow(u) + d arrow(u)$                  |
| 5   | Additive Identity(Zero Vector)                                                                      | $arrow(0) in V  ==> arrow(u) + arrow(0) = arrow(u)$           |
| 6   | Multiplicative Identity <br>(1 is a scalar value - Vector x Vector<br>not allowed in vector space.) | $1 u  = u$                                                    |
| 7   | Additive Inverse                                                                                    | $forall arrow(u) , arrow(-u) in V ==> arrow(u) +arrow(-u) =0$ |
| 8   | Associativity of scalar multiplication                                                              | $c( d arrow(u)) ) = (c d) arrow(u)$                           |
## 3 Conditions that Sub-space must obey

1. Zero Vector : $arrow(0) in W$  -> Proves W is non empty
	- A sub-space of V may not contain $arrow(0)$ then Additive identity axiom doesn't apply => not  a subspace
	- All other axioms transfer neatly to all subsets of vector space. But only sub-space obeys all rules including containing $arrow(0)$ 
2. Closure under Addition: if $u,v in W ==> u+v in W$
	- Additive operations may cause resulting vector go out of bounds - hence this rule.
3. Closure under Scalar Multiplication: if $arrow(u) in W, c in RR ==> c arrow(u) in W$
	- Scalar Multiplication operations may cause resulting vector go out of bounds as well - hence this rule.

## Geometric Intuition of Subspaces in $bold(RR^3)$

Every possible subspace of $RR^3$is strictly one of four geometric objects:
1. **Zero Subspace** : {0} (origin point alone)
	- Obeys all axioms of vector spaces
2. **1D Subspace** : Any line passing through Origin
	- Any vector operations/axioms will keep the result inside the line
3. **2D Subspace** : Any plane passing through Origin
	- Any vector operations/axioms will keep the result inside the plane
4. **3D Subspace** :  All of $RR^3$ itself.

For an Vector Space of $RR^n$ there would be (n+1) sub-spaces. 1 for each added dimensions + 1 for {0}

---
# Case Studies

> [!example] Examples - Valid subspace
> For $W = {mat(delim:"[" , x; y; z) in RR^3 : 2 x - y +4 z =0 }$
> Check if it's a valid subspace
> 1. Should contain {0}
> 	-  substituting 0 for x,y,z and check if equation holds true.
> 	- 2 x 0 - 0 + 4 x 0 is indeed 0
> 2. Addition should stay with in W
> 	- Consider $u,v in W$ 
> 	- Substitute u + v in the equation check for contradictions.
> 	- $2x -y + 4 z = 0 \ 2( u_x + v_x) - (u_y + v_y) + 4(u_z + v_z) = (2u_x -u_y + 4u_z)  + (2v_x -v_y + 4v_z)$
> 	- Since $u,v in W => (2u_x -u_y + 4u_z) =0  ,  (2v_x -v_y + 4v_z) =0$
> 	- Thus $(2u_x -u_y + 4u_z)  + (2v_x -v_y + 4v_z) = 0 + 0 =0$
> 	- Yes the result in in the sub-space
> 3. Scalar multiplication should stay within
> 	- Consider $u in W , c in RR$
> 	- Substitute cu in equation 
> 	- $2x -y + 4 z = 0 \ 2( c u_x ) - (c u_y ) + 4( c u_z ) = c (2u_x -u_y + 4u_z)$
> 	- Since $u in W => c (2u_x -u_y + 4u_z) = 0$
> 	- $c (2u_x -u_y + 4u_z) = c 0 = 0$
> 	- Yes the result is in the sub-space
> Thus W is a valid sub-space.


> [!example] Non Subspace
>  Shifted Plane  ( 2x - y +4x = 5) : 
> 	 - Doesn't pass through zero; infact plane is at 5 units away from 0  
> 	 - Thus not  a sub-space
>  First Quadrant or Any quadrant: 
> 	 - Although it has 0 contained, A simple -1 scalar multiplication will shift result to another quadrant. R
> 	 - Thus not a sub-space.


---
# Diverse

- Intersection of two sub-space is always a sub-space 
	- For $W_1 , W_2 in W  => W_1 inter W_2 in W$
		- For Two planes passing through 0 the result is line passing through 0
		- For Two lines passing through 0 the result is {0}
- Union of two sub-space is almost never a sub-space 



----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  