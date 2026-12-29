---
{"dg-publish":true,"permalink":"/notes/hypothesis-testing/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.701+05:30","updated":"2026-12-29T16:26:03.701+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["11.Inferential Statistics - Hypothesis Testing Foundations"],"SubModule":["02."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Significance testing"]}}
---

# Abstract

> [!NOTE] Hypothesis Testing or Significance testing
> 
> A statistical method used to test a [[_Notes/Hypothesis (Inferential Statistics)\|Hypothesis]] (i.e claim or assumption) about a population using a sample data.
> 
> It is used to decide whether observations based on a sample set from the population provide enough evidence to support claim or if they occurred by chance.
>  


---
# Breakdown

## Core Idea

> [!NOTE] Background Concept Recap
> - Sampling distribution => distribution of all possible values of sample statistic(mean)
> - Confidence Interval => Gives a Range of Samples (i.e their statistic(mean)) that might contain actual population parameter(mean)
> - Significance Level => Probability of samples outside the CI might NOT contain actual population parameter(mean)
> - Confidence Level =>Probability of samples in CI  might contain actual the population parameter(mean)

Given
- Hypothesis - i.e. a claim about population parameter => Claimed population Parameter => Given Parameter
- Significance level (5% if not explicitly stated ) => Given confidence level for testing the claim 
- Single sample set or Sample statistic => Sample statistic (given or calculated)

Big Question
- Does the CI around the given Sample Statistic include the given value of Parameter ?

Answering the big Question
- Calculate the  CI around the sample statistic 
	- The sample  statistic always sits in the center of sampling distribution - Ideal case
	- CI will be symmetric on either side of statistic  (x+/- margin of error)
- Check whether the given/calculated  Parameter value lies in the CI

##  α -> Critical Region -> H0

- Significance level ($alpha$) determines the bounds for rejecting the claim (Opposite of confidence level)
	- This is called  Critical Region aka Rejection Region
	- Thus called because we reject/be critical of H0 in this region
- Significance level defines the area in which NULL hypothesis is rejected
	- Reject H0 iff sample statistic is in critical/rejection region.
- The term "Significance" is used because in this region the sample statistic is SIGNIFICANTLY different than Population Parameter.

![CriticalRegion.png\|400](/img/user/_Attachments/CriticalRegion.png)

## Types of tests

```mermaid
graph TD
A[Hypothesis Testing]
B[Two Tailed Test]
C[Left Tailed Test]
D[Right Tailed Test]

A --> B
A --> C
A --> D

class A,B,C,D internal-link;
```


---
# Case Studies

> [!example] Examples
> Contents


---
# Diverse




----
# References
Derived From ::  [[_Notes/Hypothesis (Inferential Statistics)\|Hypothesis]]
Related To ::
Leads To ::    [[_Notes/Left Tailed Test\|Left Tailed Test]]  [[_Notes/Right Tailed Test\|Right Tailed Test]]  [[_Notes/Two Tailed Test\|Two Tailed Test]]
Opposes ::  