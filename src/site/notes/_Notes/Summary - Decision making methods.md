---
{"dg-publish":true,"permalink":"/notes/summary-decision-making-methods/","tags":["#MTech","#DSAI","#AMES"],"dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["09.Inferential Statistics"],"SubModule":null,"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Summary"]}}
---

# Abstract

| #     | Step                                                                                | Critical Value Method (`T0` vs `T*`)<br>(Test Statistic method)                          | p-Value Method (`p` vs $alpha$ )                                                                                 | C. I Method ( $mu_0$ vs `CI`)                                                                                                                                                      |
| :---- | :---------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1** | ** State<br>Hypotheses (`H`)**                                                      | State $H_0: mu = mu_0$<br>State $H_1: mu != mu_0$ (or `<`, `>`)                          | State $H_0: mu = mu_0$<br>State $H_1: mu != mu_0$ (or `<`, `>`)                                                  | State $H_0: mu = mu_0$<br>State $H_1: mu != mu_0$ *(two-tailed)*                                                                                                                   |
| **2** | **Choose <br>Distribution<br>(`T`)**                                                | Choose **z** ($sigma$ known) <br>        or<br>**t** ($s$ known, $d f = n - 1$)          | Choose **z** ($sigma$ known) <br>        or<br>**t** ($s$ known, $d f = n - 1$)                                  | Choose **z** ($sigma$ known) <br>        or<br>**t** ($s$ known, $d f = n - 1$))                                                                                                   |
| **3** | **Core <br>Calculation**                                                            | **Compute Test Statistic ($T_0$):**<br>$$T_0 = (accent(x,-) - mu_0) / "SE"$$             | **Compute Test Statistic ($T_0$):**<br>$$T_0 = (accent(x,-) - mu_0) / "SE"$$                                     | **Lookup Critical Value ($T^*$):**<br>$$T^* = T(alpha/2)$$from z/t-table<br>**Note**: For t*  lookup $alpha$ not $alpha/2$. <br>But we look up in 2-tailed t-table <br>with df=n-1 |
| *4**  | **Benchmark /<br>Interval**                                                         | **Lookup Critical Value ($T^*$):**<br>• 1-tailed: $T(alpha)$<br>• 2-tailed: $T(alpha/2)$ | **Calculate p-Value (`p`):**<br>• 1-tailed: $1 - P(T <= \|T_0\|)$<br>• 2-tailed: $2 times (1 - P(T <= \|T_0\|))$ | **Construct Interval (`CI`):**<br>$"ME" = T^* times "SE"$<br>$"CI" = accent(x,-) plus.minus "ME"$  ( for both 1 or 2 tailed)                                                       |
| **5** | **Decision Rule**<br>(**Reject $H_0$** if)<br>(Failed to Reject<br>$H_0$ otherwise) | <br>$$\|T_0\| >= T^*$$                                                                   | <br>$$p <= alpha$$                                                                                               | <br>$$mu_0 in.not "CI"$$                                                                                                                                                           |

**Note:** 
1. **Confidence Interval** skips T₀ and works directly with sample mean **x̄**.
2. Across all three methods, Standard Error is $"SE" = sigma "/" sqrt(n)$ for a z-test OR  $"SE" = s "/" sqrt(n)$ for a t-test.


---
# Breakdown


---
# Case Studies



---
# Diverse



----
# References
Derived From ::  [[_Notes/Hypothesis Testing - Decision Making Methods\|Decision making methods]]
Related To ::   [[_Notes/Probability value based decision making\|Probability value based decision making]]  [[_Notes/Confidence Interval based decision making\|Confidence Interval based decision making]] [[_Notes/Test Statistic based decision making\|Test Statistic based decision making]]
Leads To ::  
Opposes ::  