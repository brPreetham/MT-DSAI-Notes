---
{"dg-publish":true,"permalink":"/notes/logic-filtering-and-searching-functions/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.757+05:30","updated":"2026-12-29T16:26:03.757+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["07. Filtering"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Numpy Statistical Functions"]}}
---

# Abstract


# Breakdown

| **Function & Arguments**                                                                  | **Description**                                                                                  | **Example**                                                  |
| ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------ |
| `np.where(condition, [x, y])`                                                             | Returns elements chosen from `x` or `y` depending on `condition` (or indices if `x, y` omitted). | `np.where(arr > 5, 1, 0)`                                    |
| `np.select([c1,c2,..,cn],["l1","l2".."ln"])`                                              | Returns np.array of labels matching the corresponding conditions.                                | `np.select([arr > 5,arr <5,arr == 5], ["Low","Med","High"])` |
| `np.argwhere(a)`                                                                          | Finds the indices of array elements that are non-zero, grouped by element.                       | `np.argwhere(arr > 5)`                                       |
| `np.any(a, axis=None, out=None, keepdims=False)`                                          | Tests whether any element along an **axis** evaluates to `True`.                                 | `np.any(arr < 0)`                                            |
| `np.all(a, axis=None, out=None, keepdims=False)`                                          | Tests whether all elements along an **axis** evaluate to `True`.                                 | `np.all(arr > 0)`                                            |
| `np.isnan(x)` / `np.isinf(x)`                                                             | Tests element-wise for `NaN` (Not a Number) or infinity.                                         | `np.isnan([1, np.nan])`                                      |
| `np.nan_to_num(x, copy=True, nan=0.0, posinf=None, neginf=None)`                          | Replaces `NaN` with `nan` and infinity with finite numbers.                                      | `np.nan_to_num(arr, nan=-1)`                                 |
| `np.unique(ar, return_index=False, return_inverse=False, return_counts=False, axis=None)` | Finds the sorted unique elements of an array.<br>Can return counts as well                       | `np.unique(arr, return_counts=True)`                         |
| `np.sort(a, axis=-1, kind=None, order=None)`                                              | Returns a sorted copy of an array.                                                               | `np.sort([3, 1, 2])`                                         |
| `np.argsort(a, axis=-1, kind=None, order=None)`                                           | Returns the indices that would sort an array.                                                    | `np.argsort([30, 10, 20])`                                   |
| `np.count_nonzero(a, axis=None, *, keepdims=False)`                                       | Counts the number of non-zero (or `True`) values in the array.                                   | `np.count_nonzero(arr > 0)`                                  |
# Case Studies

## Conditional selection

```python
import numpy as np
a = np.array([10, 25, 30, 5, 40])
print(f"{ a = }")
print()
print(f"{ np.where( a > 10, 'High', 'Low') = }")
print()
print(f"{ np.where( a > 10) = }")

```

> [!output|success]+ Output · Python · 581 ms · Dec 17, 1:55 PM
>
>      a = array([10, 25, 30,  5, 40])
>     
>      np.where( a > 10, 'High', 'Low') = array(['Low', 'High', 'High', 'Low', 'High'], dtype='<​U4')
>     
>      np.where( a > 10) = (array([1, 2, 4]),)

## Argwhere vs where

```python
import numpy as np
a = np.array([[1, 8, 3],[9, 2, 7]])

print(f"{ a = }")
print()
print(f"{ np.where( a > 3) = }")
print()
print(f"{ np.argwhere( a > 3) = }")
```

> [!output|success]+ Output · Python · 608 ms · Dec 17, 2:17 PM
>
>      a = array([[1, 8, 3],
>            [9, 2, 7]])
>     
>      np.where( a > 3) = (array([0, 1, 1]), array([1, 0, 2]))
>     
>      np.argwhere( a > 3) = array([[0, 1],
>            [1, 0],
>            [1, 2]])

## any vs all

```python
import numpy as np
a = np.array([[1, 8, 3],[9, 2, 7]])

print(f"{ a = }")
print()
print(f"{ np.any( a > 3) = }")
print(f"{ np.any( a > 10) = }")
print()
print(f"{ np.all( a >= 3) = }")
print(f"{ np.all( a >= 1) = }")
```

> [!output|success]+ Output · Python · 595 ms · Dec 17, 2:20 PM
>
>      a = array([[1, 8, 3],
>            [9, 2, 7]])
>     
>      np.any( a > 3) = np.True_
>      np.any( a > 10) = np.False_
>     
>      np.all( a >= 3) = np.False_
>      np.all( a >= 1) = np.True_

## sort vs argsort

#PDSRevision Giving array with indices as index to an array
```python
import numpy as np
names = np.array(['Alice', 'Bob', 'Charlie'])
ages = np.array([32, 21, 27])

print(f"{ names = }")
print(f"{ ages = }")
print()
print(f"{ np.sort(ages) = }")

print()
print(f"{ np.argsort(ages) = }")
print(f"{ names[np.argsort(ages)] = }")
```

> [!output|success]+ Output · Python · 639 ms · Dec 17, 2:26 PM
>
>      names = array(['Alice', 'Bob', 'Charlie'], dtype='<​U7')
>      ages = array([32, 21, 27])
>     
>      np.sort(ages) = array([21, 27, 32])
>     
>      np.argsort(ages) = array([1, 2, 0])
>      names[np.argsort(ages)] = array(['Bob', 'Charlie', 'Alice'], dtype='<​U7')

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
