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
  - "07"
Status:
  - Done
DueDate:
tags:
  - "#MTech"
  - "#DSAI"
  - "#AMES"
aliases:
  - Bayes Law
  - Bayes Rule
---
# Abstract

> [!NOTE] Bayes' Theorem
>  provides a way of determining the conditional probability of an event based on the prior knowledge of the event and new evidence/clue appearing in the system.

> [!important] Bayes' Theorem 
>  $$
>  "Posterior" = "Prior"/"New Evidence" * "Likelihood "
>  $$


> [!important] Bayes' Theorem (Mathematical Statement)
>  $$
> "Simplified version of Bayes Theorem" \  \
>  P(A|B) = (P(A) * P(B|A)) / P(B) \ \ 
>  "Extended version of Bayes Theorem" \  \
>  P(A_i|B) = (P(A_i) * P(B|A_i)) / (sum_(k=1) ^ n P(A_k) * P(B | A_k)) \ \ forall "Mutually exclusive" A_k 
>  $$


---
# Breakdown

## Intuition for Bayes' Theorem 

> [!NOTE] Central Idea
> Common events have different likelihoods of happening along side the contributing events.
> 
> The likelihood is in the ratio of the contributing events.
> The ration of  of each event happening along side the other is  the same as the ratios of their probabilities.

$$
"Which gives a different form of representing Bayes Rule" \ \
P(A|B)/P(B|A) = P(A)/P(B)
$$

## Prior, Likelihood, Evidence & Posterior

> [!NOTE]
> P-E-L-P
> Prior Probability : P(A) - Given event A happening on it own 
> Evidence : P(B) - Evidence that another event B happened.
> Likelihood : P(B|A) -  Likelihood of  B being caused by A
> Posterior Probability : P(A|B) - Probability that A is caused by B
> 
> Posterior = Prior * likelihood/evidence


---
# Case Studies

> [!example] Examples
> 40 % of all emails are spam
> 80 % of the spam email contain the word "Free"
> 10 % of the non-spam emails contain word "Free"
> Find probability that an email containing word "Free" being Spam
> 
> P(Spam) = .4
> P(Free|Spam) = .8
> P(NoSpam) = .6
> P(Free|NoSpam) = .1
> P(Spam|Free) = ??
> 
> P(Spam|Free) = P(Spam)/P(Free) * P(Free|Spam)
> P(Free) = P(NoSpam)* P(Free|NoSpam)  + P(Spam) * P(Free|Spam)
> P(Free) = .6*.1 + .4*.8 = .06 +.32 = .38
> 
> P(Spam|Free) = .4/.38*.9=.2/.14 = 2/14 =1/7

![[BayesTheoremVisual.excalidraw]]

> [!example] Example
> Factory with 3 production line. 
> Probability of producing defective items
> P(D|L1) = .3
> P(D|L2) = .4
> P(D|L3) = .3
> Probability of given item coming from each line.
> P(L1) = .3
> P(L2) = .2
> P(L3) = .5
> Prob that L1 produced the defect 
> P(L1|D) = P(L1)*P(D|L1) / (P(D))
> P(D) = (P(L1)*P(D|L1)  + P(L2)*P(D|L2) + P(L3)*P(D|L3))
> P(D) = .3 x .3 + .4 x .2 + .5 x.3
> P(D) = .09 + .08 + .15
> P(D) = .32
> 
> P(L1|D) = P(L1)*P(D|L1) / (P(D))
> P(L1|D) = .3x.3 / .32 = 9/32


---
# Diverse

## Derivation (Simplified Case)

> [!success] Bayes rule Derivation
> $$
> P(A|B) = P(A inter B) / P(B)"  ... by definition"  \ \
> P(A|B) = P(A inter B) / P(B) * P(A)/P(A)   \ \
> P(A|B) = P(A inter B) / P(A) * P(A)/P(B)   \ \
> P(A|B) =  P(A)/P(B) * P(B|A) \ \ 
> P(A|B) =  (P(A) * P(B|A))/P(B) \ \ 
> $$

## Derivation (Extended Version)

> [!success] Bayes rule Derivation
> $$
> P(A_i|B) =  (P(A_i) * P(B|A_i))/P(B)  " ...Simplified case"\ \ 
> "Using Total probability rule" \ \
> P(B)  = sum_(k=1) ^n P(A_k)*P(B|A_k) \ \
> "For mutually exclusive $A_k" 
> $$



----
# References
Derived From ::  [[Conditional Probability]] [[Probability of an event in Random Experiment|Probability]]
Related To ::  
Leads To ::  
Opposes ::  