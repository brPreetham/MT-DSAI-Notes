---
{"dg-publish":true,"permalink":"/notes/variables-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.198+05:30","updated":"2026-12-29T16:26:04.199+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["03.Object Model & Memory"],"SubModule":["00."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Variables"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Variable
>  is a Named Reference or Label that points to an object stored in the program's memory.
>  

# Breakdown

## Creation
- [[Assignment Operator in Python\|Assignment operator]] '=' is used to define/create a variable
## Deletion
- [[Deletion Operator in Python\| del operator]] '=' is used to un-define / delete a variable
##  Scope & Accessibility
- check [[_Notes/Namespace\|Namespace]] for details of scope of variables/identifiers. 
- Can be deleted using the "del" [[Operator\|Operator]]
- NO block scope in Python.
	- Any variable create in any nested block remain accessible anywhere in the function ==> Local scope limited to function.
# Case Studies

## Creation / Deletion

```python
MyVar = 10 ## Define a variable using = operator
print(MyVar)  ## Valid usage of the variable
del MayVar  ## Delete operator - deletes the variables. Usage is not longer valide after this point
print(MyVar)  ## Will throw an name error
```

## Scope

```python
globalvar = "Global"
def func():
	global globalvar 	## Brings global var in scope
	if True :
		print(globalvar)
		outer_var = "Outer func" ## This var remains accesible outside this block as well.
	def nestedfunc():
		def deepnestedfunc():
			nonlocal outer_var ## This should bring the var from outer most nest in this scope.
			print(outer_var) 
			del outer_var
		deepnestedfunc()
		nonlocal outer_var
		print(outer_var) ## Will result in name error as the variable is deleted in the inner nest function
	nestedfunc()
func()
```


```python
x = "Level 0"
def printx(level, x) :
	print("Nesting level:", level," x =", x)

def function():
	x = "Level 1"
	def inner() :
		x = "Level 2"
		print(x)
		if True :
			x = "Level 3"  ## Since Python doesn't have declaration for creating variable. This assignment if writing to x that is already in local scope
			printx(3, x)
		printx(2,x) 
	inner()
	printx(1, x)
function()
printx(0,x)
```


```python
x = "Global"
def printx(x,leve):
	print(f"Level = {leve},  x = {x}")

def fun():
	printx(x,"local")  ## need to use nonlocal or global keyword to bring x from appropriate level into scope.
	x = "local"
	printx(x,"local-after creation")
	def nestedfn():
		printx(x,"enlosed")
		x = "local"
		printx(x,"local-after creation")

printx(x,"Global")
fun()

```

# Diverse

Python variables are references or labels associated with memory where an object is stored.
Refer [[_Notes/Variables as Reference - Python Internals\|Variables as Reference - Python Internals]] for details


---
# References
Derived From :: [[_Notes/Identifiers in Python\|Identifiers in Python]]
Related To:: 
Leads To :: [[_Notes/Variables as Reference - Python Internals\|Variables as Reference - Python Internals]]
Opposes ::
