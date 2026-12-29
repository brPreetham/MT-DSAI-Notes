---
{"dg-publish":true,"permalink":"/notes/simple-random-sampling/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.067+05:30","updated":"2026-12-29T16:26:04.068+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["05.Sampling"],"SubModule":["01.Probabilistic Sampling"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"]}}
---

Sampling units are picked out at random from the population. 

Random number generator or drawing lot.

SRS Variations
- SRS with replacement
	- Replace the chosen sampling unit back into population; it has a non-zero probability of getting selected again. 
	- Python : random.choices() 
- SRS without replacement
	- Chosen sample doesn't go back into population; so it will never selected a second time.
	- Python : random.sample()

----
# References
Derived From :: [[_Notes/Probabilistic Sampling\|Probabilistic Sampling]]
Related To :: 
Leads To :: 
Opposes ::