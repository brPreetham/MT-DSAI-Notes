---
{"dg-publish":true,"permalink":"/notes/numpy-array-attributes/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.859+05:30","updated":"2026-12-29T16:26:03.859+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["03. Array Attributes"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---

# Abstract

> [!ABST] numpy array attributes
> Several of attributes are associated with the numpy array are described here.


# Breakdown

| Attribute       | Meaning                                              | Example Output) |
| --------------- | ---------------------------------------------------- | --------------- |
| **`.shape`**    | Dimensions as `(rows, columns)`                      | `(2, 3)`        |
| **`.ndim`**     | Number of dimensions (axes)                          | `2`             |
| **`.itemsize`** | Size of individual elements                          | `4`             |
| **`.size`**     | Total count of elements                              | `6`             |
| **`.dtype`**    | Data type of the elements (e.g., `int64`, `float64`) | `int64`         |

# Case Studies

```python
import numpy as np
matrix = np.array([[10, 20, 30],  [40, 50, 60]])
print(f"{matrix.shape = }")
print(f"{matrix.ndim = }")
print(f"{matrix.size = }")
print(f"{matrix.dtype = }")
```

> [!output|success]+ Output · Python · 1.40 s · Dec 17, 12:09 PM
>
>     matrix.shape = (2, 3)
>     matrix.ndim = 2
>     matrix.size = 6
>     matrix.dtype = dtype('int64')

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
