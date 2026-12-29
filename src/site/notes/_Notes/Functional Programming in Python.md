---
{"dg-publish":true,"permalink":"/notes/functional-programming-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.669+05:30","updated":"2026-12-29T16:26:03.669+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["07.Functions"],"SubModule":["05.01 Programming Paradigms"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---

# Abstract

> [!ABST] Functional Programming 
> A declarative programming paradigm where software is built by pure function, avoiding shared mutable state and treating data immutable.


# Breakdown

Following are core principles followed in functional programming.
## Pure function
- Are deterministic - same input same output. 
- No side effect from execution - No modification of shared states or mutating input variable., operating on shared files.
## Immutability 
- Data cannot be changed after creation.
- Results are returned in brand new data structure instead of modifying input variables

## First class & Higher-order function
- Functions are treated like any other variable.
	- Assigned to variables. 
	- passed as arguments to other functions
	- returned as result.
## Function composition.
- Complex logic built by orchestrating small, single purpose function call
- O/p of a function becomes inputs for another.

## Declarative Iteration (Recursion & Transformation)
- Recursion and higher order tools/functions like map,filter and reduce is used.

## Pros. 
- Ease of testing and predictability.
- Concurrency safe
- Modular.

# Case Studies

```python
#### imperative approach - dictates logic and specifies the how part. 
numbers = [1,2,3,4]
results = [] # Mutable results. 
for n in numbers:
	if n% 2 == 0:
		results.append(n ** 2)

## Functional approach - higher order functions, no shared mutable data.
numbers2 = [1,2,3,4]
square = lambda x: x*x  ## Function are first class - like variables.
is_even = lambda x: x%2 == 0
result = list(map(square , filter(is_even, numbers2))) ## functions passed into function., Output of passed function beecomes inputs to map/filter. 
## Higher order fucntions like map / filter used. Output held in another data structure.
```


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
