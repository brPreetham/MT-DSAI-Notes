---
{"dg-publish":true,"permalink":"/notes/exercise-ames-basic-probability-and-events/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.484+05:30","updated":"2026-12-29T16:26:03.484+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["07.Introduction to Probability"],"SubModule":["99.00 Exercises"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---


 Amazon analyzes 2,000 orders and finds that 1,700 were delivered on time. If one order is selected randomly, find the probability that it was delivered on time.-

> [!NOTE]
> P(DeliveryOnTime) =1700/2000 = 17/20 = 85%

Out of 1,500 Amazon orders, 180 were returned. Find the probability that a randomly selected order was returned and the probability that it was not returned.

> [!NOTE]
> P( Returned) 180/1500 = 18/150 = 12/100 = 12%
> P(not returned) = 1 – P(returned) = .88  or 88 %

Among 1,000 orders, 220 were delivered late, 140 were returned, and 70 were both late and returned. Find P(Late ∩ Returned).

> [!NOTE]
> P(L) = 220/1000 = .22 , P(R) = 140/100 = .14 ,P(L & R)  = 70/1000 = .07

Using the same data as Question 3, find P(Late ∪ Returned).

> [!NOTE]
>  Addition Rule of Probabilities  P(L U R) = P(L) + P( R ) -  P(L & R) =  .22 + .14 - .7 =.29

Out of 800 customers, 320 are Prime members, 200 purchased electronics, and 80 are both Prime members and purchased electronics. Find the probability that a randomly selected customer is both a Prime member and an electronics purchaser.

> [!NOTE]
> P(prime)  = 320/800 = .4 ,   P(elct) = 200/800 =.25,   P( Prime & Elct)  =80/800 = .10

For two events A and B, P(A)=0.40, P(B)=0.30, and P(A ∩ B)=0.12. Determine whether A and B are independent.

> [!NOTE]
> Multiplication rule of probability  P(L) * P( R) = P( L & R)  iff A and B are independent
> P(A & B) = P(A) * P(B) ->  .4 * .3 = .12 = P(B) -> Yes. 

For late delivery L and return R, P(L)=0.20, P(R)=0.10, and P(L ∩ R)=0.06. Determine whether the events are independent or dependent. Verify using an appropriate probability rule.

> [!NOTE]
> Multiplication rule of probability  P(L) * P( R) = P( L & R)  iff A and B are independent
> .2 * .1  != .06  A and B are not independent.

The probability that an Amazon customer purchases a recommended product is 0.75. Find the odds in favor of purchase and the odds against purchase.

> [!NOTE]
> Odds  = probability of event occurring : probability of event not occurring.
> Odds in favor of purchase of product  = p/(1-p) = .75/.25 = 3: 1 . 
> Odds against purchase of the product = (1-p) : p = 1:3

Among 250 late Amazon orders, 75 were returned. Find P(Returned | Late).

> [!NOTE]
> Formula  to calculate Cond probability 
>  P(Returned/Late) = P(R & L) / P(Late)
>  = number outcomes for L & R / No. of outcome for L 
>  = 75/250 = 3/10 = .3

Among 120 returned orders, 72 were delivered late. Find P(Late | Returned). Explain why P(Returned | Late) and P(Late | Returned) need not be equal.

> [!NOTE]
> P(L|R) =  P(L & R) /P( R) = 72/120 = .6
> From bayes theorem  P(L|R) =  P(L)/P( R)* P(R|L)   P(L/R) / P(R/L) = P(L)/P( R )  This implies that only in the specific case where P(L ) = P( R) will P(L|R)  = P(R|L)


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  