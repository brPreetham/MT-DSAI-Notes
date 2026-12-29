---
{"dg-publish":true,"permalink":"/notes/mean/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.784+05:30","updated":"2026-12-29T16:26:03.785+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["00.Measure of Central Tendency"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"]}}
---

# Abstract

> [!NOTE] _Mean_
> Mean = Sum of all data items / Number of samples
> 
> $$ 
> "Sample mean" = accent(x,-) = (sum_(i=0)^n x_i)/n  \ \
> "Population mean" = mu = (sum_(i=0)^N X_i)/N 
> $$ 
> 


# Breakdown

> [!Important]
> Any non-number and missing values will hinder the mean calculations.

- Provides a fairly good estimate of average  across the [[_Notes/Population\|Population]]/[[_Notes/Sample\|Sample]]

- Can be skewed by an [[_Notes/Outliers\|Outliers]] 

# Case Studies

> [!Example] 
> $$
#import "@preview/statastic:1.0.0"
#let dataset1=(1,2,3,4)
#let dataset2=(1,2,3,50)
#{
   [
   Mean #dataset1 =  #statastic.arrayAvg(dataset1)  Without Outlier\
   Mean #dataset2 =  #statastic.arrayAvg(dataset2)   With outlier
   ]
}
$$


# Diverse

## Trimmed Mean

> [!NOTE] Trimmed Mean
> Mean calculated by excluding the [[_Notes/Outliers\|Outliers]]

## Mean & Numerical data 

Mean is best central tendencies to apply to [[_Notes/Quantitative data\|Interval or Ratios]]


----
# References
Derived From :: [[_Notes/Measure of Central Tendency\|Measure of Central Tendency]]
Related To :: [[_Notes/Mode\|Mode]]  [[_Notes/Median\|Median]]  [[_Notes/Population\|Population]] [[_Notes/Sample\|Sample]]
Leads To :: [[_Notes/Standard Deviation\|Standard Deviation]]  [[_Notes/Variance\|Variance]] [[_Notes/Outliers\|Outliers]] 
Opposes ::