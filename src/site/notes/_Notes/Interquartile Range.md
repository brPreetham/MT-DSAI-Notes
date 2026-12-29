---
{"dg-publish":true,"permalink":"/notes/interquartile-range/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.724+05:30","updated":"2026-12-29T16:26:03.724+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["01.Measures of Variability"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"]}}
---


> [!Definition]
> IQR - is the range within which 25% to 75% of the measured values lie. Range within which the middle 50% of data lies.

Quartile is 25% percent.

- Sort the data in ascending order
- Let Q1 = Value at 25% of the range, 
- Q2 =Value at 50% of the range
- Q3 =Value at 75% of the range
- Q4 =Value at 100% of the range

> [!Definition]
> IQR = Q3-Q1

Another way of looking at it - difference between median value of second half of the population and 1st half.

This kind of ignores the top 25% and bottom 25% of the data. Hence might miss out a lot of values.

![BoxPlot.png](/img/user/_Attachments/BoxPlot.png)

----
# References
Derived From :: [[_Notes/Measure of Variability\|Measure of Variability]]
Related To :: [[_Notes/Range\|Range]] [[_Notes/Deciles\|Deciles]]
Leads To ::
Opposes ::