---
{"dg-publish":true,"permalink":"/notes/numpy-broadcasting/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.863+05:30","updated":"2026-12-29T16:26:03.864+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["05. Array Attributes"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---

# Abstract

> [!ABST] Broadcasting in Numpy
> Broadcasting allows NumPy to perform element-wise operations on arrays of different shapes by **virtually stretching** smaller axes to match larger ones—without copying data in memory (via `0`-length strides).


# Breakdown

## Rules of Broadcasting

1. **Scalar to Arrays**: Scalars are (virtually) repeated/broadcasted across each element of  numpy array to perform operation 
2. **Rows to Arrays** : Rows can be repeated onto 2d arrays if the number elements in rows of both match. 
3. **Cols to Arrays** : Cols can be repeated onto 2d array if the number of elements in both columns match
4. **Cols to Rows** :  In case of matching row (size n) to col(size m) (or vice versa) both row and col strecthced/repeated/broacasted over each other to form a grid of n x m and then the operation is performed.

| Case | Shapes | Visual Intuition | Size Requirement | Output Shape |
| :--- | :--- | :--- | :--- | :--- |
| **1. Scalar + Array** | `()` + `(M, N)` | Scalar stretches across every element. | None | `(M, N)` |
| **2. Row + Grid** | `(1, N)` + `(M, N)` | Single row stretches top-to-bottom across all rows. | Row lengths (`N`) must match | `(M, N)` |
| **3. Column + Grid** | `(M, 1)` + `(M, N)` | Single column stretches left-to-right across all columns. | Column heights (`M`) must match | `(M, N)` |
| **4. Column + Row** | `(M, 1)` + `(1, N)` | Column stretches right while row stretches down to form a grid. | **None** (`M` and `N` are independent) | `(M, N)` |

# Case Studies

## Scalar
```python
import numpy as np
matrix = np.array([[10, 20, 30],  [40, 50, 60] ,[70,80,90]])
scalar = 10
sum1 = matrix + scalar ## Scalar gets broadcasted to each and every value of the vector
sum2 = matrix[0] + scalar ## Scalar gets broadcasted to each and every value of the vector
print(sum1)
print()
print(sum2)
```

> [!output|success]+ Output · Python · 653 ms · Dec 18, 1:31 PM
>
>     [[ 20  30  40]
>      [ 50  60  70]
>      [ 80  90 100]]
>     
>     [20 30 40]

## Row broadcasting

```python
import numpy as np
matrix = np.array([[10, 20, 30],  [40, 50, 60] ,[70,80,90]])
row1 = np.array([1, 2, 3])
row2 = np.array([1, 2, 3, 4])
sum1 = matrix  + row1  ## row size matches. Each row is broadcasted across all row.
print(sum1)
#Error:  sum1 = matrix + row2 ## will result in error as the row size doesn't match
```

> [!output|success]+ Output · Python · 754 ms · Dec 18, 1:33 PM
>
>     [[11 22 33]
>      [41 52 63]
>      [71 82 93]]


## Col broadcasting

```python
import numpy as np
matrix = np.array([[10, 20, 30],  [40, 50, 60] ,[70,80,90]])
col1 = np.array([[1], [2], [3]])
col2 = np.array([[1], [2], [3], [4]])
sum1 = matrix  + col1  ## row size matches. Each row is broadcasted across all row.
print(sum1)
### ERROR : sum2 = matrix  + col2 ## Col size differs cannot broadcast.
```

> [!output|success]+ Output · Python · 680 ms · Dec 18, 1:36 PM
>
>     [[11 21 31]
>      [42 52 62]
>      [73 83 93]]

## Cols over Rows

```python
import numpy as np
row = np.array([1, 2, 3])
col = np.array([[1], [2], [3]])
col2 = np.array([[1], [2], [3],[4]])
sum1 = row  + col  ## rows strecth onto cols and cols on rows. 
print(sum1)
print()
sum2 = row  + col2  ## rows strecth onto cols and cols on rows. 
print(sum2)
```

> [!output|success]+ Output · Python · 720 ms · Dec 18, 1:39 PM
>
>     [[2 3 4]
>      [3 4 5]
>      [4 5 6]]
>     
>     [[2 3 4]
>      [3 4 5]
>      [4 5 6]
>      [5 6 7]]

# Diverse

## Intuition

Operation in which there is a fixed deterministic logical way of stretching is available are allowed 



---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
