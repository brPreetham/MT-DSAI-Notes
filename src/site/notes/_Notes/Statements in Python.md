---
{"dg-publish":true,"permalink":"/notes/statements-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.088+05:30","updated":"2026-12-29T16:26:04.088+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["02.Syntax & Structure"],"SubModule":["00."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Statements"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Statement
> is a complete instruction that tells the python interpreter to  perform an action. 
> 
> It's a command of sorts to the interpret. Python interpreter perform a specific action based on the statement


# Breakdown

- Statements are action and hence do NOT evaluate to  a specific value


# Case Studies

## Example : Statements

```python
print("Hello World")  ## Statement tell to output to console.
x=10 ## Assigment - Statement telling interpreter to  assign a vlaue to a variable. 
if x > 5 :  ## Control flow statement
	pass    ## Pass statemetn
```

## Example : Statement do NOT evaluate to a value

```python
print( print("Hello world") ) ## Inner print prints "Hello world" and evaluates to nothing and hence there is nothing for out print to print in the console and thus print() prints None in the console
```


# Diverse




---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: [[_Notes/Python Interpreter\|Python Interpreter]]
Leads To :: [[_Notes/NoneType datatype in python\|NoneType Datatype]]
Opposes :: 
