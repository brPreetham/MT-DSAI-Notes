---
{"dg-publish":true,"permalink":"/notes/enumerate-helper-function-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.474+05:30","updated":"2026-12-29T16:26:03.475+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["07.Functions"],"SubModule":["06.01 Functional Paradigm"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Enumerate Helper Functions","Enumerate"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Enumerate helper function 
> A built in python function that helps attach an index to individual items of an iterable data structure.
> 

# Breakdown


Enumerate takes a iterable data structure as input and returns iterable made of pairs of (index, item of input iterable).

> [!tldr] Syntaxt
> enumerate( iterable, start=1)
> 
> iterable : iterable data structure
> start : starting number to start enumeration, default to 1


In other words, enumerates takes an list and returns a numbered list. With numbers incremented for each successive list items starting from given starting point.

# Case Studies

```python
list1 = ["a","b","c"]
enum = enumerate(list1)
print(type(enum))
for i,item in enum :
	print(i,item)
```

# Diverse




---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: [[_Notes/Looping constructs in Python\|Looping Construct]]
Leads To :: 
Opposes :: 
