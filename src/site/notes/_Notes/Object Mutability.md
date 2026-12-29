---
{"dg-publish":true,"permalink":"/notes/object-mutability/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.871+05:30","updated":"2026-12-29T16:26:03.872+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["03.Object Model & Memory"],"SubModule":["04."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Object Mutability
> Once created object might be or might not be modifiable. Modifiable objects are called mutable while non-modifiable objects are called immutable


# Breakdown

- Basic data types like int, float, str , tuples, bool, complex, frozensets, are immutable thus cannot be modified once created. 
- Lists, dictionary, sets are mutable datatypes. 

# Case Studies
## Immutable Datatype

```python
int1 = 1
print(id(int1))
int1 = int1 + 1
print(int1)
print(id(int1)) # This will have a separate object id 
 ## Python creates a new int obj to store the result of the computation as the int dataype is immutable

```

## Mutable  Datatype

```python
list1 =[1,2,3]
print(id(list1))
list1.append(4)
print(list1)
print(id(list1)) ## Eventhough we modified the list in the previous step its id doesn't change
```

## Creating a mutable class

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class ImmutablePoint:
	x:int
	y:int

pt1 = ImmutablePoint(10,20)
print(pt1.x)

pt1.x =90 ## Should result in an error : FrozenInstanceError

```

# Diverse

When defining a class the user/programmer can make the class/object immutable by 
- Overriding all the [[_Notes/Python Magic Methods\|dunder]] functions associated with modifying the data
- Use @dataclass(frozen=True) while creating a class


---
# References
Derived From :: [[_Notes/Objects in Python\|Objects in Python]] ,  [[_Notes/Classes in Python\|Classes in Python]]  
Related To :: 
Leads To :: 
Opposes :: 
