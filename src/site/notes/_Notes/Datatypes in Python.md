---
{"dg-publish":true,"permalink":"/notes/datatypes-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.440+05:30","updated":"2026-12-29T16:26:03.440+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["04.Data Types"],"SubModule":["00."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}},"aliases":["Datatype and Data Structures","Datatypes","Python Datatypes"]}}
---

# Abstract

> [!ABST] Datatype
> is an attribute of the data which tells the interpreter/compiler how the programmer intends to use the data.


# Breakdown

Data types provide 3 primary functions
- Operational Control : Prevents invalid operations between incompatible formats
	- a = 5 + "Hello"
- Memory Management 
	- Storage need by the data
		- bool needs less data compared to int
- Context Interpretation
	- How to interpret the data 
		- Same bit sequence can represent either 65  or an character 'A'

# Case Studies



# Diverse

```mermaid
graph LR
A[Datatypes]

B[Primitive Datatypes in Python]
C[Non-Primitive Datatypes in Python]

D[int]
E[float]
F[complex]
G[bool]
H[NoneType]

I[str]
J[list]
K[tuple]
L[dict]
M[set]
N[range]

A --> B
A --> C

B --> D
B --> E
B --> F
B --> G
B --> H

C --> I
C --> J
C --> K
C --> L
C --> M
C --> N
    
class B,C internal-link;
```




---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: 
Leads To :: [[_Notes/Primitive Datatypes in Python\|Primitive Datatypes]]  [[_Notes/Non-Primitive Datatypes in Python\|Non-Primitive Datatypes in Python]]  
Opposes :: 
