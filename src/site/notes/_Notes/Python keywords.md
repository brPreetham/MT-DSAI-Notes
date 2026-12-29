---
{"dg-publish":true,"permalink":"/notes/python-keywords/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.994+05:30","updated":"2026-12-29T16:26:03.996+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["01.Fundamentals"],"SubModule":["03.Lexical Elements"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Keywords"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Python keywords
> A keyword is a predefined and reserved word in Python that has a special meaning and functionality. 
> Keywords act as fundamental building blocks of Python's language syntax and structure.


# Breakdown

- Always available without importing and modules. 
- Case sensitive.
- Almost always is lower case except for - True, False, & None. 
- Cannot be used for naming or functions. Or may lead to a syntax error in the program.


# Case Studies

## Keywords listing

```python
import keyword
print("Here is a list of all Python keywords")
print(keyword.kwlist)
```


# Diverse

Keywords  and functional areas
-  **Control Flow**: *if, elif, else, for, while, break, continue, pass*
-  **Functions and Classes**: *def, return, class, lambda, yield*
-  **Logical and Boolean Values**: *True, False, None, and, or, not, in, is*
-  **Exception Handling**: *try, except, finally, raise, assert*
-  **Module Imports**: *import, from, as*
-  **Scope and memory**: *global, nonlocal, del* 
-  **Concurrency**: *global, nonlocal, async, await, with* 



---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: 
Leads To :: 
Opposes :: [[_Notes/Identifiers in Python\|Identifiers in Python]]
