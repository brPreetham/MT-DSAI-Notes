---
{"dg-publish":true,"permalink":"/notes/namespace/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.826+05:30","updated":"2026-12-29T16:26:03.826+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["03.Object Model & Memory"],"SubModule":["06."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Namespaces
> Namespace is a system that python interpreter follows to keep tracks of names (identifiers) in the python program.
> Namespace provides python with a way to organize the identifiers defined at various scope in the program without any naming clashes/overwriting. 
> The concept of namespaces enable python programs and packages to have the same identifier names across different scope.
> In effect namespace is boundary/container and set of rules that govern the visibility and masking of identifier names across python program
> 



# Breakdown

## LEGB

![LEGB-Namespace-Scope.png\|300](/img/user/_Attachments/LEGB-Namespace-Scope.png)

Namespace define the scope of the variables or identifier accessibility across the program.
There are four namespaces available in python. 
When an identifier/name is referred; python searches the namespaces in LEGB order till it finds a match
1. Local - L
	- Names defined with in the function 
	- Not accessible outside the function 
	- A identifier name not found in this namespace is looked up in enclosing space
2. Enclosing - E
	- Names defined in a function that is enclosing the local function. 
	- Names/identifiers of enclosing function is still accessible in the enclosed scope
	- A identifier name not found in this namespace is looked up in global space
3. Global - G
	- Names defined at the top level of the program 
	- Accessible anywhere in the program
	- A identifier name not found in this name space is looked up in builtins space
4. Built-in - B
	- Names defined in the set of built-in modules/functions that come with python
	- Final stop for name/identifier look up 
	- If a identifier is not found in any scope it is considered from Built-in if available.
	- "builtins." can be prefixed to identifier to get explicit access to the built-in functions and variable. 

There is no block level namespace/scope in python

## global and nonlocal key words

- if we try to modify a value of the enclosing or global variable in a function - it results in a creation of local variable.
- global x  - can be used to make an explicit reference to the global x  which then be modified in local function
- nonlocal x  - can be used to make an explicit reference to the enclosing x  which then can be modified.
# Case Studies

## Scope of identifiers

```python
all = "global"
def enclosing():
	all  = "enclosing"
	print(f"from enclosing() { all = }")
	def enclosed1():
		# nonlocal all
		print(f"from enclosed1() { all = }")
	def enclosed2():
		all = "enclosed2"
		print(f"from enclosed2() { all = }")
	def enclosedGlobalAcces():
		# global all 
		x =10
		print(f"from enclosedGlobalAcces() { all = }")
		print(locals())
		print(globals())
	enclosed1()
	enclosed2()
	enclosedGlobalAcces()
enclosing()
del all
print(f"from main { print = }")
import builtins
print(f"from main via builtin { builtins.print = }")
```

> [!output|success]+ Output · Python · 9 ms · Dec 14, 8:44 AM
>
>     from enclosing()  all = 'enclosing'
>     from enclosed1()  all = 'enclosing'
>     from enclosed2()  all = 'enclosed2'
>     from enclosedGlobalAcces()  all = 'enclosing'
>     {'x': 10, 'all': 'enclosing'}
>     {'__name__': '__main__', '__builtins__': <​module 'builtins' (built-in)>, 'x': 10, 'localfn': <​function localfn at 0x000001402C652820>, 'enclosing': <​function enclosing at 0x000001402C6528D0>, 'builtins': <​module 'builtins' (built-in)>, 'all': 'global'}
>     from main  print = <​built-in function print>
>     from main via builtin  builtins.print = <​built-in function print>

## locals() and globals()

``` python
x =10
def localfn():
	a:10
	def enclosed():
		b =10
		print(locals())
		print(globals())
	enclosed()
	print()
	print(locals())
	print(globals())
localfn()
print()
print(locals())
print(globals())
```

> [!output|success]+ Output · Python · 3 ms · Dec 14, 8:40 AM
>
>     {'b': 10}
>     {'__name__': '__main__', '__builtins__': <​module 'builtins' (built-in)>, 'x': 10, 'localfn': <​function localfn at 0x000001402C652820>}
>     
>     {'enclosed': <​function localfn.<​locals>.enclosed at 0x000001402C6528D0>}
>     {'__name__': '__main__', '__builtins__': <​module 'builtins' (built-in)>, 'x': 10, 'localfn': <​function localfn at 0x000001402C652820>}
>     
>     {'__name__': '__main__', '__builtins__': <​module 'builtins' (built-in)>, 'x': 10, 'localfn': <​function localfn at 0x000001402C652820>}
>     {'__name__': '__main__', '__builtins__': <​module 'builtins' (built-in)>, 'x': 10, 'localfn': <​function localfn at 0x000001402C652820>}

# Diverse




---
# References
Derived From :: [[_Notes/Python Interpreter\|Python Interpreter]]  [[_Notes/Garbage Collection in Python\|Garbage Collection in Python]]
Related To :: 
Leads To :: 
Opposes :: 
