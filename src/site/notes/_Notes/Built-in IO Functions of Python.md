---
{"dg-publish":true,"permalink":"/notes/built-in-io-functions-of-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.323+05:30","updated":"2026-12-29T16:26:03.323+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["07.Functions"],"SubModule":["01.Builtin IO Functions"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Builtin IO Functions","IO Functions","InputOutput","Input","Print"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Built-in IO Functions of Python
> Python has built-in functions to manage basic user level  input output task.
> Input Function : input()
> Output Function: print()


# Breakdown

The input and print functions are part of "builtins" package  of python

## input Function

Basic output function in python. 


> [!Syntax] input Syntax
> ```
> var = input(prompt)
> ```
> **Parameters**
> **prompt**: Optional. Message to print.
> 
> **Returns** 
> User input in string format

## Print Function

Basic output function in python. 


> [!Syntax] Print Syntax
> ```
> print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)
> ```
> **Parameters**
> \***objects**: Takes 1 or more objects of any datatype. Python Type converts them to string.
> **sep**: Optional. print function prints this string after printing every object. Space by default
> **end**: Optional. String to print at the end of printing all objects. Newline by default.
> **file**: Optional. An object with a write() method (such as an open file) where the output is sent, defaulting to standard console output (sys.stdout).
> **flush**: Optional. True forces print immediately output buffer to object. Useful in file writing. False by default.

# Case Studies

### builtins package

```python
import builtins
builtins.print("hello")
```

## print function

```python
print("Hello", "World", sep="...", end="!!!")
print("Hello", "World2", sep="....", end="!!!\n")
print("Hello", "World3", sep=".....", end="!!!\n")
```

## input function

Do NOT try to execute the code. Input function is not supported in browser.
```python
a = input("Enter a number - a:") ### Results in an error here as jupyter frontend cannot accept inputs.
b = input("Enter another number - b:")
print("a + b", a+b)
print(type(a), type(b))
print("a + b", int(a)+int(b))
```

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
