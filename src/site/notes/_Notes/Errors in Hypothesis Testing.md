---
{"dg-publish":true,"permalink":"/notes/errors-in-hypothesis-testing/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.477+05:30","updated":"2026-12-29T16:26:03.477+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 04"],"Module":["11.Inferential Statistics - Hypothesis Testing Foundations"],"SubModule":["10. "],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!NOTE] Errors in Hypothesis Testing
> There are two types of errors that one can make during the hypothesis testing.
> 1. **Type I**  : **Wrongly Rejecting** **H0** : Rejecting H0 while it should have been accepted 
> 2. **Type II** : **Wrongly Failing to Reject** **H0** : Failing to reject H0 while it should have been


---
# Breakdown

## Error in H0

| Decision $->$<br>Actual Situation $arrow.b$ | Reject H0                                        | Fail to Reject H0                                 |
| ------------------------------------------- | ------------------------------------------------ | ------------------------------------------------- |
| **H0 is True**                              | $crossmark.heavy$ Type I Error<br>False Positive | $checkmark.heavy$<br>True Negative                |
| **H0 is false**                             | $checkmark.heavy$<br>True Positive               | $crossmark.heavy$ Type II Error<br>False Negative |

## Probability of Type I error

- $alpha$  - significance level 
	- Probability of rejecting H0
	- Probability of Type I Error.
- Lower $alpha ==>$  lower Type I error
	- But Increases the chances of type II error.
	- More difficult to Reject False H0

## Probability of Type II Error

- $beta$   - Probability of wrongly failing to reject H0
- 1- $beta$ - **Power Of The Test** - Probability of correctly rejecting false H0
- Lower $beta$ (or higher power of test) => Lower Type II error.

## Controlling Errors.

- Type II errors - represents False Negative 
	- Ex: Missing to raise fire alarm when there is a fire.
	- More important to control than Type I
- But we cannot control both $alpha$ and $beta$ simultaneously
- Generally $alpha$ is fixed and $beta$ is controlled

---
# Case Studies

---

----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  