---
{"dg-publish":true,"permalink":"/notes/variance/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.206+05:30","updated":"2026-12-29T16:26:04.206+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["01.Measures of Variability"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"]}}
---

# Abstract

> [!NOTE] Definition
> Arithmetic mean of squared distances of individual data items from the mean value.


> [!Formula]
> For [[_Notes/Sample\|Sample]]
> $$ s^2 = (sum_(i=1)^n (x_i - accent(x,-))^2)/(n - 1)  \ \ "Note the (n-1) term in the denominator and NOT n."\  "This is called bessel's correction" \ \
> $$
> For [[_Notes/Population\|Population]]
> $$ sigma^2 = (sum_(i=1)^N (X_i - mu)^2)/N $$


Note that the weightage for extreme values is more as the distance is squared. So more extreme a data point is the more it's influence over variance.

> [!Example] 
> $$
#import "@preview/statastic:1.0.0"
#let dataset1=(1,2,3,4)
#let dataset2=(1,5,3,50)
#{
   [
   Variance #dataset1 =  #statastic.arrayVar(dataset1) \
   Variance #dataset2 =  #statastic.arrayVar(dataset2)  
   ]
}
$$

Since it is a squared value the units are also square and intuitive interpretation is difficult.


# Bessel's correction

As show about the sample variance obtain by dividing squared sum of difference from mean by (n-1) and not n.  

Samples misses out the extreme  values at the ends of the population.  And thus sample misses out on the extreme variation produced by the squaring difference of extreme values at the end. To  correct for this we consider n -1 instead of n.

---

# References
Derived From ::  [[_Notes/Measure of Variability\|Measure of Variability]]
Related To :: 
Leads To :: [[_Notes/Standard Deviation\|Standard Deviation]]
Opposes ::