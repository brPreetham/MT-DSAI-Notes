---
{"dg-publish":true,"permalink":"/notes/functions-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.671+05:30","updated":"2026-12-29T16:26:03.672+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 02"],"Module":["07.Functions"],"SubModule":["00.Functions"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Functions"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Functions 
> Function is standalone block of code which takes 0 or more inputs processes the inputs and produces a defined output.
> These standalone code block can be invoked from with another piece of code to get the results.


# Breakdown



```mermaid
flowchart TD
A[Functions]
B[Builtin functions]
C[Packaged functions]
D[User defined functions]

A --> B
A --> C
A --> D
```
## Pros and Cons

- Makes code modular and easy to maintainable. 
- Improves readability.
- There run time overhead in managing the calls to the function.

## Types 
### Builtin functions. 

- Predefined in the Python interpreted
- Readily available for the user to use 
- No imports necessary to use the functions. 

### Packaged functions

- These come as a part of packages that are developed by other programmer. 
- The packages/libraries need to b downloaded (through pip) before usage. 
- Program needs to "import" the packages for the functions to be accessible with in the program the packages before the functions to be accessible from  with in the program

### User defined functions. 

- Functions are written by the program 

## Defining user defined function.

> [!important] Syntax
> ``` 
> def functionName ( Param1, param2, .. paramn) :
> 	CODE_BLOCK
> 	return value
> ```
> Parameters - Optional -  Input for the function
> return statment - Optional -  Used to pass back results 

-  Cannot use python keywords for as function name.. 
- "def" key word to be used to define the function.
-  Functions defined to take arguments/parameters are required to invoked with correct number of parameters. 

## Function argument. 

Following are the types of function argument. 
###  Required args 
- Args that MUST be passed when invoking the function.
- No passing args results in an Type error. 
- See example : [[_Notes/Functions In Python#Required argument\|#Required argument]]
###  Keyword args 
- When invoking function the parameter name can be explicitly mentioned and assigned a value. 
- Such as case there is no need to pass the args in the same order as the definition. 
- Example : [[_Notes/Functions In Python#Keyword Argument\|#Keyword Argument]]

###  Default args
- Argument can have a default value that can be assigned during the function definition.
- It is not necessary to pass parameters for such argument as default values is assumed.
- See Example : [[_Notes/Functions In Python#Default Arguments examples.\|#Default Arguments examples.]]
### Variable length args \*\*kwargs 
- Function can take variable length args .
- This is denoted by \*\*arg_name in the function definition. 
- Variable args is passed as a dictionary with key as parameter name that is passed and value as the assigned value to the parameter.
- Parameters must be Keyword arguments in this case unless the definition has positional arguments in which case the positional argument must be defined before the  variable length arguments.
- See Ex: [[_Notes/Functions In Python#Variable length args\|#Variable length args]]

## Positional args BEFORE keyword args - delimitation.

- \* is used to demarcate the arguments that can be passed positionally vs those that be passed by keword only.
- def func(arg1,arg2,arg3=10, * , kwarg1=10, kwarg2=11) --> \*  indicates kw only args.
- when calling functions we must provide all positional arguments first only upon exhausting positional args we start providing assigned kwargs.
# Case Studies

## Simple Function

```python
## 1. Function with Arguments
def sayHello( name):
	print("1. Hello ", name)
sayHello("Steve")

```

## Required argument

```python
## 2.Invoking without correct argument leads to errors
def sayHello( name):
	print("1. Hello ", name)
sayHello() ## leads to error - typeerror.
```

### Keyword Argument

```python
## 3. Invoking function with Named Parameters
def sayHello( First, Last):
	print(" Hello ", First, Last)

## Order of passing the arguments doesn't matter when they are invoked by name.
sayHello( First = "Steve", Last = "Thunder" ) 
sayHello( Last = "Wonder", First = "Stevie" ) 

```
### Default Arguments examples. 

```python
## 4. Default arguments
def sayHello( First = "Jesus", Last = "Christ"):
	print(" Hello ", First, Last)

## We may choose not to pass arguments that are assigned default value and the intrepreter just assumes default.
sayHello() 
sayHello( Last = "Wonder") 
sayHello( "Mary") ## In case of passing partially arguments the order of parameters will match the order of arg in definition

```

### Variable length args

```python
## 4. Var lenght args
def sayHello(**args):
	print( type(args) ) ## dictionary
	for k,v in args.items():
		print(k,"==", v)

sayHello( One = 1, Two = 2)
sayHello( One = 1, Two = 2 , Three = 3)
## sayHello( One = 1, Two = 2 , 3, 4) ## Results in an error as any non keyword positional parameter is not counted as variable arg.

```

# Diverse



---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
