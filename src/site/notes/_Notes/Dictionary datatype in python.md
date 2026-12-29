---
{"dg-publish":true,"permalink":"/notes/dictionary-datatype-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.457+05:30","updated":"2026-12-29T16:26:03.458+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["04.Data Types"],"SubModule":["02.Sequence Types"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Dictionary DataType","Dictionary","dict","Dict"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Dictionary Datatype 
> is an ordered, mutable, indexable, collection of data which is stored as a key-value pairs.


# Breakdown

- Defined using {}
	- Individual data items are Key:Value pairs separated by comma
		- {Key1:value1, Key2: value2 }
	- Keys must be 
		- unique
		- immutable (strings, numbers, tuples) or hashable
		- Lists, Sets cannot be used as they are Mutable. 
	- Values can be of any datatype
- Creating 
	- {Key1: Value1, ... key:Valuen}
	- collections.defaultdict() - creates objects mimicking dictionary
		- dict1 =collection.defaultdict(int/float/str) - creates empty dictionary but when create an entry the value is inited to int -0 , float 0.0, string- "" values
	- .fromkeys( collectionofKeys, DefaultValForValues)
		- dict1.fromikeys(\[1,2,3,..], 0) - creates list with keys from list and default values as 0
- Accessing elements 
	- .get method by provided the key - returns value
		- dict1.get(key)
	- indexing using the key  gives the value
		- dict1\[1\]
	- .items() gives an list of (key,value) tuples which we can then iterate over.
	- .keys() gives an list of keys only which we can then iterate over.
	- .values() gives an list of values only which we can then iterate over.
- Adding/modifying elements
	- via index
		- dict1\[key\] = value
	- .update( new_dict ) - Add any new items and rewrite existing values from that of new_dict.
- Copying
	- .copy() makes a copy.
		- dict1.copy() 
- deleting elements 
	- del operator
		- del dict1\[key\]
	- .pop() method - removes the item corresponding to key
		- dict1.pop(key)
	- popitem() - removes the last inserted item
		- dict1.popitem()
	- clear() - clears the dictionary of all entries. 
		- dict1.clear()
# Case Studies

```python
dict1 = {
	"key1":"Key is a string",
	1:"Key is numeral",
	1.2:"Key is floating point numeral",
	(1,2,3):["Key", "is", "tuple"],
}
print(dict1)
print(dict1.get(1.2))
print(dict1.get((1,2,3)))
print(dict1[1])
dict1[4] = [4,5,6]
print(dict1)
del dict1["key1"]
print(dict1)
print(dict1.popitem())
print(dict1.pop(1.2))
```

> [!output|success]+ Output · Python · 642 ms · Dec 11, 8:52 AM
>
>     {'key1': 'Key is a string', 1: 'Key is numeral', 1.2: 'Key is floating point numeral', (1, 2, 3): ['Key', 'is', 'tuple']}
>     Key is floating point numeral
>     ['Key', 'is', 'tuple']
>     Key is numeral
>     {'key1': 'Key is a string', 1: 'Key is numeral', 1.2: 'Key is floating point numeral', (1, 2, 3): ['Key', 'is', 'tuple'], 4: [4, 5, 6]}
>     {1: 'Key is numeral', 1.2: 'Key is floating point numeral', (1, 2, 3): ['Key', 'is', 'tuple'], 4: [4, 5, 6]}
>     (4, [4, 5, 6])
>     Key is floating point numeral

## Creating dictionary dynamically

```python
sentence = "This is one, This is 2, and that is 3"
dict1 = {}
for word in sentence.split():
	if word not in dict1 :
		dict1[word] = 1
	else :
		dict1[word] += 1
print(dict1)
```

> [!output|success]+ Output · Python · 5 ms · Dec 11, 8:52 AM
>
>     {'This': 2, 'is': 3, 'one,': 1, '2,': 1, 'and': 1, 'that': 1, '3': 1}

## defaultdict and looping through dict

```python
from collections import defaultdict
sentence = "This is one, This is 2, and that is 3"
dict1 = defaultdict(int) ## This class of dictionary automatically inits the value of the item to int that is 0
for word in sentence.split():
#	if word not in dict1 :
#		dict1[word] = 1
#	else :
	dict1[word] += 1
print(dict1)

for key,value in dict1.items():
	print(key,value)

print(dict1.items())
```

> [!output|success]+ Output · Python · 4 ms · Dec 11, 8:52 AM
>
>     defaultdict(<​class 'int'>, {'This': 2, 'is': 3, 'one,': 1, '2,': 1, 'and': 1, 'that': 1, '3': 1})
>     This 2
>     is 3
>     one, 1
>     2, 1
>     and 1
>     that 1
>     3 1
>     dict_items([('This', 2), ('is', 3), ('one,', 1), ('2,', 1), ('and', 1), ('that', 1), ('3', 1)])

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
