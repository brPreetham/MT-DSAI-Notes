---
Semester:
  - Sem 1
Subject:
  - AMES
Session:
  - Session 01
Module:
  - 06.Descriptive Statistics
SubModule:
  - 00.Measure of Central Tendency
Status:
  - Done
DueDate:
tags:
  - "#MTech"
  - "#DSAI"
  - "#AMES"
---

# Abstract

> [!NOTE] _Mean_
> Mean = Sum of all data items / Number of samples
>
> $$
> "Sample mean" = accent(x,-) = (sum_(i=0)^n x_i)/n  \ \
> "Population mean" = mu = (sum_(i=0)^N X_i)/N
> $$

# Breakdown

> [!Important]
> Any non-number and missing values will hinder the mean calculations.

- Provides a fairly good estimate of average across the [[Population]]/[[Sample]]

- Can be skewed by an [[Outliers]]

# Case Studies

> [!Example]
>
> $$
> #import "@preview/statastic:1.0.0"
> #let dataset1=(1,2,3,4)
> #let dataset2=(1,2,3,50)
> #{
>    [
>    Mean #dataset1 =  #statastic.arrayAvg(dataset1)  Without Outlier\
>    Mean #dataset2 =  #statastic.arrayAvg(dataset2)   With outlier
>    ]
> }
> $$

# Diverse

## Trimmed Mean

> [!NOTE] Trimmed Mean
> Mean calculated by excluding the [[Outliers]]

## Mean & Numerical data

Mean is best central tendencies to apply to [[Quantitative data|Interval or Ratios]]

---

# References

Derived From :: [[Measure of Central Tendency]]
Related To :: [[Mode]] [[Median]] [[Population]] [[Sample]]
Leads To :: [[Standard Deviation]] [[Variance]] [[Outliers]]
Opposes ::

