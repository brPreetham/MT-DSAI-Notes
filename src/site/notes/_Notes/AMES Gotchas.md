---
{"dg-publish":true,"permalink":"/notes/ames-gotchas/","tags":["#MTech","#DSAI","#AMES"],"dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 99"],"Module":["99.Misc"],"SubModule":null,"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Descriptive Analysis"]}}
---

# Abstract
---
# Breakdown
---
# Case Studies
---
# Diverse
- [[_Notes/Variance\|Bessel's Correction]] in calculation of sample variance
> $$ s^2 = (sum_(i=1)^n (x_i - accent(x,-))^2)/(n - 1)  \ \ "Note the (n-1) term in the denominator and NOT n."\  "This is called bessel's correction" \ \
 $$


- z-score vs z-statistic vs t-statistic
	- z-score - applicable to any population in general.
	- z-statistic - specific case of z-score applied to sample distribution of sample means
	- t-statistic - specific case of z-statistic  when $sigma$ is unknown and we use sample SD (s) instead
	- for n > 30  t ~= z
	$$
	("z-score") = z =((x - mu))/sigma   "   vs   " ("z-statistic") = z =((accent(x,-) - mu))/((sigma"/"sqrt(n)))  "   vs   " ("t-statistic") = t =((accent(x,-) - mu))/((s"/"sqrt(n))) 
	$$

----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  

----
# References
Derived From :: [[_Notes/Statistics\|Statistics]]
Related To :: 
Leads To :: [[_Notes/Measure of Central Tendency\|Measure of Central Tendency]] [[_Notes/Measure of Variability\|Measure of Variability]]  [[_Notes/Measure of Data Distribution\|Measure of Data Distribution]]
Opposes :: [[_Notes/Inferential Statistics\|Inferential Statistics]]