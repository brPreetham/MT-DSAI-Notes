---
{"dg-publish":true,"permalink":"/notes/garbage-collection-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.675+05:30","updated":"2026-12-29T16:26:03.675+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["03.Object Model & Memory"],"SubModule":["05."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Garbage Collection
>  Python automatically handles the garbage collection.
>  When there are are no more reference to an object the allocated memory is automatically deleted


# Breakdown

- Every object has a reference counter associated with it. 
- Every assignment of the object to a variable increments the reference counter.
- Every time the variable goes out of scope or reassigned with different object or deleted the reference counter of the original object is reduce. 
- Memory of the object is freed when the reference counter reaches 0.


# Case Studies

## Getting ref count of an object

```python
import sys
str1 = "This is a string"
str2 = str1
print ( sys.getrefcount(str2)) ## This will be more than 1 due to python internals.
str2 = "Str1232"
print ( sys.getrefcount(str2)) ## Reassignment should have decreased the ref count
```

# Diverse




---
# References
Derived From :: [[_Notes/Python Interpreter\|Python Interpreter]]
Related To :: 
Leads To :: [[_Notes/Namespace\|Namespace]]
Opposes :: 
