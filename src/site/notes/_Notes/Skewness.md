---
{"dg-publish":true,"permalink":"/notes/skewness/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.070+05:30","updated":"2026-12-29T16:26:04.070+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["06.Distribution  Characteristics"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"]}}
---


> [!NOTE] Definition
> Skewness is a measure of asymmetry in the distribution of data around the central tendency

> [!tip]
> Skewness of a distribution is determined by how the datapoints are distributed around the [[_Notes/Mode\|Mode]] value.

![MeanMedianMode_Skew.png](/img/user/_Attachments/MeanMedianMode_Skew.png)


> [!info] Formula - Bowley's Coefficient of Skewness
> $$ S_b =(Q_3 - 2Q_2 + Q_1)/(Q_3-Q_1)$$
> Where $Q_x$ is the Quartiles.
> $$-1< S_b < 1$$


> [!info] Formula - Karl Pearson's Coefficient of Skewness
> $$ S_k = (3(mu - eta))/(sigma)$$
> where $eta$ is median, $mu$ is mean, $sigma$ is mean for the population
> $$-3< S_k < 3$$
> 

> [!NOTE] 
>
> $S_b > 0 $ Or  $ S_k > 0$  ==> Positively skewed
> $S_b < 0 $ Or  $ S_k < 0$  ==> Negatively skewed
> $S_b = 0 $ Or  $ S_k = 0$  ==> No Skew
> 
> Magnitude indicate higher degree of skewness.


# References
Derived From :: [[_Notes/Measure of Central Tendency\|Measure of Central Tendency]] [[_Notes/Measure of Distribution Shape\|Measure of Distribution Shape]]
Related To :: [[_Notes/Kurtosis\|Kurtosis]] [[_Notes/Mean\|Mean]] [[_Notes/Median\|Median]] [[_Notes/Mode\|Mode]]
Leads To ::
Opposes ::