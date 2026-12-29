---
{"dg-publish":true,"permalink":"/notes/median/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.804+05:30","updated":"2026-12-29T16:26:03.805+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["00.Measure of Central Tendency"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!NOTE] Median
> Median is middle most dataset after organizing the data items in ascending order. 
> In case of two central value the average of the two values is the median


Population median = $eta$  or $mu_(1/2)$ or $accent(mu,~)$ or $theta$
Sample mean = $accent(x,~)$  or M / Med/ Mdn or Q2

# Breakdown

> [!NOTE] 
> Is NOT affected by extreme values or [[_Notes/Outliers\|Outliers]]
> 
> Good candidate to be used as replacement for NAN and missing values.

# Case Studies

> [!NOTE] Example
> $$
#import "@preview/statastic:1.0.0"
#let dataset1=( 4,5,1,2,3)
#let dataset2=(4,5,1,2,3,6)
#{
   [
   Median #dataset1 = #statastic.arrayMedian(dataset1) odd elements\
   Median #dataset2 = #statastic.arrayMedian(dataset2) Even eleemtns
   ]
}
$$


# Diverse

## Median and Ordinal Data

> [!NOTE]
> - Median is best central tendency for [[_Notes/Ordinal Variable\|Ordinal Data]]

## Conventions for Partitioning dataset into halves based on Median.

### Exclusive Median

> [!NOTE] Common exclusive-median convention
> Under the common exclusive-median convention, the overall median is not included in either halves.
> 
> In case of even number the division of data set is clean 50-50 . but for odd numbers this division is not clean and we have to exclude median from either halves.

### Inclusive Median

Median is included in either of the two halves of the data. Which half depends on the statistician

----
# References
Derived From ::[[_Notes/Measure of Central Tendency\|Measure of Central Tendency]]
Related To :: [[_Notes/Mean\|Mean]]  [[_Notes/Mode\|Mode]]
Leads To ::
Opposes ::

