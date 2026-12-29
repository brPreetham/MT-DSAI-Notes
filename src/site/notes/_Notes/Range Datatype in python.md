---
{"dg-publish":true,"permalink":"/notes/range-datatype-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.025+05:30","updated":"2026-12-29T16:26:04.026+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["04.Data Types"],"SubModule":["02.Sequence Types"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Range Datatype"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Range Datatype 
>  represents an immutable sequence of number. This datatype is mostly used for looping. 


# Breakdown

- Definitions 
	- range(start,stop,step)
		- start (optional) - starting number in the series, default = 0
		- stop - ending number in the series.
		- steps (optional) - steps between two individual number in the series. default = 1
- Lazy evaluation
	- It is only expanded when needed
- Converting range to list. 
	- list1 = list(range(10))
- Indexable - Just like lists 

# Case Studies

```python
x = range ( 1, 10, 2)
print(x)  ## Lazy evaluation

## Indexing 
print(x[2])

for i in x :
	print(i)

x[2] = 10 ## Error: it is immutable.
```


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
