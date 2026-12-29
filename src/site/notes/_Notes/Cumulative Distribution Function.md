---
{"dg-publish":true,"permalink":"/notes/cumulative-distribution-function/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.432+05:30","updated":"2026-12-29T16:26:03.434+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["05."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["CDF"]}}
---

# Abstract

> [!NOTE] Cumulative Distribution Function
>  Mathematical function which provides the total accumulated probabilities of a RV X for all values less than or equal to given values x.

> [!Formula] Notation
> 
> $$
> F_X (x) = P(X lt.eq  x)
> $$

---
# Breakdown

CDF is applicable to both discrete and continuous distributions

![PDF_CDF.png](/img/user/_Attachments/PDF_CDF.png)
## Properties of CDF

### Bounded between 0 and 1

As CDF is accumulation of probabilities it ranges between 0 to 1

$$ 
 0 lt.eq  P(X <= x) lt.eq  1 "   ....  " forall x
$$
### Non Decreasing

$$ P(X lt.eq a) lt.eq  P(X lt.eq b)  "  ... " forall  a lt.eq b

$$

### Limits at infinity

$$ 
lim_(x->0) P(X lt.eq x) = 0   \ \
lim_(x-> infinity ) P(X lt.eq x) =   
$$

### Right Continuous

If graph has sudden vertical jumps (in case of discrete distribution) the value of the function at the jump is the always the top value not bottom value.

$$
lim_(t->x^+) F_X (x)
$$

## Cumulative probability in intervals using CDF

### Greater than a value

$$
P(X>a) = 1 - P(X lt.eq a )
$$


### Between two given values a and b

$$
P(a < X lt.eq b) = P( X lt.eq b) - P( X < a )
$$



---
# Case Studies

> [!example] Examples
> Contents


---
# Diverse




----
# References
Derived From ::  [[_Notes/Probability Distribution of a Random Variable\|Probability Distribution]]
Related To ::  [[_Notes/Discrete Probability Distribution\|PMF]] [[_Notes/Continuous Probability Distribution\|PDF]]
Leads To ::  
Opposes ::  