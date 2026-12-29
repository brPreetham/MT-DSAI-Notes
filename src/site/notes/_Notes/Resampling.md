---
{"dg-publish":true,"permalink":"/notes/resampling/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.036+05:30","updated":"2026-12-29T16:26:04.037+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["05.Sampling"],"SubModule":["03."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"]}}
---

Resampling creates new samples from picking a sub-set of items from already available sample.

Sub Techniques : 
Bootstrap resampling : From a given sample of size n, use [[_Notes/Simple Random Sampling\|Simple Random Sampling]] with replacement technique to pick out a new sample of size k (k<n)  from the original sample.

Jackknife resampling : From a given sample of size n, delete (n-k) items from the original sample to come up with the new sample of size k

----
# References
Derived From :: [[_Notes/Sampling Techniques\|Sampling Techniques]]
Related To ::
Leads To ::
Opposes ::