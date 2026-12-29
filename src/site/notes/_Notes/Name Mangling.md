---
{"dg-publish":true,"permalink":"/notes/name-mangling/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.822+05:30","updated":"2026-12-29T16:26:03.824+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["01.Fundamentals"],"SubModule":["03.Lexical Elements"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Name Mangling
> is a mechanism in python that automatically rewrites name of an [[_Notes/Identifiers in Python\|Identifier]] inside a class to prevent possible naming conflicts during inheritance. 
> 
> I.e Parent and Subclasses sharing the same method/attribute name.


# Breakdown

- When \_\_Var_method is encountered - python automatically prefixes it with its class name.
	- \_\_Var_method is changed to  \_ClassName\_\_Var\_method

# Case Studies

```python
```


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
