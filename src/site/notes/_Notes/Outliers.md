---
{"dg-publish":true,"permalink":"/notes/outliers/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.899+05:30","updated":"2026-12-29T16:26:03.899+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["06.Distribution  Characteristics"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"]}}
---

 Data point that differs significantly from the other observations in a data set. 

Outlier will Skew  the statistics towards itself and thus introduce biases in calculations.

Ex: 
Salary  of individual 
A: 10, B: 12, C:11, D: 9, E:13, O:200
O is outlier here as it was outside range of all other members. Without it the mean  would around 12 but including outlier will show a wildly high mean.

Generally outliers are eliminated in statics calculations - Trimmed [[_Notes/Mean\|Mean]] is one such statistic.

Rule of thumb for identifying outliers. 

Rule : Any datapoints beyond  1.5 * [[_Notes/Interquartile Range\|Interquartile Range]]   can be considered as outliers. That is bound for non-outlier are defined by \[ Q1 - 1.5\*IQR   to Q3 + 1.5 \* IQR  ]

Ex: 
For the dataset 10, 12, 13, 14, 15, 16, 18, 40, find Q1, Q3, and IQR. Use the 1.5×IQR rule to determine whether 40 is a potential outlier.
Median = 14+15 / 2=  14.5
Q1 = 12+13/2 = 12.5
Q3 = 16+18 /2 = 17
IQR = Q3 -Q1= 17 – 12.5 = 5.5
Bound for Outliers  = \[ Q1 – 1.5 IQR to Q3 +1.5IQR ] = \[12.5 -8.25 to 17+8.25] = \[4.25 to 25.25]


----
# References
Derived From ::
Related To :: [[_Notes/Mean\|Mean]]  [[_Notes/Range\|Range]]
Leads To ::
Opposes ::