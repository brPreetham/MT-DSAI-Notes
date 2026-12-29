---
{"dg-publish":true,"permalink":"/notes/objects-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.874+05:30","updated":"2026-12-29T16:26:03.875+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["03.Object Model & Memory"],"SubModule":["01."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Object
> is an instance of a datatype (class) that bundles data/attributes and associated behaviors/methods/actions stored in process memory
> 
> "In Python everything is an Object"


# Breakdown
- [[_Notes/Classes in Python\|Class]]/[[Python datatypes\|Datatype]] is the blueprint for the object. 
- Object is an instance/tangible entity built from the blueprint


# Case Studies

## Classes and Objects

```python
class Dog:  ## Class definition
	## Constructor method
	def __init__(self, name, breed):
		self.name  = name  ## Attribute
		self.breed  = breed  ## Attribute
	
	## Method
	def bark(self):
		return f"{self.name} says woof!!"

dog1 = Dog("Doodle", "Pug") ## Object
dog2 = Dog("Rocky", "Labrador Retriever") ## Object

print(dog1.name) ## Accessing name attribute
print(dog2.bark()) ## Accessing methods
```

## Python datatypes are classes

```python
## Everything in python is a class
int1 = 1
str1 = "123"

print( type(int1))
print( type(str1))
```

# Diverse
[[_Notes/Object Mutability\|Object Mutability]]
- Mutable  - The object is said to be mutable if the object can be changes
- Immutable   - Objects cannot be changed


---
# References
Derived From :: [[Python Datatypes\|Python Datatypes]] [[_Notes/Classes in Python\|Classes in Python]]
Related To :: 
Leads To :: [[_Notes/Object Mutability\|Object Mutability]]
Opposes :: 
