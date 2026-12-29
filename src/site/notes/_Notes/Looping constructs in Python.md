---
{"dg-publish":true,"permalink":"/notes/looping-constructs-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.764+05:30","updated":"2026-12-29T16:26:03.765+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["06.Flow Control"],"SubModule":["02.Looping Constructs"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Looping Construct","Loops","Looping statement"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Looping constructs
>  Looping constructs  allow for a piece/block of code to be executed repeated till an exit criteria is reached.


# Breakdown

```mermaid
graph TD

A[Looping constructs]
B[for Loop]
C[while Loop ]

A --> B
A --> C
```

## For loop

> [!tldr] Syntax
> ```python
> for variable in sequence:
> 	<< execute this block >>
> ```
>  For every pass variable assumes the value of the next element in the sequence.  The code block is repeatedly execute until there no more elements left in the sequence. Or code block explicitly decides to stop further repetition

## While loop

> [!tldr] Syntax
> ```python
> while << condition is met >> :
> 	<< Execute this block >>
> ```
> The code block is repeatedly execute until the condition being checked evaluates to True or the code block explicitly decides to stop further repetitions.

# Case Studies

## Example: For loop

```python
list1 = [1,2,3,4,5]
for items in list1 :
	print(items)
```

## Example: While loop

```python
list1 = [1,2,3,4,5]
idx = 0
while list1[idx] != 5 :
	print(list1[idx])
	idx += 1
```


# Diverse

## Iteration helper functions 

### Range

See [[_Notes/Range - Helper Function in Python\|range]]
### Enumerate

See [[_Notes/Enumerate helper function in Python\|Enumerate]]
### Zip

See [[_Notes/zip & zip_longest helper functions of python\|Zip]]



---
# References
Derived From :: [[_Notes/Flow Control Statements in Python\|Flow Control Statements in Python]] 
Related To :: [[Conditional Execution in Python\|Conditional Execution in Python]]
Leads To :: 
Opposes :: 
