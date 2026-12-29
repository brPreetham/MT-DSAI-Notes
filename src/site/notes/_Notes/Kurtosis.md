---
{"dg-publish":true,"permalink":"/notes/kurtosis/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.735+05:30","updated":"2026-12-29T16:26:03.736+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["06.Distribution  Characteristics"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!abstract] Definition
> Kurtosis is a measure of  tail heaviness of a distribution relative to the center tendency.
> Gives us an indication of how much of data points occur in the tail portion of the distribution. 

Indicates whether a distribution is likely to produce outliers.

# Classification of Kurtosis

![KurtosisTypes.png](/img/user/_Attachments/KurtosisTypes.png)


| Type         | Tail Thickness | K Value | Outliers<br>Probability | Comments                                                                                                                                                                      |
| ------------ | -------------- | ------- | ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Platykurtic  | Thin           | K < 3   | Low/<br>Infrequent      | Data is closely bunched together. Low peaks => Uniform distribution (Plateau)                                                                                                 |
| Mesokurtic   | Medium         | K = 3   | Medium                  | This is normal distribution basically                                                                                                                                         |
| Leoptokurtic | Heavy          | K > 3   | High /<br>Frequent      | High peaks . Thick tails => Relatively less data point around central tendency. Lot more data points further away. Hence, outlier prone distribution. => Laplace distribution |

# Calculating Kurtosis

> [!Note] Formula
> $$ K = (sum(X_i - mu)^4/ N)/sigma^4$$
> $X_i$ is Individual value
> $mu$ is mean
> $N$ is number of data points
> $sigma$ Standard deviation
>    $$ "Excess Kurtosis" = K - 3 $$


```python
from scipy.stats import kurtosis
import numpy as np 
data = [88, 85, 82, 97, 67, 77, 74, 86, 81, 95]

kur=kurtosis(data)
print(kur)

```

----
# References
Derived From ::  [[_Notes/Outliers\|Outliers]]
Related To ::  [[_Notes/Skewness\|Skewness]]
Leads To ::  [[Platykurtic\|Platykurtic]]  [[Mesokurtic\|Mesokurtic]] [[Leptokurtic\|Leptokurtic]]
Opposes ::  
