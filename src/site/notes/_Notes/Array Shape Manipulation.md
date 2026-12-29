---
{"dg-publish":true,"permalink":"/notes/array-shape-manipulation/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.291+05:30","updated":"2026-12-29T16:26:03.292+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["06. Array Manipulation"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Slicing NPArrays"]}}
---

# Abstract

> [!ABST] Shape manipulation
> numpy functions that are used to manipulate the shape of the np array


# Breakdown

| **Function & Arguments**              | **Description**                                                                                          | **Example**                      |
| ------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------- |
| `np.reshape(a, newshape)`             | Gives a new shape to an array without changing its data.                                                 | `np.reshape(arr, (2, 3))`        |
| `np.ravel(a)`                         | Returns a flattened 1D array (returns a view when possible).                                             | `np.ravel(arr)`                  |
| `arr.flatten()`                       | Returns a flattened 1D copy of the array.                                                                | `arr.flatten()`                  |
| `np.transpose(a, axes=None)`          | Reverses or permutes the axes of an array.                                                               | `np.transpose(arr, (1, 0))`      |
| `np.expand_dims(a, axis)`             | Inserts a new axis of length 1 at the specified position.                                                | `np.expand_dims(arr, axis=0)`    |
| `np.squeeze(a, axis=None)`            | Removes single-dimensional entries from the shape of an array.                                           | `np.squeeze(arr)`                |
| `np.concatenate((a1, a2, ...))`       | Joins a sequence of arrays along an existing axis.                                                       | `np.concatenate([a, b], axis=0)` |
| `np.vstack(tup)` / `np.hstack(tup)`   | Stacks arrays vertically (row-wise) or horizontally (column-wise).                                       | `np.vstack([a, b])`              |
| `np.split(ary, sub_array_size)`       | Splits an array into multiple sub-arrays of equal size<br>Fails if equal split is not possible           | `np.split(arr, 3)`               |
| `np.array_split(ary, sub_array_size)` | Splits an array into multiple sub-arrays.<br>Last sub will have less size if equal split is not possible | `np.array_split(arr, 3)`         |
| `np.append(arr, values, axis=None)`   | Appends values to the end of an array (returns a new copy).                                              | `np.append(arr, [4, 5])`         |
| `np.insert(arr, obj, values)`         | Inserts values along the given axis before the given indices.                                            | `np.insert(arr, 1, 99)`          |
| `np.delete(arr, obj, axis=None)`      | Returns a new array with sub-arrays along an axis deleted.                                               | `np.delete(arr, 1, axis=0)`      |

# Case Studies

## Stacking

```python
import numpy as np
a = np.array([[1,2],[3,4],[5,6]])
b = np.array([[11,22],[33,44],[55,66]])
print(f"{ a = }")
print(f"{ b = }")
print()
print(f"{np.vstack((a,b)) = }")
print(f"{np.hstack((a,b)) = }")
```

> [!output|success]+ Output · Python · 572 ms · Dec 17, 1:25 PM
>
>      a = array([[1, 2],
>            [3, 4],
>            [5, 6]])
>      b = array([[11, 22],
>            [33, 44],
>            [55, 66]])
>     
>     np.vstack((a,b)) = array([[ 1,  2],
>            [ 3,  4],
>            [ 5,  6],
>            [11, 22],
>            [33, 44],
>            [55, 66]])
>     np.hstack((a,b)) = array([[ 1,  2, 11, 22],
>            [ 3,  4, 33, 44],
>            [ 5,  6, 55, 66]])

## Transpose

```python
import numpy as np
a = np.array([[1,2],[3,4],[5,6]])
b = np.array([[11,22],[33,44],[55,66]])
print(f"{ a = }")
print(f"{ b = }")
print()
print(f"{ np.transpose(a) = }")
print(f"{ np.transpose(b) = }")

```

> [!output|success]+ Output · Python · 639 ms · Dec 17, 1:25 PM
>
>      a = array([[1, 2],
>            [3, 4],
>            [5, 6]])
>      b = array([[11, 22],
>            [33, 44],
>            [55, 66]])
>     
>      np.transpose(a) = array([[1, 3, 5],
>            [2, 4, 6]])
>      np.transpose(b) = array([[11, 33, 55],
>            [22, 44, 66]])

## Squeeze

```python
import numpy as np
a = np.array([[1],[3],[5]])
b = np.array([[1,2]])
print(f"{ a = }")
print(f"{ b = }")
print()
print(f"{ np.squeeze(a) = }")
print(f"{ np.squeeze(b) = }")

```

> [!output|success]+ Output · Python · 616 ms · Dec 17, 1:31 PM
>
>      a = array([[1],
>            [3],
>            [5]])
>      b = array([[1, 2\|1, 2]])
>     
>      np.squeeze(a) = array([1, 3, 5])
>      np.squeeze(b) = array([1, 2])

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
