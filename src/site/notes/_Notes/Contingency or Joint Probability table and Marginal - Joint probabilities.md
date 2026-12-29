---
{"dg-publish":true,"permalink":"/notes/contingency-or-joint-probability-table-and-marginal-joint-probabilities/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.405+05:30","updated":"2026-12-29T16:26:03.405+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["07.Introduction to Probability"],"SubModule":["05.01"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Contingency Table","Joint Probability Table","Marginal Probability","Joint Probability"]}}
---

# Abstract

> [!NOTE] Contingency Tables or Joint Probability Table
> A table which provides the frequency of outcomes corresponding to events/attributes in rows and columns. 
> It is also called joint probability table as each cell provides a number of joint outcomes for events in rows and columns.


---
# Breakdown

## Marginal Probability

> [!NOTE] Marginal Probabilities  (Probability of Margins)
> Probabilities that are calculated based on the numbers at the Margins of Contingency Table w.r.t total count is called Marginal Probabilities. 
> 
> $$ "Marginal Probability" = "Marginal Counts" / "Total Count" $$
> $$ "Marginal Probability" = P("Event") $$


## Joint Probability

> [!NOTE] Joint Probabilities (Probability of  Junctures/Joints)
> Probabilities that are calculated based on the numbers at "juncture" of two attributes (rows and cols) w.r.t the total count is called Joint Probabilities. And it indicates the probability of certain combination of the events happening. 
> 
> $$ "Joint Probability" = "Joint Counts" / "Total Count" $$
> $$ "Joint Probability" = P( A inter B) $$ 

## Conditional Probability

> [!NOTE] Conditional Probabilities
> Probabilities that are calculated based on the numbers at "juncture" of two attributes (rows and cols) w.r.t Counts at the Margins is called Conditional Probabilities. And it indicates the probability of certain event happening on the condition that certain other even that has happened before it.  
> 
> $$ "Conditional Probability" = "Joint Probability" / "Marginal Probability" $$ 
> $$ "Conditional Probability" = P("Joint Event"|"Marginal Event") = P( A inter B) /  P(B) $$


---
# Case Studies

## Contingency table

|              | Income < 20K | Income > 20K | Total |
| ------------ | ------------ | ------------ | ----- |
| Buyer of Car | 38           | 42           | 80    |
| Non Buyer    | 82           | 38           | 120   |
| Total        | 120          | 80           | 200   |

## Marginal Probability 

> [!example] Marginal Probability
> Probability (Family Owning Car ) = 80/200
> 
> The numbers are coming from the margins of the table. And hence Marginal Probability

## Joint Probability 

> [!example] Joint Probability
> Probability (Random Selected family has Income <20 K and Owns a car) = 38/200
> P(Owning Car & Income > 20K)
> 
> Numbers is coming from Juncture , denominator from the Total.  And hence Joint Probability

## Conditional Probability 

> [!example] Conditional Probability
> Probability (Family with income > 20K Owning Car ) = 42/80
> P(Owning Car | Income > 20K)
> 
> The numerator comes from Juncture and denominator comes from Margins.


---
# Diverse




----
# References
Derived From ::  [[_Notes/Probability of an event in Random Experiment\|Probability]]
Related To ::  [[_Notes/Conditional Probability\|Conditional Probability]] 
Leads To ::  
Opposes ::  