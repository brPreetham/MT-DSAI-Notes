---
{"dg-publish":true,"permalink":"/notes/indexing-and-slicing/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.710+05:30","updated":"2026-12-29T16:26:03.711+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["08. Indexing and slicing"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Slicing NPArrays"]}}
---

# Abstract

> [!ABST] Indexing and Slicing
> np arrays not only support indexing and slicing operations similar to that of python collections but build further on it. 
>


# Breakdown

## Summary of indexing methods supported by Numpy arrays. 


```
arr = 
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
```

| Indexing Type                                | Syntax Example                | Example Output _(on `3x4` array `0..11`)_      | Category | Memory Behavior               |
| -------------------------------------------- | ----------------------------- | ---------------------------------------------- | -------- | ----------------------------- |
| **Single Element / Slicing**                 | `arr[1, 0:3]`                 | `array([4, 5, 6])`                             | Basic    | View _(except single scalar)_ |
| **Ellipsis**                                 | `arr[..., -1]`                | `array([3, 7, 11])`                            | Basic    | View                          |
| **Add a New Axis**                           | `arr[:, None]`                | `3D array` of shape `(3, 1, 4)`                | Basic    | View                          |
| **Boolean Masking**                          | `arr[arr > 5]`                | `array([6, 7, 8, 9, 10, 11])`                  | Advanced | Copy                          |
| **Integer Array (Fancy)**                    | `arr[[0, 2, 1]]`              | `[[0, 1, 2, 3], [8, 9, 10, 11], [4, 5, 6, 7]]` | Advanced | Copy                          |
| **Integer Array (Fancy)**<br>**Multi Index** | `arr[[0, 2, 1],[1,1,2]]`      | `[1 9 6]`                                      | Advanced | Copy                          |
| **Combined**                                 | `arr[:, [1, 3]]`              | `[[1, 3], [5, 7], [9, 11]]`                    | Advanced | Copy                          |
| **Sub-grid (`np.ix_`)**                      | `arr[np.ix_([0, 2], [1, 3])]` | `[[1, 3], [9, 11]]`                            | Advanced | Copy                          |

## Extended slicing operation

 - np array extends [[_Notes/Slicing in Python\|Standard Slicing operation of python]] to each dimension of the array
 - Slicing operations create a VIEW of np array containing the slice 
	 - A view is not a copy of data.
	 - The same underlying data is modified if a view is modified.
	 - np.shares_memory(arr1,arr2) - returns True if two arrays share memory space. 
 - See example below.

## Boolean indexing.

- A corre

# Case Studies

```python
import numpy as np
matrix = np.array([[10, 20, 30, 50, 100, 200], 
                   [40, 50, 60, 50, 100, 200], 
                   [50, 60, 70, 80, 100, 200], 
                   [70, 80, 90, 50, 100, 200]])

print(matrix)
print(f"{matrix[1, 2] = }")      # 60 (Row 1, Column 2)
print(f"{matrix[:, 1] = }")      # [20, 50, 80] (All rows, Column 1)
print(f"{matrix[::2, ::2] = }")      # [20, 50, 80] (All rows, Column 1)
print(f"{matrix[::2, ::-2] = }")      # [20, 50, 80] (All rows, Column 1)
print(f"{matrix[0:2, 1:3] = }")  # [[20, 30], [50, 60]] (Top-right 2x2 sub-matrix)

# Boolean indexing (filtering)
print(f"{matrix[matrix > 50] = }")  # [60, 70, 80, 90]
```

> [!output|success]+ Output · Python · 558 ms · Dec 17, 12:31 PM
>
>     [[ 10  20  30  50 100 200]
>      [ 40  50  60  50 100 200]
>      [ 50  60  70  80 100 200]
>      [ 70  80  90  50 100 200]]
>     matrix[1, 2] = np.int64(60)
>     matrix[:, 1] = array([20, 50, 60, 80])
>     matrix[::2, ::2] = array([[ 10,  30, 100],
>            [ 50,  70, 100]])
>     matrix[::2, ::-2] = array([[200,  50,  20],
>            [200,  80,  60]])
>     matrix[0:2, 1:3] = array([[20, 30],
>            [50, 60]])
>     matrix[matrix > 50] = array([100, 200,  60, 100, 200,  60,  70,  80, 100, 200,  70,  80,  90,
>            100, 200])

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
