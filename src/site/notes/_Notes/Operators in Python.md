---
{"dg-publish":true,"permalink":"/notes/operators-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.887+05:30","updated":"2026-12-29T16:26:03.888+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["05.Operators & Operations"],"SubModule":["00."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Operators"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Operator in Python
> An Operator is a symbol or a [[_Notes/Python keywords\|Keyword]] that tells the interpreter to perform specific operation on one or more values called the operands


# Breakdown

```mermaid
graph LR
    A[Operator]
    B["<a class='internal-link' href='#Assignment'>Assignment</a>"]
    D["<a class='internal-link' href='#Comparison or Relational'>Comparison/Relational</a>"]
    E["<a class='internal-link' href='#Logical'>Logical</a>"]
    F["<a class='internal-link' href='#Arithmetic'>Arithmetic</a>"]
    G["<a class='internal-link' href='#Membership'>Membership</a>"]
    H["<a class='internal-link' href='#Identity'>Identity</a>"]
    I["<a class='internal-link' href='#Bitwise'>Bitwise</a>"]
    J["<a class='internal-link' href='#Ternary Operator'>Ternary</a>"]

    A --> B
    A --> D
    A --> E
    A --> F
    A --> G
    A --> H
    A --> I
    A --> J
```

## Assignment

| Operator <br>Name   | Keyword /Symbol                                | # of <br>Operands | Example                                                                         | Description                                                                                      |
| ------------------- | ---------------------------------------------- | ----------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| Assignment operator | =                                              | 2                 | A =10<br>***A=B=10<br>A,B=10,20***                                              | Creates a new variable and assigns given value to it Or assigns given value to existing Variable |
| Shorthand  operator | +=<br>-=<br>\*=<br>\/=<br>\// =<br>\*\*=<br>%= | 2                 | A += 10<br>A -= 10<br>A *= 10<br>A /= 10<br>A //=10<br>A \*\*=10<br>A %= 10<br> | LHS variable = LHS Variable Op RHS Operand                                                       |


## Comparison or Relational

| Operator <br>Name                            | Keyword /Symbol                | # of <br>Operands | Example                                                | Description                                                                              |
| -------------------------------------------- | ------------------------------ | ----------------- | ------------------------------------------------------ | ---------------------------------------------------------------------------------------- |
| equal<br>Not equal<br>leq<br>geq<br>gt<br>lt | ==<br>!=<br><=<br>>=<br>><br>< | 2                 | a == b<br>a != b<br>a <= b<br>a >= b<br>a > b<br>a < b | Evaluates to True if both operands checks out w.r.t intended comparison. False otherwise |

## Logical

| Operator <br>Name         | Keyword /Symbol | # of <br>Operands | Example           | Description                                                                                                                                                        |
| ------------------------- | --------------- | ----------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| logical and<br>logical or | and<br>or       | 2                 | a and b<br>a or b | Uses boolean logic in case of boolean operands. For non boolean operands uses Short circuit evaluation. See [[_Notes/Operators in Python#Case Studies\|Operators in Python#Case Studies#Logical Operators]] |
| logical not               | not             | 1                 | not a             | Evaluate to false if a is non-zero/True. True other wise                                                                                                           |

## Arithmetic

| Operator <br>Name                                     | Keyword /Symbol  | # of <br>Operands | Example                          | Description                                                                   |
| ----------------------------------------------------- | ---------------- | ----------------- | -------------------------------- | ----------------------------------------------------------------------------- |
| Addition<br>subtraction<br>multiplication<br>division | +<br>-<br>*<br>/ | 2                 | a + b<br>a - b<br>a * b<br>a / b | Basic arithmetics.<br>In case of division quotient is a float value           |
| Floor division operator                               | //               | 2                 | a//b                             | Division always results in integer quotient - value is floored                |
| modulus operator                                      | %                | 2                 | a % b<br>3.4 %1.3  => .1         | Evaluates to the reminder from a // b<br>Note : it can work with float values |
| exponential operator                                  | **               | 2                 | a ** b                           | $a^b$                                                                         |

## Membership

| Operator <br>Name | Keyword /Symbol | # of <br>Operands | Example                                | Description                                                     |
| ----------------- | --------------- | ----------------- | -------------------------------------- | --------------------------------------------------------------- |
| in                | in<br>not in    | 2                 | x in collection<br>x not in collection | Checks  whether a given value is in / not in a given collection |

## Identity

| Operator <br>Name | Keyword /Symbol | # of <br>Operands | Example    | Description                                                                                                                                                                       |
| ----------------- | --------------- | ----------------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| is                | is <br>         | 2                 | a is b     | Checks whether operand1 is  the same as operand2<br>Evaluates to True if both operands reference to the same object in memory<br>evaluates to (id(a) == id(b))                    |
| is not            | is not          | 2                 | a is not b | Checks whether operand1 is  not the same as operand2<br>Evaluates to True if both point operands does not reference to the same object in memory<br>evaluates to (id(a) != id(b)) |

## Bitwise

| Operator <br>Name | Keyword /Symbol | # of <br>Operands | Example | Description                                                                                |
| ----------------- | --------------- | ----------------- | ------- | ------------------------------------------------------------------------------------------ |
| Bitwise and       | &               | 2                 | a & b   | bitwise and                                                                                |
| bitwise or        | \|              | 2                 | a \| b  | bitwise or                                                                                 |
| exclusive or      | ^               | 2                 | a ^ b   | exclusive bitwise or                                                                       |
| bitwise not       | ~               | 1                 | ~a      | calculate 1's complement.<br>Flip individual bits and add 1 to LSB.<br>~(n) == - (n+1)<br> |
| Right shift       | >>              | 2                 | a >> n  | shifts bits towards LSB n times. Same effect as dividing a by 2 'n times                  |
| Left Shift        | <<              | 2                 | a << n  | Shifts bit towards MSB n times. <br>== a * $2^n$                                           |
## Ternary operator

this is similar to conditional operator in c. But the syntax is different .
This allows us to condense if else logic into single line. 
Used in
- comprehension
- lambda functions

> [!NOTE]Syntax
> ```python
> value_if_true if condition else values_if_false
> value_if_true if condition1 else (values_if_true if condition2 else value_if_false)
> value_if_true if condition1 else values_if_true if condition2 else value_if_false ### same as 2nd one
> ```

#  Case Studies

## Assignment 

Uncommon way to use =

```python
a = b = c = 10
print(a,b,c)
d,e,f = 11,12,13
print(d,e,f)
```

## Arithmetic Operator 
### String

```python
str1 = Concat
str2 = "nate"
print(str1 + str2) ## String addition -> Concatenation
print(3*str1) ## String mutliplication -> Repeatition
print(str1 - str2) ## Error : Unsupported Operand : Subtration doesnt make sense fo string.
print(str1 - str2) ## Error : Unsupported Operand : Multiplying two strings doesn't make sense
```

### Floor Division

```python
Cost = 250
item = 22
print(Cost/item)
print(Cost//item)

```

### Reminder operator used with float

```python
print(3.4 % 1.1) # should print .1 or value very close to it.
print(25.8 % 4.2) # should print .6 or a value very close to it.

```
### Exponential operator

```python
x = 10
y = 3
print(x ** y)
```

## Relational Operators

### Cascading 

```python
print( 2 > 3 > 4)  ### cascading of operations.
print( 2 > 5 < 4)  ### cascading of operations.
print( 5 == 5 == 5 )  ### equivalent to 5 == 5 and 5 == 5
```

### With strings. 

```python
print( "aaa" > "bbb")
print( "A" > "a")
print( "aaaa" > "aaa")
```

## Logical Operators

### Boolean Values

```python
a = True
b = False
print( a and b)
print( a or b)
```

### Non boolean values

```python
a = 0 
b = 4
print (a and b) ## Short Circuit - Return first 0/false value encountered or the last nonzero value
print (a or b) ## Short circuit - returns first non-zero /false value encountered or the last zero/false value.

print(not a)
print(not b)
```

## Bitwise 

```python
a=10
b=12
print(a|b)
print(a&b)
print(a^b)
print(~a)
```

## Ternary operator example 

```python
print( "1" if False else "2" if False else "3" )
```
# Diverse

## Short circuit evaluation in logical operator.

### and 
 false and True  --> Operand1 is already false ; no need to eval operator 2
 true and false  --> Operand1 is true ; outcome depends on Operand2 
  
 Return first 0/false value encountered or the last nonzero value
### or
false or True -> operand1 is false. outcome depends on operand2 
True or false -> operand1 is True. No need to eval operand2

returns first non-zero /false value encountered or the last zero/false value

---
# References
Derived From :: [[_Notes/Python keywords\|Python keywords]]  [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: 
Leads To :: 
Opposes :: 
