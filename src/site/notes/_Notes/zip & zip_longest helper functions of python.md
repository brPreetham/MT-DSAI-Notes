---
{"dg-publish":true,"permalink":"/notes/zip-and-zip-longest-helper-functions-of-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.217+05:30","updated":"2026-12-29T16:26:04.218+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["07.Functions"],"SubModule":["06.02 Functional Paradigm"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Zip","Zip Helper Function","Zip iterator helper"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] zip and zip_longest

This exactly like how a zipper matches corresponding teeth of zippers.
# Breakdown

> [!tdlr] Syntax
> zip(iter1, iter2, iter3..)   
> itertools.zip_longest(iter1, iter2, iter3..,fillvalue=none)   
> 
> iter1, iter2... : iterables 

-  While zip stops zipping at the shortest of all iterables zip_longest iterates through all iterables considering the given fill values for corresponding shorter iterable.s

# Case Studies

## zip and zip_longest

```python
names = ["John", "Jill", "James","Jack"]
ages = [12,14,15]
zippedIter = zip(names, ages)
print(zippedIter)
nameAges = list(zippedIter)
print(nameAges)

import itertools
zippedIter = itertools.zip_longest(names, ages)
nameAges = list(zippedIter)
print(nameAges)
```

> [!output|success]+ Output · Python · 7 ms · Dec 11, 7:01 AM
>
>     <​zip object at 0x00000155098F6300>
>     [('John', 12), ('Jill', 14), ('James', 15)]
>     [('John', 12), ('Jill', 14), ('James', 15), ('Jack', None)]

## common usage with for loop

```python
names = ["John", "Jill", "James"]
ages = [12,14,15]
for name,age in zip(names,ages):
	print(name, age)
```

> [!output|success]+ Output · Python · 3 ms · Dec 11, 7:01 AM
>
>     John 12
>     Jill 14
>     James 15

## unpacking

```python
names = ["John", "Jill", "James"]
ages = [12,14,15]
zipped = zip(names,ages)
n,a = zip(*zipped)
print(n,a)
```

> [!output|success]+ Output · Python · 3 ms · Dec 11, 7:03 AM
>
>     ('John', 'Jill', 'James') (12, 14, 15)

# Diverse

- zip( \*zipped_data)
	- Unpacking operator \* make the zip function reverse its function - it takes zipped data and unpacks it to separate iterables.
	- Returns tuples and NOT lists.


---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: [[_Notes/Looping constructs in Python\|Looping Construct]] [[_Notes/Enumerate helper function in Python\|Enumerate]] [[_Notes/Range - Helper Function in Python\|range]]
Leads To :: 
Opposes :: 
