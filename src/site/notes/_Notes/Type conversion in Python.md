---
{"dg-publish":true,"permalink":"/notes/type-conversion-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.169+05:30","updated":"2026-12-29T16:26:04.170+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["04.Data Types"],"SubModule":["03.Dataype Operations"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Type Conversion","Type Casting"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Type Conversion Or Type Casting
> Is a process of explicitly converting one [[_Notes/Datatypes in Python\|Datatype]] into another.
> 


# Breakdown
## Implicit Type Conversion

- Interpreters automatically type converts the results from expression evaluation to accommodate the result. 
	- Automatic promotion
		-  10 + 6.5 --> This results in float result hence the int is automatically promoted to higher precision type (float) to perform the calculation in floating point.
	- Division Behavior
		- 9/2 -> Division will always be performed in FPV as the results will need to accommodate floating datatype.  Division will always be performed in FPV and the int operands will be bumped to float type before operation.

## Explicit Type Conversion
- Programmer can initiate type conversion by invoking the constructor of required type. 
- int() - Type convert to int, float() constructor converts to float and so on
- Constructor will throw ValueError when incompatible input is provided for type casting

# Case Studies

## Automatic promotion

```python
A = 10
B = 2.2
C = A + B
print(C, type(C))
```

## Division

```python
A =10
B  = 2
C = A/B

print(C, type(C))

```

## Explicit Conversion

```python
### Converting string to in
A = int("42")
print( A, type(A))

A = float("Hello World") ## leads to ValueError
```


## Bool conversion

```python
A = bool("") 
B = bool([])
C = bool(0)

print( A, B, C)

A = bool("random string") 
B = bool([0]) ## This converts to True although it has 0 value. but the list itself is non empty.
C = bool(200)
print( A, B, C)
```
## Error Cases

```python
A = int("20.2") ## Int needs int strings. This results to ValueError.
```
# Diverse

Key Consideration for type conversion.
-  Data loss / Precision loss - Convert higher precisions data to lower precision datatype can lead to loss of data or precision.
	- A = int(1.25) ## Loss of floating point precision
- Invalid  inputs to constructor results in ValueError (see example [[_Notes/Type conversion in Python#Explicit Conversion\|#Explicit Conversion]])
- Passing floating point strings will to int() will cause ValueError. See [[_Notes/Type conversion in Python#Error Cases\|#Error Cases]]
- Bool - Empty indicator  - None, 0, [], ""  will converts to False. And non empty values will convert to True. Refer : [[_Notes/Type conversion in Python#Bool conversion\|#Bool conversion]]


---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
