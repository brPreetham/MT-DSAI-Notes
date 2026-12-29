---
{"dg-publish":true,"permalink":"/notes/covariance/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.422+05:30","updated":"2026-12-29T16:26:03.422+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["04.Measure of Association"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!NOTE] Covariance
> is a measure of joint variability of two [[_Notes/Variables in Statistics\|Variables]]
> is a measure of how two [[_Notes/Variables in Statistics\|Variables]] behave in relations to each other.

> [!check] Formula
> $$
> "COV"(X,Y) = (sum_"i=0"^N (X_i-accent(X,-))(Y_i-accent(Y,-))) / N    \ \ -oo <"COV"(X,Y) < +oo
> $$


# Breakdown

- Useful for checking the relationship between two variables. 
- Can indicate the relationship b/w [[Variables\|Variables]] as
	- Proportionality
		- Direct  (Positive values)
		- Inverse (Negative values) 
- Can NOT measure Strength of Association as it take infinite values

# Case Studies

```python
import pandas as pd
attendance = pd.Series([100, 25,36,45, 82, 22])
marks = pd.Series([100, 30,25,60, 87, 30])
cov = attendance.cov(marks)
print(f"Covariance = {cov}")
```
Positive value above implies there is direct association between Attendance and mark. Greater attendance generally implies greater marks.

# Diverse




----
# References
Derived From ::  [[_Notes/Measure of Association\|Measure of Association]]   [[_Notes/Variance\|Variance]]  [[Variables\|Variables]]
Related To ::  
Leads To ::   [[_Notes/Correlation\|Correlation]] 
Opposes ::  

