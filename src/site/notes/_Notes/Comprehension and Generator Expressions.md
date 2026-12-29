---
{"dg-publish":true,"permalink":"/notes/comprehension-and-generator-expressions/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.389+05:30","updated":"2026-12-29T16:26:03.390+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 02"],"Module":["06.Flow Control"],"SubModule":["04.01Comprehension"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Comprehension","Set Comprehension","Dictionary Comprehension","List Comprehension","Generators"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Comprehensions & Generators.
> are a concise, readable expressions for building a **new collection or stream of values** by transforming or filtering individual elements from an existing iterable.


# Breakdown

## Types of Comprehensions/Generators

|                          | Output                  | Syntax                                              | Comments                                                                                                                                                         |
| ------------------------ | ----------------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| List  comprehension      | List (Collection)       | ```[expr for item in iterable if condition]```      |                                                                                                                                                                  |
| Set  comprehension       | Set (Collection)        | ```{expr for item in iterable if condition]```      |                                                                                                                                                                  |
| Dictionary Comprehension | Dictionary (Collection) | ```{k:v for item in iterable if condition]```       |                                                                                                                                                                  |
| Generator                | Stream (Lazy Iterable)  | ```(expr for item in iterable if condition)```      | Generates a lazy iterable (like range) which evaluates<br>and produces next in the stream only                                                                   |
| Tuple Comprehension      | Tuple(Collection)       | ```tuple(expr for item in iterable if condition)``` | There is no support for tuple comprehension<br>This is not strictly tuple comprehension. <br>We are 'generating' a lazy iterable and converting<br>it to a tuple |

# Case Studies

```python
#### 1. Simple case
print(f"1.0 List comprehension: { [i*i for i in range(1,10) if i % 2 == 0] = }" ) ## List
print(f"1.1 Set comprehension: { {i*i for i in range(1,10) if i % 2 == 0} = }") ## set
print(f"1.2 Dictionary comprehension: { {i:i*i for i in range(1,10) if i % 2 == 0} = }" ) ## Dictionary
print(f"1.3 Generator:{   (i*i for i in range(1,10) if i % 2 == 0) =} ") ## Generator  -> Lazy iterable
print(f"1.4 Generatot -> Tuple:{ tuple( i*i for i in range(1,10) if i % 2 == 0) = }") ## Generator -> tuple
print()
#### 2. Nested iterations.
print(f"2.Nested iterations : { [(x,y) for x in [1,2]  for y in [4,5 ]] = }")
print()

#### 3. Parallel iterations using Zip
print(f"3. Parallel iterations using Zip :{ {(x,y) for x,y in zip([1,2],[4,5])} = }")
print()

#### 4. Extracting all numbers in a string
print(f"4. Extracting all numbers in a string : { [ x for x in "Helo 1234 python" if x.isdigit()] = }")
print()

#### 5. Nested conditions  - MOST IMPORTANT and UNIQUE ### 
#### Ternary operator in the expression 
colors = ["Red","Green","Orange","","Yellow", "Unknown Color"]
print("5.",[ "Rd" if clr == "Red" else "Gn" if clr == "Green" else "Og" if clr == "Orange" else "Ylw" if clr  == "Yellow" else "Blank" for clr in colors if len(clr) > 0 ])
```

> [!output|success]+ Output · Python · 9 ms · Dec 10, 3:37 PM
>
>     1.0 List comprehension:  [i*i for i in range(1,10) if i % 2 == 0] = [4, 16, 36, 64]
>     1.1 Set comprehension:  {i*i for i in range(1,10) if i % 2 == 0} = {16, 64, 4, 36}
>     1.2 Dictionary comprehension:  {i:i*i for i in range(1,10) if i % 2 == 0} = {2: 4, 4: 16, 6: 36, 8: 64}
>     1.3 Generator:   (i*i for i in range(1,10) if i % 2 == 0) =<​generator object <​genexpr> at 0x000001749B69E0C0> 
>     1.4 Generatot -> Tuple: tuple( i*i for i in range(1,10) if i % 2 == 0) = (4, 16, 36, 64)
>     
>     2.Nested iterations :  [(x,y) for x in [1,2]  for y in [4,5 ]] = [(1, 4), (1, 5), (2, 4), (2, 5)]
>     
>     3. Parallel iterations using Zip : {(x,y) for x,y in zip([1,2],[4,5])} = {(2, 5), (1, 4)}
>     
>     4. Extracting all numbers in a string :  [ x for x in "Helo 1234 python" if x.isdigit()] = ['1', '2', '3', '4']
>     
>     5. ['Rd', 'Gn', 'Og', 'Ylw', 'Blank']


# Diverse




---
# References
Derived From :: 
Related To :: [[]]
Leads To :: 
Opposes :: 
