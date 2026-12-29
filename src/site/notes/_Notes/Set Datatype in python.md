---
{"dg-publish":true,"permalink":"/notes/set-datatype-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.065+05:30","updated":"2026-12-29T16:26:04.065+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["04.Data Types"],"SubModule":["02.Sequence Types"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Set Datatype","Sets","Set","set"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Set Datatype 
> Builtin un-ordered, Mutable, indexable, heterogenous collection of unqiue elements

# Breakdown

- Definition using {}
	- set1  = {1,2,3...}
- Supports heterogeneous items.
- Unique - Duplicates values are note allowed. 
	- Adding a duplicated value does nothing. 
- Mutable - we can modify the set
	- index and Slicing- NOT allowed - unordered collection
	- Adding 
		- set1.add(new_element)
	- removing
		- set1.remove( elemetn_to_remove) - throws keyError if element to be remove is not present
	- discard
		- set1.remove( elemetn_to_remove) - no error is thrown if element is not found.
	- pop
		- set1.pop() - removes and returns random element.
- Mathematical / Set Operation.
	- Intersection
		- set1 & set2  
		- set1.intersection(set2) ## Doesn't modify set1
	- Union
		- set1 | set2   
		- set1.union(set2)  ## Doesnt modify set1
	- Difference
		- set1 - set2  # elements in 1 not in 2
		- set1.difference(set2) ## DOesnt modify set1
	- Symmetric Difference
		- set1 ^ set2 # Exclusive to either set i.e !(set1 | set2) - (set1  & set2)
		- set1.symmetric_difference(set2)  ## Doesn't modify set2
- Other fucntions
	- clear() - removes all elements
	- set1.issuperset(set2) - check if set1 is superset of set2
	- set1.issubset(set2) - check if set1 is subset of set2
	- set1.isdisjoint(set2) - check if set1 and set2 doesn't common elements



# Case Studies

## Unique collection & Unordered

```python
set1 = {1,1,6,2,3,5} ## Duplicate values are simply eliminated.
print(set1) ## unordered - Output order is not the same as the input order
```

## Set / indexing not supported.

```python
set1 = {1,1,6,2,3,5} ## Duplicate values are simply eliminated.

set1[2] = 10 ## cannot be indexed as its un ordered. 

```

## Adding / removing

```python
set1 = {1,1,6,2,3,5} ## Duplicate values are simply eliminated.

set1.add(10) ## Adds to the set
print(set1)

```

## Set operation

```python
set1 = {1,2,3,4,5,6}
set2 = {4,5,6,7,8,9}

print(set1 | set2)
print(set1 & set2)
print(set1 - set2)
print(set1 ^ set2)


set1.union(set2) ## Doesn't modify set1 
print(set1)

```

# Diverse




---
# References
Derived From :: [[_Notes/Non-Primitive Datatypes in Python\|Non-Primitive Datatypes in Python]]
Related To :: [[_Notes/Object Mutability\|Object Mutability]]
Leads To :: 
Opposes :: 
