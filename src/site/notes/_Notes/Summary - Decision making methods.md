---
{"dg-publish":true,"permalink":"/notes/summary-decision-making-methods/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.110+05:30","updated":"2026-12-29T16:26:04.111+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["11.Inferential Statistics - Hypothesis Testing Foundations"],"SubModule":["11. "],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Summary"]}}
---

# Abstract

| #     | Step                                                                                | Critical Value Method (`T0` vs `T*`)<br>(Test Statistic method)                         | p-Value Method (`p` vs $alpha$ )                                                                                 | C. I Method ( $mu_0$ vs `CI`)                                                                                 |
| :---- | :---------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------ |
| **1** | **State<br>Hypotheses (`H`)**                                                       | State $H_0: mu lt.eq.gt mu_0$<br>State $H_1: mu cancel(gt.eq.lt)mu_0$                   | State $H_0: mu lt.eq.gt mu_0$<br>State $H_1: mu cancel(gt.eq.lt)mu_0$                                            | State $H_0: mu lt.eq.gt mu_0$<br>State $H_1: mu cancel(gt.eq.lt)mu_0$                                         |
| **2** | **Choose <br>Distribution<br>(`T`)**                                                | Choose **z** ($sigma$ known) <br>        or<br>**t** ($s$ known, $d f = n - 1$)         | Choose **z** ($sigma$ known) <br>        or<br>**t** ($s$ known, $d f = n - 1$)                                  | Choose **z** ($sigma$ known) <br>        or<br>**t** ($s$ known, $d f = n - 1$))                              |
| **3** | **Core <br>Calculation**                                                            | **Compute Test Statistic ($T_0$):**<br>$$T_0 = (accent(x,-) - mu_0) / "SE"$$            | **Compute Test Statistic ($T_0$):**<br>$$T_0 = (accent(x,-) - mu_0) / "SE"$$                                     | **Lookup Critical Value ($T^*$):**<br>$$T^* = T(alpha/2) "  .. 2 tailed"\ T^* = T(alpha)  "   .. 1 tailed" $$ |
| **4** | **Benchmark /<br>Interval**                                                         | **Lookup Critical Value (`T*`):**<br>• 1-tailed: $T(alpha)$<br>• 2-tailed: $T(alpha/2)$ | **Calculate p-Value (`p`):**<br>• 1-tailed: $1 - P(T <= \|T_0\|)$<br>• 2-tailed: $2 times (1 - P(T <= \|T_0\|))$ | **Construct Interval (`CI`):**<br>$"ME" = T^* times "SE"$<br>$"CI" = accent(x,-) plus.minus "ME"$             |
| **5** | **Decision Rule**<br>(**Reject $H_0$** if)<br>(Failed to Reject<br>$H_0$ otherwise) | <br>$$\|T_0\| >= T^*$$                                                                  | <br>$$p <= alpha$$                                                                                               | <br>$$mu_0 in.not "CI"$$<br>                                                                                  |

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