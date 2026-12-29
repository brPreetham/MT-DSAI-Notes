---
{"dg-publish":true,"permalink":"/notes/conditional-probability/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.397+05:30","updated":"2026-12-29T16:26:03.398+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["07.Introduction to Probability"],"SubModule":["05."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!NOTE] Conditional Probability
> Conditional probability of a given event A w.r.t B is defined as the probability of the event A happening given that event B has already happened.


> [!Formula] Notation and Formula.
> $$
> P (A | B) = P(A inter B) / P(B)
> $$

---
# Breakdown

## Intuition

> [!NOTE] Intuitive Understanding of Conditional Probability
> The Primary Event occurring Shrinks the sample space to just the outcomes favoring the primary event. And then from that new sample space we find out the probability of secondary event.
> 
> How likely are the outcomes A via outcomes common (i.e A $inter$ B) against the outcomes of B => oc(A $inter$ B) / oc(B) = P(A$inter$B)/P(B)

## Derivation of Condition Probability formula

> [!done] Derivation
> $$
>   "Given that  B has occurred" \ \
>   "Conditional Probability is the likelihood of A occurring alongside B"  \ \
>   
>   "Odds"(A|B) = "Outcomes"("A occuring alongside B") / "Outcomes"("B occuring out side of A") \ \
>   "Odds"(A|B) = "Outcomes"( A inter B)  / "Outcomes"(" B occurring outside of A") \ \
>   "Odds"(A|B)  = "Outcomes"(A inter B) / "Outcomes"(B-A) \ \
>   "Using formula to convert odds to probability" \ \
>   P(A|B) =  "Outcomes"(A inter B) / ("Outcomes"(B-A) + "Outcomes"(A inter B)) \ \ 
>   P(A|B) =  "Outcomes"(A inter B) / ("Outcomes"(B)) \ \
>   P(A|B) =  "Outcomes"(A inter B) / ("Outcomes"(B)) * "Outcomes"("Sample Space") / "Outcomes"("Sample Space") \ \
>   P(A|B) =  "Outcomes"(A inter B) /  "Outcomes"("Sample Space") * "Outcomes"("Sample Space") / ("Outcomes"(B)) \ \
>   P(A|B) = P(A inter B) / P(B)
> $$


---
# Case Studies

> [!example] Examples
> Given that Product of numbers from pair of rolled dice is 6. Calculate probability of second die is an even number.
> 
> A - Second die rolls to a even number
> B - Product of number on both die is 6
> 
> B = ((1,6), (2,3), (3,2), (6,1))
> A $inter$ B  = ((3,2), (1,6))
> 
> P(A $inter$ B) = 2/36
> P(B) = 4/36 = 1/9
> 
> P(A|B) = 2/36 / 1/9 = 2/36 * 9 = 1/2
> 
> This means for every 2 times that product is 6 the second dice rolls an even number




---
# Diverse

Conditional probability of independent events is the same as the general probability of the events. This is because non/occurrence of one conditional event doesn't have a bearing on other and thus a given event will continue to happen in the same probability regardless of any independent events. 

$$
P(A|B) = P(A)  \ forall "independent events A and B"
$$

> [!attention] Proof.
> $$
> P (A | B) = P(A inter B) / P(B)  \
> "For independent events A and B" \
> P(A inter B) = P(A) * P(B) \
>  "thus" \
> P (A | B) = (P(A) * P(B) ) / P(B)  \
> P (A | B) = P(A)   \
> $$

----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  