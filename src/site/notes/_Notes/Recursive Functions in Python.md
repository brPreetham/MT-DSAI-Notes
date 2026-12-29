---
{"dg-publish":true,"permalink":"/notes/recursive-functions-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.033+05:30","updated":"2026-12-29T16:26:04.033+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 02"],"Module":["07.Functions"],"SubModule":["03.Recursive Functions"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Recursive Functions","Recursive"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Recursive Functions 
> A function that invokes itself until an exit criteria is met.
> The exit criteria is called the base case and recursive case is the repeating logic.
> 


# Breakdown

- It is common for recursive function to end up in infinite loops causing program to overrun memory and crash.
- Programmers needs to be careful in handling the exit critieria or the base case.

# Case Studies

```python
def factorial( n ):
	if n == 0 :  ## Base case
		return 1 
	return n * factorial(n-1) ## Recursive case

print(factorial(5))
```


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
