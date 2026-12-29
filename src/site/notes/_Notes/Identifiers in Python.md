---
{"dg-publish":true,"permalink":"/notes/identifiers-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.703+05:30","updated":"2026-12-29T16:26:03.705+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["01.Fundamentals"],"SubModule":["03.Lexical Elements"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Identifier"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Identifier
> User defined Name given to a programmatic element that can be used to identify the element through out the program.

# Overview

## Types of Identifiers in Python

- [[_Notes/Variables in Python\|Variables]]
- [[Constants in Python\|Constants]]???
- [[_Notes/Functions In Python\|Functions]]
- [[_Notes/Classes in Python\|Classes]]
- [[Modules and Pacakges in Python\|Modules and Packages]]

## Rules for naming an Identifier

Since the names are user given they are bound to the following rules of naming identifiers as expected by the Python

- Must start with Alphabet (A-Z,a-z) or an underscore (_)
- Must contain Alphanumeric character (A-Z,a-z) or an Underscore(_)
- Must NOT use any [[_Notes/Python keywords\|Python keywords]] to name an identifier
	- Ex: def, class, import, while, for etc.
- Names are case sensitive
	- Identifier1 and identifier1 represents two different program elements.
- Max number of chars in the name == unlimited. However, recommendation is to limit it < 79 chars -  Official Python Styleguide.

> [!warning] Identifiers beginning and ending with _
> Usage of variables starting and ending with "\_" is reserved by convention and not to be used in general programming
> 
> \_name => Private identifier for internal use. But nothing stops other programs from using it. It just a convention.
> \_\_name => Triggers python [[_Notes/Name Mangling\|Name Mangling]] behavior.
> \_\_name\_\_ => Special Built-in [[_Notes/Python Magic Methods\|Python Magic Methods]] used for core language features.
> 
# Syntax and Examples

```python
MyVar_1= "Identifier 1"
Myvar_1= "Identifier 2"
myvar_1= "Identifier 3"

## Case sensitivity in naming.
print(MyVar_1)
print(Myvar_1)
print(myvar_1)

### Invalid identifier naming
1Var =10

```

---

# References

Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To:: 
Leads To ::  [[_Notes/Variables in Python\|Variables in Python]]   [[_Notes/Classes in Python\|Classes in Python]]  [[Constants in Python\|Constants in Python]]  [[_Notes/Functions In Python\|Functions in Python]]
Opposes ::
