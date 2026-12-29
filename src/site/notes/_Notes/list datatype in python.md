---
{"dg-publish":true,"permalink":"/notes/list-datatype-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.752+05:30","updated":"2026-12-29T16:26:03.753+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["04.Data Types"],"SubModule":["02.Sequence Types"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["List datatype","List","list"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] List Datatype
> is an ordered, mutable, indexable collection of 0 or more data items. 
> can contain data items of multiple data types including non-primitive data types. 


# Breakdown

- Definition - [] is used to define the list. Individual list elements are given within [] as a common separated list during definition
- List is heterogenous collection - its individual data elements can be of non-similar data types.
- Ordered - Position of individual data items matter 
- Indexed - Individual data items are accessed via their index in the list.
	- index always starts from 0
- Iterable - can be iterated upon 
- More than one item can be accessed via [[_Notes/Slicing in Python\|Slicing]]
- Duplicates dataitems are allowed
- Mutability
	- Addition 
		- append() method - appends to the end of the lsit
			- list1.append(New_Item)
		- insert() method - inserts at a given index
			- list.insert(idx, new_item>)
		- extend() - appends given list to the end of the list
			- list.extend(new_list)
	- Modification
		- Via index
			- list1[idx] = ModifyingValue
	- Deletion 
		- removed(item) : removes the first occurence of the given item from the list
			- list1.remove(item)
		- pop(idx) : Removes the item at given idex
			- list1.pop(idx)
	- Sorting
		- sort() - sorts the list in place - asc by defalut.
			- list1.sort() -- if the list items are of compatible types for comparison
	- reversing
		- reverse() - reverses the list in place
			- list1.reverse()
	- clearing
		- clear() - clears the list of all elements. 
			- list1.clear()
- Other function.
	- sorted( list , reverse = True/False)  ## Library function (builtins ??)
	- list1.sort( reverse = True/False)   ## Buillt in functionl
	- concate -> list1 + list2
	- min(list)
	- max(list)

# Case Studies

## List operation

```python
list1 = ["String",[1,2,3], 10, False, None ] ## Can containts
print(list1)
print(list1[1])
list1[0] = "String Replaced"
list1.extend([1,2,3])
print(list1)
print(list1[2:4:1])
list1.remove([1,2,3])
print(list1)
list1.pop(1)
list1.reverse()
print(list1)
list1.clear()
print(list1)

```

## List copying

```python
list1 = [1,2,3,4,5]
list2 = list1
list1.append(6)  ## This will impact list2 as both are referring to the same object in memory
print(list2)  
print(list2 is list1) # Should print True
```

## Shallow copying using slicing [::] or list.copy()

```python
list1 = [1,2,3,4,5,[1,2,3]]
list2 = list1[::]  # can use list1.copy() to do the same
list2.append(7)
print(list1)
print(list2)
print(id(list1) , id(list2))

## HOwever, immutable elements of list will still point to the same memory object 
print(list1[5], list2[5])
print(id(list1[5]) , id(list2[5])) ## Still refer to the same object in memory. Hence modification in one will affect the other.
```

## Deep copying the list using copy

```python
import copy as cp
list1 = [[1,2,3],[4,5,6]]
list2 = cp.deepcopy(list1)
print(list1, list2)
print(list1 is list2) ## SHould be False
print(list1[0] is list2[0]) ## SHould be False as its a deepcopy
```


# Diverse

## Shallow copying of list
- list are mutable objects.
- assigning a list to another variable causes object reference to be copied - thus any modifications to the later variable will impact the original [[_Notes/list datatype in python#List copying\|#List copying]]
- To get over this problem we can use the slicing operator to create a fresh copy of the list  - [[_Notes/list datatype in python#Shallow copying using slicing [ \|#Shallow copying using slicing [ ]]]
## Deep copying using copy.deepcopy()
- Problem with above shallow copy is that the immutable list elements still point to the same memory as they are references in the list. 
- Thus modification to mutable element in a list will modify the same in another.
- Using copy module's deepcopy() to work around this 



---
# References
Derived From :: [[_Notes/Non-Primitive Datatypes in Python\|Non-Primitive Datatypes in Python]]
Related To :: 
Leads To :: 
Opposes :: 
