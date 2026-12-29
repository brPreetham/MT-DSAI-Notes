---
{"dg-publish":true,"permalink":"/notes/loop-control-statements-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.759+05:30","updated":"2026-12-29T16:26:03.760+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["06.Flow Control"],"SubModule":["03.Looping Control"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Loop Control Statements"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Loop Control Statements
> Special keywords/statements (**break**, **continue** & **pass**) which help alter the course of the normal loop execution. 
> These provide a fine tuned control of the loop from with in looped block

# Breakdown

## break

break statement instructs the interpreter to exit the loop. 

Exits the loop early.

## continue

continue statement instructs the interpreter to forgo rest of the code in the block and continue to the next iteration of the loop.

Skips the rest of current iteration.

## pass

pass does nothing. it is like a nop. serves as syntactic placeholder when a statement is expected by the interpreter.

## Loop else

else code block which follows a [[_Notes/Looping constructs in Python\|Looping statement]] the code in which are only executed if the loop finishes execution WITHOUT hitting the break statement.

# Case Studies

## break

```python
list1 = [10,20,30,40]
print("Entering th loop")
for item in list1:
	if item == 30 :
		break ## Skips items starting from 30
	print(item)
print("Exited the loop")
```

## continue

```python
list1 = [10,20,30,40]
print("Entering th loop")
for idx,item in enumerate(list1):
	if idx < 2 :
		continue ## Skips until 2nd idx
	print(item)
print("Exited the loop")
```

## pass

```python
list1 = [10,20,30,40]
print("Entering th loop")
for item in list1:
	if item == 30 :
		pass ## Skips items  30
	else :
		print(item)
print("Exited the loop")
```

## Loop else

```python
list1 = [10,20,22,24]
print("Entering th loop")
for item in list1:
	if item == 30 :
		break ## Skips items starting from 30
	print(item)
else: 
	print("Exited the loop as we did not find 30")
print("Exited the loop")
```
# Diverse




---
# References
Derived From :: [[_Notes/Looping constructs in Python\|Looping Construct]]  [[_Notes/Statements in Python\|Statements]]
Related To :: 
Leads To :: 
Opposes :: 
