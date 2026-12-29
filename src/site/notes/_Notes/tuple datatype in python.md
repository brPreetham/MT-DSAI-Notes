---
{"dg-publish":true,"permalink":"/notes/tuple-datatype-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.151+05:30","updated":"2026-12-29T16:26:04.152+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["04.Data Types"],"SubModule":["02.Sequence Types"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Tuple Datatype","tuple","Tuple"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Tuple Datatype 
> is a built-in ordered sequence of heterogenous items that is strictly immutable. 


# Breakdown

- Similar to list but is it immutable - no modifications allowed.
	- Accessing tuple faster than list
	- Is hashable as opposed to list as its immutable.
- Definition - use () to define a list.  with individual items separated by ,
- Indexing - tuple1[idx] can be used read data at a given idx
- Slicing - Similar to lists the data items of the tuple can be read using [[_Notes/Slicing in Python\|Slicing]] - using tupleName[start:end:step] syntax
- Duplicate values are allowed in the tuple
- May collect heterogeneous data items
- **All functions supported by list is supported except those which modify tuple - tuple is immuteable.**

# Case Studies

```python
tup1 = ("string", 1,2,3, [4,5,6], 190.6, 10+2j, "1", False, True)
print(tup1)
print(tup1[3])

## Creating tuple with single element. 
t = (1)
print(type(t))

t = (1,)
print(type(t))

```

###  unpacking Tuple (or any iterable)

```python
packed = (1,2,3,4)
up1,up2,up3,up4 = packed

print(up1,up2,up3)
print(packed)
up1,up2,up3 = packed ## results in error
```


# Diverse




---
# References
Derived From :: [[_Notes/Non-Primitive Datatypes in Python\|Non-Primitive Datatypes in Python]]
Related To :: 
Leads To :: 
Opposes :: 
