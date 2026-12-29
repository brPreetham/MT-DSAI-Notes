---
{"dg-publish":true,"permalink":"/notes/classes-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.350+05:30","updated":"2026-12-29T16:26:03.351+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["12. Object Oriented Programming"],"SubModule":["00."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Classes in Python
> Class is a blueprint or a template for creating a user defined [[Python datatypes \| Datatypes]]


# Breakdown

Classes are abstract, and the tangible instance of class is called an [[_Notes/Objects in Python\|Object]]


# Case Studies


<div class="transclusion internal-embed is-loaded"><a class="markdown-embed-link" href="/notes/objects-in-python/#case-studies" aria-label="Open link"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="svg-icon lucide-link"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"></path><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"></path></svg></a><div class="markdown-embed">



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


</div></div>

# Diverse




---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: 
Leads To ::  [[_Notes/Objects in Python\|Objects in Python]]
Opposes :: 
