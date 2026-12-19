---
Semester:
  - Sem 1
Subject:
  - PDS
Session:
  - Session 01
Module:
  - 03.Object Model & Memory
SubModule:
  - "03."
Status:
  - Done
DueDate:
tags:
  - "#MTech"
  - "#DSAI"
  - "#PDS"
jupyter:
  jupytext:
    cell_metadata_filter: -all
    formats: ipynb,md
    text_representation:
      extension: .md
      format_name: markdown
      format_version: '1.3'
      jupytext_version: 1.19.6
  kernelspec:
    display_name: Python 3 (ipykernel)
    language: python
    name: python3
---
# Abstract

> [!ABST] Variables as Reference 
> Python variables are references to the data object store somewhere in memory. The variable itself is NOT the container for the data.


# Breakdown

- Unlike C or C++ variables in Python are not treated as Storage Container but a reference to the object in memory which stores the actual data.
- This is like a pointer variable in C which contain address/reference to memory allocated for an object.
- Exactly like pointers in C multiple Variables can point to the same location in memory.
- When assigning a variable to another the reference is copied and not the data in the memory. 

## Memory Architecture : [[Objects in Python|Objects]] vs [[Variables in Python|Variables]]

- Heap Memory : Stores Actual Objects which contains the data 
- Stack Memory : All reference to data objects on heap is store in stack

# Case Studies

## id() function 
- id function gives the reference / address of the variable.
- Example indicates references work.
```python
a = "String 1"
b = "String 2"

print("id(a) = " , id(a))  ## id function reveals the id of the object referred to by the variable.
print("id(b) = " , id(b))

```

```python
a = [1,2,3]
b = a
print(a, b)
a[1] = 3
print(a, b)

```
# Diverse

## Variables Store Only reference to Data Objects in Memory

- Variables store reference/address of data object in memory.
- Variables are just labels associated with data objects
	- Can be overwritten with ref to other data objects.
- Storage allocation 
	- Variables - [[Stack Memory in Process|Stack]]
	- Data Objects - [[Heap Memory in Process|Heap]]

![[VariableStoresReference.excalidraw|700]]



---
# References
Derived From :: [[Python - Introduction]]
Related To :: [[Variables in Python]] [[Functions in Python]] [[Classes in Python]] [[Stack Memory in Process]]   [[Heap Memory in Process ]] 
Leads To :: [[Object Mutability]] [[ Garbage Collection in Python]]
Opposes :: 
