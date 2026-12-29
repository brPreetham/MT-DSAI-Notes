---
{"dg-publish":true,"permalink":"/notes/exercise-ames-total-probability-and-bayes-theorem/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.505+05:30","updated":"2026-12-29T16:26:03.507+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["07.Introduction to Probability"],"SubModule":["99.01 Exercises"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---


 Suppose 20% of Amazon orders are delivered late. Of the late orders, 30% are returned, while 5% of orders that are not late are returned. Use the Total Probability Theorem to find the overall probability that an order is returned.

> [!NOTE]
> P(L)  = .2 , P(R|L) = .3 ,  P(R|~L) =.05
> P(~L) = 1-P(L)  = .8
> Total Probability theorem  P(R) = P(L) * P(R|L) + P(~L) *  P(R|L) 
> P(R ) = P(L)* P(R|L) + P(~L) * P(R|~L)  = .2 * .3 + .8 *. 05 = .06 + .04 = .1

Using the information in Question 11, if an order has been returned, find the probability that it was delivered late using Bayes' theorem.

> [!NOTE]
> Bayes Theorem  P(L|R) =  P(L)/P(R ) * P(R/L) = .2/.1  * .3 = .6

In a hypothetical glaucoma screening population, 2% of people have glaucoma. The test is positive for 90% of people who have glaucoma and for 5% of people who do not have glaucoma. Find the overall probability of a positive test.

> [!NOTE]
> P(G) = .02,  P(+|G) = .9, P(+|~G) = .05 
> P(~G) = 1- P(G)  = 1-.02 = .98
> Total probability rule = P(+) = P(G) * P(+|G) + P(~G)* P(+|~G) = .02*.9 + .98*.05 = .018 +  .049 = .067 

Using the information in Question 13, find the posterior probability that a person has glaucoma given that the screening result is positive. Interpret the prior and posterior probabilities.

> [!NOTE]
> Bayes Rule state : Posterior = Prior  * likelihood/ evidence
> Prior probability = Probability of having  glaucoma = P(G) = .02
> Evidence =  Probability of Testing Positive = P(+) = . 067
> Likelihood = Likelihood of testing positive  given that one has glaucoma = P(+|G) = .9
> Posterior Probability = Probability of having Glaucoma upon testing positive  = P(G|+) = ??
> Apply Bayes Rule : 
> Posterior = Prior  * likelihood/ evidence. 
> P(G|+)  = P(G)/P(+) * P(+|G)  = .2/.067 * .9 = .18/.067=  .2687

An Amazon fraud system reviews transactions from two channels. 60% of transactions are from the mobile app and 40% are from the website. The probability of a transaction being flagged is 3% for mobile transactions and 5% for website transactions. Find the overall probability that a transaction is flagged. Then find the probability that a flagged transaction came from the website.

> [!NOTE]
> P(M) = .6, P(W) = .4
> P(F|M) = .03 , P(F|W) = .05 
> P(F) is given by law of total probability  : P(F) = P(M)*P(F|M) + P(W)*P(F|W) = .6*.03 + .4*.05 =  .018 + .02=.038
> 
> Given a flagged transaction prob it comes from website = P (W|F) = P(W)/P(F) * P(F|W) = .4/.038 * .05 = .5263
> 

----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  