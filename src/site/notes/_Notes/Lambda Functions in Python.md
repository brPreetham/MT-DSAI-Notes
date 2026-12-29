---
{"dg-publish":true,"permalink":"/notes/lambda-functions-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.738+05:30","updated":"2026-12-29T16:26:03.739+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 02"],"Module":["07.Functions"],"SubModule":["02.Lambda Functions"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Lambda Functions"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Lambda Functions 
> Unnamed function defined by keyword lambda, encodes tiny piece of logic as an expression and often passed as function objects to other functions. Lambda function implicitly return the value of the expression.


> [!NOTE] Syntax
> ```
> lamda arg1,arg2..argn: <<Expression>>
> ```
> The return value is the evaluated value of the Expression used.

# Breakdown

## Pros and cons.
- Single line logics instead of elaborate functions. 
- Harder to read.
- Not designed for doing substantial data processing.

# Case Studies

## Simple Lambda function

```python
fun = lambda x,y: x if x > y else y
fun(2,3)
```

##  Lambda with map

```python
### Transforming a list into list of squares
list(map(lambda x: x*x, [1,2]))## Map returns lazy iterable.
```

##  Lambda with filter

```python
### filtering a even numbers of the list
list(filter(lambda x: x %2 == 0, [1,2,3,4,5,6])) ## Map returns lazy iterable.
```
##  Lambda with reduce

```python
from functools import reduce
### Reduce list to the min
print(reduce(lambda x,y: x if x > y else y, [1,2,3,4,5,6]))
### Sum up from 100, with 3rd default value
reduce(lambda x,y: x + y, [1,2,3,4,5,6],100)
```
##  Lambda with accumulate

```python
from itertools import accumulate
### Sum up  from 100
list(accumulate([1,2,3,4,5,6], lambda x,y: x + y, initial=100))
```
# Diverse

## Map inbuilt function

- map is a builtin function of python. That transforms (or maps) one set of values to another set. 
- It take a transformation/mapping function and an iterable as argument and returns transformed lazy iterable as an output.

## Filter function

- builtin function 
- It takes lambda function as input  and a single iterable.
- It applies the lambda function to each item in the iterable and keeps only those items for which lambda returns true.
- Returns lazy iterable of filtered output
## Reduce function
- function from functools package
- Takes lambda and iterable as parameters. 
- it repeatedly applies applies lamda to each item in the list. By passing the output of previous run of lambda and next element from the iterable.
- The third arg of the function is optional and has value to initialize the reduction otherwise the first element in the list is considered  the initial value.
- Function produce only single non iterable output

## Accumulate  function
- function from itertools package
- work exactly like reduce but returns a list showing the accumulated value at each step


---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
