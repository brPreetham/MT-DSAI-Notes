---
{"dg-publish":true,"permalink":"/notes/correlation/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.417+05:30","updated":"2026-12-29T16:26:03.417+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["04.Measure of Association"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"]}}
---

# Abstract

> [!NOTE] Correlation
> is standardized/normalized form of [[_Notes/Covariance\|Covariance]]. And it take only values ranging from -1 to +1

> [!check] Formula
> $$
> "Corr"(X,Y) = "COV"(X,Y) / (sigma_X sigma_Y)    \ \ -1 <"Corr"(X,Y) < +1
> $$

# Breakdown


- Can indicate the relationship b/w [[Variables\|Variables]] as
	- Proportionality
		- Direct  (Positive values)
		- Inverse (Negative values) 
	- Strength of Association 
		- Weak Association  - Corr value is closer to 0
		- Strong Association  - Corr is closer to +/-1
		- No Association - Corr == 0
- It is a numerical form of [[_Notes/ScatterPlot\|ScatterPlot]]

# Case Studies

```python
import pandas as pd
attendance = pd.Series([100, 25,36,45, 82, 22])
marks = pd.Series([100, 30,25,60, 87, 30])
corr = attendance.corr(marks)
print(f"Correlation = {corr}")
```
Positive value above implies there is direct association between Attendance and mark. 
Corr closer to 1 indicate that it is  a strong correlation


# Diverse

Cov vs Corr
- Cov indicates if the two variables are associated positively or negatively but NOT how strongly or weakly
- Corr tells if the two variables are associated positively or negatively AND how strongly or weakly.


----
# References
Derived From ::    [[_Notes/Covariance\|Covariance]]   [[_Notes/Measure of Association\|Measure of Association]]  [[_Notes/Variance\|Variance]]  [[Variables\|Variables]]
Related To ::  [[_Notes/ScatterPlot\|ScatterPlot]]
Leads To ::  
Opposes ::  
