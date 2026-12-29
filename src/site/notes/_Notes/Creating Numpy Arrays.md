---
{"dg-publish":true,"permalink":"/notes/creating-numpy-arrays/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.425+05:30","updated":"2026-12-29T16:26:03.426+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["02. Array Creation"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Numpy"]}}
---

# Abstract

> [!ABST] Array creation
> This note discusses various ways of creating numpy arrays


# Breakdown

| **Function & Arguments**                        | **Description**                                                                                                       | **Example**                        |
| ----------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| `np.array(object, dtype=None)`                  | Creates an array from a Python list or tuple.                                                                         | `np.array([1, 2, 3], dtype=float)` |
| `np.zeros(shape, dtype=float )`                 | Creates an array filled with `0`s of a given shape.                                                                   | `np.zeros((2, 3))`                 |
| `np.ones(shape, dtype=None')`                   | Creates an array filled with `1`s of a given shape.                                                                   | `np.ones((3, 2), dtype=int)`       |
| `np.full(shape, fill_value, dtype=None)`        | Creates an array filled with a specified constant value.                                                              | `np.full((2, 2), 7)`               |
| `np.empty(shape, dtype=float, order='C)`        | Creates an uninitialized array (contains arbitrary garbage values).                                                   | `np.empty((2, 2))`                 |
| `np.eye(N, M=None, k=0, dtype=float)`           | Creates a 2D array with `1`s on the k-th diagonal and `0`s elsewhere.                                                 | `np.eye(3, k=1)`                   |
| `np.identity(n, dtype=None)`                    | Creates an n × n square identity matrix.                                                                              | `np.identity(3)`                   |
| `np.arange([start,] stop[, step,], dtype=None)` | Creates evenly spaced values within a half-open interval `[start, stop)`.<br>Step specifies the stride - 1 by default | `np.arange(0, 10, 2)`              |
| `np.linspace(start, stop, num=50)`              | Creates `num` evenly spaced values between `start` and `stop`.                                                        | `np.linspace(0, 1, 5)`             |
| `np.logspace(start, stop, num=50)`              | Creates numbers spaced evenly on a log scale .                                                                        | `np.logspace(1, 3, 3)`             |

# Case Studies

## Comparison between Numpy array and List

## np.array - 1/2/3D array

```python
import numpy as np
print(f"1D Array : {np.array([1,2,3,4]) = }")
print(f"2D Array : {np.array([[1,2,3,4],[5,6,7,8]]) = }")
print(f"3D Array : {np.array([[[1,2,4],[5,6,7,]],[[1,2,3],[4,5,7]]]) = }") ## Array of 2-Darrays
```

> [!output|success]+ Output · Python · 622 ms · Dec 17, 12:45 PM
>
>     1D Array : np.array([1,2,3,4]) = array([1, 2, 3, 4])
>     2D Array : np.array([[1,2,3,4],[5,6,7,8\|1,2,3,4],[5,6,7,8]]) = array([[1, 2, 3, 4],
>            [5, 6, 7, 8]])
>     3D Array : np.array([[[1,2,4],[5,6,7,\|[1,2,4],[5,6,7,]],[[1,2,3],[4,5,7\|1,2,3],[4,5,7]]]) = array([[[1, 2, 4],
>             [5, 6, 7]],
>     
>            [[1, 2, 3],
>             [4, 5, 7]]])

## empty

``` python
import numpy as np
print(f"{ np.empty((2,3), dtype=np.int64) = }")
```

> [!output|success]+ Output · Python · 668 ms · Dec 17, 12:44 PM
>
>      np.empty((2,3), dtype=np.int64) = array([[2, 0, 0],
>            [0, 0, 0]])

## zeros , ones and full

``` python
import numpy as np
print(f"{ np.zeros((2,3)) = }")
print(f"{ np.ones((2,3), dtype='f2') = }")
print(f"{ np.zeros((2,3), dtype=int) = }")
print(f"{ np.ones((2,3), dtype=np.int64) = }")

print(f"{ np.full((2,3), 3.242, dtype=np.float64) = }")
```

> [!output|success]+ Output · Python · 701 ms · Dec 17, 12:47 PM
>
>      np.zeros((2,3)) = array([[0., 0., 0.],
>            [0., 0., 0.]])
>      np.ones((2,3), dtype='f2') = array([[1., 1., 1.],
>            [1., 1., 1.]], dtype=float16)
>      np.zeros((2,3), dtype=int) = array([[0, 0, 0],
>            [0, 0, 0]])
>      np.ones((2,3), dtype=np.int64) = array([[1, 1, 1],
>            [1, 1, 1]])
>      np.full((2,3), 3.242, dtype=np.float64) = array([[3.242, 3.242, 3.242],
>            [3.242, 3.242, 3.242]])

## Range vs linspace
#PDSRevision linspace includes both indices
``` python
import numpy as np
print(f"{ np.arange(0,20,3) = }")
print(f"{ np.linspace(2,20,10) = }")
print(f"{ np.linspace(0,20,10) = }")
print(f"{ np.logspace(0,20,10) = }")

```

> [!output|success]+ Output · Python · 611 ms · Dec 17, 12:49 PM
>
>      np.arange(0,20,3) = array([ 0,  3,  6,  9, 12, 15, 18])
>      np.linspace(2,20,10) = array([ 2.,  4.,  6.,  8., 10., 12., 14., 16., 18., 20.])
>      np.linspace(0,20,10) = array([ 0.        ,  2.22222222,  4.44444444,  6.66666667,  8.88888889,
>            11.11111111, 13.33333333, 15.55555556, 17.77777778, 20.        ])
>      np.logspace(0,20,10) = array([1.00000000e+00, 1.66810054e+02, 2.78255940e+04, 4.64158883e+06,
>            7.74263683e+08, 1.29154967e+11, 2.15443469e+13, 3.59381366e+15,
>            5.99484250e+17, 1.00000000e+20])

## random

#PDSRevision No dtype argument for random.rand - > always a float
``` python
import numpy as np
print(f"{ np.random.rand(2,3) = }") ## NO dtype argument here 
print(f"{ np.random.rand(2,3,2) = }") ## NO dtype argument here 
```

> [!output|success]+ Output · Python · 683 ms · Dec 17, 12:01 PM
>
>      np.random.rand(2,3) = array([[0.0773038 , 0.73505428, 0.97086638],
>            [0.49890342, 0.51266022, 0.67270721]])
>      np.random.rand(2,3,2) = array([[[0.87406252, 0.7889128 ],
>             [0.6651259 , 0.9964485 ],
>             [0.44353472, 0.36260448]],
>     
>            [[0.04321948, 0.15051814],
>             [0.69738575, 0.752724  ],
>             [0.24100952, 0.91441315]]])

## identity

``` python
import numpy as np
print(f"{ np.eye(2) = }") 
print(f"{ np.identity(4) = }") 
```

> [!output|success]+ Output · Python · 566 ms · Dec 17, 12:52 PM
>
>      np.eye(2) = array([[1., 0.],
>            [0., 1.]])
>      np.identity(4) = array([[1., 0., 0., 0.],
>            [0., 1., 0., 0.],
>            [0., 0., 1., 0.],
>            [0., 0., 0., 1.]])

# Diverse




---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: [[_Notes/Modules and Packages\|Modules and Packages]] [[_Notes/list datatype in python\|List]]
Leads To :: 
Opposes :: 
