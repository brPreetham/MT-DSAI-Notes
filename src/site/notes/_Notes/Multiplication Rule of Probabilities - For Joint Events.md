---
{"dg-publish":true,"permalink":"/notes/multiplication-rule-of-probabilities-for-joint-events/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.817+05:30","updated":"2026-12-29T16:26:03.817+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["07.Introduction to Probability"],"SubModule":["04.02.02"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Multiplication Rule"]}}
---

# Abstract

> [!NOTE] Multiplication Rule of Probabilities - For Joint Events
> Multiplicative rule tells us how to calculate probabilities for a compound event involving joint occurrence  of simpler events.


---
# Breakdown

Multiplicative rule applies when compound event can be expressed as joint occurrence of both event. 

## General Case

Governs the  probabilities of events when all of events are required to happen together/jointly.

$$
 P(A inter B) = P(A) * P(B|A)
$$
P(B|A) :: Probability of event B happening given that event A has already happened. This is the conditional probability.

### [[_Notes/Independent Probabilistic events\|Independent Events]] Subcase

For independent events conditional probability becomes the probability of the event itself. i.e P(B|A) = P(B). This is because the event are Independent and occurrence of one doesn't have any impact on the other. 

$$ P(A inter B) = P(A) * P(B) \ forall "Independent events A and B"
$$



---
# Case Studies

## General/Dependent events Case

> [!example] Multiplication Rule - General/Dependent events case. 
> 
> A = Drawing a spade and not replacing it in deck
> B = Drawing a spade again 
>
> A is affecting the outcome of B. So events are dependent
>
> P(A) = 13/52 = 1/4
> P(B|A) = 12/51    - now there 12 cards of spades and 51 cards in total
> 
> P( A $inter$ B) = P(A) * P(B|A) 
>     = 1/4 \* 12/51
> 	= 1/17
> 

## Multiplication Rule - Independent events

> [!example] Multiplication Rule - Independent events case. 
> 
> A = Rolling a die to get a number < 2
> B = Tossing a coin to get a heads
>
> A is NOT affecting the outcome of B. So events are Independent
>
> P(A) = 2/6 = 1/3
> P(B|A) = P(B) =  1/2 - A happening doesnt impact B
> 
> P( A $inter$ B) = P(A) * P(B) 
>     = 1/3 \* 1/2
> 	= 1/6


---
# Diverse




----
# References
Derived From ::  [[_Notes/Probability Rules for Compound Events\|Probability Rules for Compound Events]]
Related To ::  [[_Notes/Addition Rule of Probabilities - For Union of Events\|Addition Rule]]
Leads To ::  
Opposes ::  