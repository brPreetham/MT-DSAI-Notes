---
Semester:
  - Sem 1
Subject:
  - AMES
Session:
  - Session 02
Module:
  - 07.Introduction to Probability
SubModule:
  - 04.02.01
Status:
  - Done
DueDate:
tags:
  - "#MTech"
  - "#DSAI"
  - "#AMES"
aliases:
  - Addition Rule
---
# Abstract

> [!NOTE] Additive Rule of Probabilities - For Union of Events
> Additive rule tells us how to calculate probabilities for a compound event involving occurrence of either of events.


---
# Breakdown

Additive rule applies when the compound event can be expressed as united outcomes of two or more simplified events.

## General Case

Governs the  probabilities of events either of which can happen .

$$
P(A union B) = P(A) + P(B) - P(A inter B)
$$

Probability of either of the event happening is the sum of individual probabilities less the probability of both events a happening together.

![[NonMutuallyExclusiveEvents.excalidraw]]

### [[Mutually Exclusive Events in Probability|Mutually Exclusive Events]] Subcase.

In case of mutually exclusive event there is not common outcomes thus P(A $inter$ B ) is 0 and hence the formula becomes

$$
P(A union  B) = P(A) + P(B) \ forall "Mutually exclusive event A and B"
$$



---
# Case Studies

## Union of  events.

> [!example] Examples
> Compound event C: A die roll results in either an Even Number or Number less than 2
> To simplify the probability calculation we express it as an union of two  separate events.
> A : Roll results in Even number
> B : Roll results in a number < 3
> 
> C = A U B
> 

## Addition Rule - General Case. 

> [!example] Addition Rule - General case. 
> 
> A = Selecting king in a deck at Random 
> B = Selecting diamond suite  from a deck at random
>
>Events are not mutually exclusive. Diamond can be King.
>
> P(A) = 4/52 = 1/13
> P(B) = 13/52 = 1/4
> P(A $inter$ B) =  1/52  Only 1 card which both king and diamond
> 
> P( A $union$ B) = P(A) + P(B) - P(A $inter$ B)
>     = 1/13 + 1/4 -1/52
> 	= 4/13
> 


## Addition Rule - Mutually exclusive

> [!example] Addition Rule - General case. 
> 
> A = Selecting king in a deck at Random 
> B = Selecting Queen in a deck at Random 
>
>Events are  mutually exclusive. Queen can't be King.
>
> P(A) = 4/52 = 1/13
> P(B) = 4/52 = 1/13
> P(A $inter$ B) =  0  -- Mutually exclusive
> 
> P( A $union$ B) = P(A) + P(B) 
>     = 1/13 + 1/13
> 	= 2/13
> 



---
# Diverse




----
# References
Derived From ::  [[Probability Rules for Compound Events]]
Related To ::  [[Multiplication Rule of Probabilities - For Joint Events|Multiplication Rule]]
Leads To ::  
Opposes ::  