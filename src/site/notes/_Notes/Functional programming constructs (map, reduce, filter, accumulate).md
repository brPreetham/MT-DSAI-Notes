---
{"dg-publish":true,"permalink":"/notes/functional-programming-constructs-map-reduce-filter-accumulate/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.666+05:30","updated":"2026-12-29T16:26:03.666+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["07.Functions"],"SubModule":["05.02 Functional Programming Constructs"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Functional Programming","Functional Programming Constructs","map function","map","reduce function","reduce","filter function","filter","accumulate","accumulate function"]}}
---


# Abstract

> [!ABST] Functional programming constructs
> Python offers various higher order functions which can be used for functional programming.
> 4 main higher order functions or functional programming constructs.
>
> 1. map
> 2. filter
> 3. reduce
> 4. accumulate

# Breakdown

## Core logic

|                | map                                                                                       | function (lambda)      | Vec(x1,x2...xn) -> ?                                           | Module    |
| -------------- | ----------------------------------------------------------------------------------------- | ---------------------- | -------------------------------------------------------------- | --------- |
| **map**        | Transforms every element <br>of iterable using a <br>mapping logic                        | g(x) = gx              | Vec(gx1,gx2...gxn)                                             | built-in  |
| **filter**     | Eliminates element out <br>of iterable using <br>elimination logic                        | g(x) $in$ {True,False} | Vec(xi \| g(xi) = True)                                        | built-in  |
| **reduce**     | Reduces an iterable to <br>single scalar value using a <br>reduction logic                | g(a,b)<br>             | S = g(g(g(x1,x2),x3),...xn)                                    | functools |
| **accumulate** | Reduces all elements down <br>to single element. But retains <br>all intermediate outputs | g(a,b)                 | Vec(y1,y2..yn) <br>y1 = x1, <br>y2=g(y1,x2), <br>yk=g(yk-1,xk) | itertools |

## Syntax Specs

|                | args                                                                                                                                                                                                                | return type                          | O/P len                                  | Example<br>nums= \[1,2,3,4,5]                                   |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ | ---------------------------------------- | --------------------------------------------------------------- |
| **map**        | map(func, \*iterables)<br><br>* **func** : mapping func takes as <br>many inputs as iterables<br>func will combine i-th element of<br>each iterable into i-th of o/p iterable<br>**iterable**: 1 or more iterables* | map object :<br>lazy iterator        | == len(i/p iterables)                    | map(lambda x,y:x+y,nums,nums)<br>--> \[2,4,6,8,10]              |
| **filter**     | filter(func, iterable)<br><br>* **func**: filter func<br>**iterable**: Only one iterable*                                                                                                                           | filter object:<br>lazy iterator      | <= len(i/p iterable)                     | filter(lambda x:x>3,nums)<br>--> \[4,5]                         |
| **reduce**     | reduce(func, iterable,<br>\[initial=none])<br><br>* **func**: Reduction logic<br>iterable: only 1 iterable<br>**initial** : Optional(kw) init value*                                                                | scalar value                         | 1 scalar value                           | reduce(lambda x,y: x*y, nums,1)<br>--> 5!                       |
| **accumulate** | accumulate( iterable, \[opt_func], <br> \[initial=none])<br><br>* **iterable** : only 1 iterable<br>func : optional defaults to add<br>**initial** : Optional (kw) init value*                                      | accumulate object: <br>lazy iterator | <= len(i/p iterable)<br>+1 if seed value | accumulate(nums, lambda x,y : x*y,1)<br>-->\[1!, 2!, 3!,4!, 5!] |

# Case Studies

```python
from itertools import accumulate
from functools import reduce

print(f"{ list(map(lambda x:x*2, [1,2,3,4,5])) = }")
print(f"{ list(map(lambda x,y:(x*2,y*2), [1,2,3,4,5],[1,2,3,4,5])) = }")
print()
print(f"{ list(filter(lambda x: x>3, [1,2,3,4,5])) = }")
print()
print(f"{ reduce(lambda x,y:x*y, [1,2,3,4,5])  = } = 5!")
print(f"{ reduce(lambda x,y:x*y, [1,2,3,4,5], initial=2)  = } = 2*5!")
print()
print(f"{ list(accumulate([1,2,3,4,5],lambda x,y: x*y)) = } = [3*1!,3*2!...3*5!]")
print(f"{ list(accumulate([1,2,3,4,5],lambda x,y: x*y,initial=3)) = } = [3,3*1!,3*2!...3*5!]")
```

> [!output|success]+ Output · Python · 9 ms · Dec 11, 6:47 AM
>
>      list(map(lambda x:x*2, [1,2,3,4,5])) = [2, 4, 6, 8, 10]
>      list(map(lambda x,y:(x*2,y*2), [1,2,3,4,5],[1,2,3,4,5])) = [(2, 2), (4, 4), (6, 6), (8, 8), (10, 10)]
>     
>      list(filter(lambda x: x>3, [1,2,3,4,5])) = [4, 5]
>     
>      reduce(lambda x,y:x*y, [1,2,3,4,5])  = 120 = 5!
>      reduce(lambda x,y:x*y, [1,2,3,4,5], initial=2)  = 240 = 2*5!
>     
>      list(accumulate([1,2,3,4,5],lambda x,y: x*y)) = [1, 2, 6, 24, 120] = [3*1!,3*2!...3*5!]
>      list(accumulate([1,2,3,4,5],lambda x,y: x*y,initial=3)) = [3, 3, 6, 18, 72, 360] = [3*1!,3*2!...3*5!]

# Diverse

---

# References

Derived From ::[[_Notes/Functional Programming in Python\|Functional Programming in Python]]
Related To ::
Leads To ::
Opposes ::
