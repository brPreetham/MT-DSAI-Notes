---
{"dg-publish":true,"permalink":"/notes/generator-functions/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.683+05:30","updated":"2026-12-29T16:26:03.684+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["07.Functions"],"SubModule":["04.GeneratorFunctions"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---

# Abstract

> [!ABST] Generator Functions
> Functions which aid in the creation of lazy iterators that produce one item at a time on demand.
> The basic concept is the same as [[_Notes/Comprehension and Generator Expressions\|Comprehension and Generator Expressions]] but they can cater to a bit more complicated logic of generating stream values.


# Breakdown

## Core mechanics

- The generator function is the same as regular function but they use yield statement.
- The generator functions pauses execution upon hitting the yield statement. 
- The next call to the generator function continues execution from previous resting/pausing point
- In effect instead of computing all possible values at once and storing them in memory - only logic is stored and execution is managed to produce the next output on the next call.
- In effect outputs a lazy iterator that encodes the logic without store the outputs in memorty
- We can use the 'return' value in the generator function but the execution of the functions terminates at return and further calls to generator yields nothings.
- Next Function:
	- next() function is used to draw the successive yields from the generator functions. 
	- next() throws a stopIteration exception that must be caught.
	- next(genFuncObj, "Return value if end") - Calling the generator function after exhausting the yield returns 2nd parameter mentioned instead of stopIteration exception.

> [!NOTE] Syntax and Semantics
> ```
> def generatorFunction( p1, p2,...)
> 	< generation logic 1>
> 	yield value1
> 	.
> 	.
> 	< generation logic block n>
> 	yield valuen
> 
> gnObj = generatorFunction(...)
> next(gnObj)  ## outputs value1
> next(gnObj)  ## outputs value2
> ..
> ```

# Case Studies

```python
def genFibbonacci(limit=2**10,seed1=0, seed2=1):
	num1 = seed1
	num2 = seed2
	num3 = num1 + num2
	yield num1
	yield num2
	while num3 < limit:
		yield num3
		num1 = num2
		num2 = num3 
		num3 = num1 + num2

fib1 = genFibbonacci(10)
for f in fib1:
	print(f)
fib2 = genFibbonacci(20)
print(list(fib2))
fib3 = genFibbonacci(3)
print("Using next with second paramtere")
print(next(fib3,"Series Ended"))
print(next(fib3,"Series Ended"))
print(next(fib3,"Series Ended"))
print(next(fib3,"Series Ended"))
print(next(fib3,"Series Ended"))
```

> [!output|success]+ Output · Python · 5 ms · Dec 10, 4:30 PM
>
>     0
>     1
>     1
>     2
>     3
>     5
>     8
>     [0, 1, 1, 2, 3, 5, 8, 13]
>     0
>     1
>     1
>     2
>     Series Ended


# Diverse

Note: [[_Notes/Range\|Range]] is an inbuilt generator function.
 

---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
