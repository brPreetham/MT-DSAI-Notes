---
{"dg-publish":true,"permalink":"/notes/range-helper-function-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.022+05:30","updated":"2026-12-29T16:26:04.023+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["07.Functions"],"SubModule":["06.03 Functional Paradigm"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Range","Range helper function","Range iterator  helper"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Range - Helper Function 
> Range function outputs a [[_Notes/Range\|Range]] data type variable which the looping construct can then iterate over. 
> 

# Breakdown

This is the most used function in for loop

> [!tldr] Syntax
> range(start, stop, stepsize)
> 
> start =  starting index for the iterator, defaults to zero.
> end =  ending index for the iterator
> stepsize =  hops per step; defaults to 1



# Case Studies

## Example : range()

```python
for i in range(0,5,2):
	print(i)
```

## Example : range() with default values

```python
for i in range(5):
	print(i)
```

# Diverse




---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]  [[Iterators in Python\|Iterators in Python]]
Related To :: [[_Notes/zip & zip_longest helper functions of python\|Zip]]  [[_Notes/Enumerate helper function in Python\|Enumerate]]
Leads To :: 
Opposes :: 
