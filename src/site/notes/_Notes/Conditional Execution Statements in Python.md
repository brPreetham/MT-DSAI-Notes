---
{"dg-publish":true,"permalink":"/notes/conditional-execution-statements-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.393+05:30","updated":"2026-12-29T16:26:03.393+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["06.Flow Control"],"SubModule":["01.Conditional Execution"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Conditional Execution Statements","Conditional Flow","Conditional Execution"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Conditional Execution Statements
> Conditional control flow statement allow for a piece/block of code to be executed or skipped based on meeting a condition.


# Breakdown


``` mermaid
graph TD

A[Conditional Statements]
B[IF Statement]
C[IF ELSE Statement]
D[IF ELIF ELSE  Statement]

A --> B
A --> C
A --> D
```

## IF Statement.


> [!tldr] Syntax
> ```python
> if << condition >> :
> 	<< code >>     ## This block is only executed if the condition before is true.
> ```


## IF ELSE Statement

> [!tldr] Syntax
> ```python
> if << condition >> :
> 	<< code 1>>     ## This block is only executed if the condition before is true.
> else :
> 	<< code 2>>    ## This block of code is executed only if the condition before is false
> ```


## IF ELIF ELSE Statement

> [!tldr] Syntax
> ```python
>if << condition 1 >> :
> 	<< code 1>>     ## This block is only executed if the condition 1  is true.
>elif << condition 2>> :
> 	<<code 2>>     ## This block is only executed if the condition1 is False and condition 2 is true
>     :
>     :
 >elif << condition n>> :
> 	<<code n>>     ## This block is only executed if the condition n-1  is False and condition n is true
>else:
> 	<< code >>    ## This block of code is executed only if all the previous conditions are  false
> ```

# Case Studies

## Example : If 

```python
if 2 > 3 :
	print("2>3")

if 2 < 3 : print ( "2 < 3")  # Also a valid syntx
```

## Example : If else 

```python
if 2 > 3 :
	print("2>3")
else :
	print("2<3")
	
## Invalid syntax
## if False : print("false") else:  print("True")

```

## Example : If elif else ladder

```python
if 2 > 3 :
	print("2>3")
elif 3 > 4 :
	print("3>4")
elif 4 > 5 :
	print("4>5")
else :
	print("No Match")
```

# Diverse




---
# References
Derived From :: [[_Notes/Flow Control Statements in Python\|Flow Control Statements in Python]]
Related To :: [[_Notes/Looping constructs in Python\|Looping constructs in Python]]
Leads To :: 
Opposes :: 
