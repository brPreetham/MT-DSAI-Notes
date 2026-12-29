---
{"dg-publish":true,"permalink":"/notes/arithmetic-operations-and-functions/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.286+05:30","updated":"2026-12-29T16:26:03.287+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["04. Vectorized Operations"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Vectorized Operations","Arithmetic Operations on Numpy Arrays"]}}
---

# Abstract

> [!ABST] Indexing and Slicing
> np arrays support vectorized arithmetic operations and mathematical functions on the whole array.


# Breakdown

# Case Studies

```python
import numpy as np
x = np.array([1, 2, 3])
y = np.array([10, 20, 30])

print(f"{ x = }")      
print(f"{ y = }")     
print(f"{ x + y = }")      
print(f"{ x * y = }")     
print(f"{ x @ y = } (Dot Product)")    ## Dot product.
print(f"{ np.sqrt(x) = }")     
print(f"{ np.sin(y) = }")     

```

> [!output|success]+ Output · Python · 543 ms · Dec 17, 12:39 PM
>
>      x = array([1, 2, 3])
>      y = array([10, 20, 30])
>      x + y = array([11, 22, 33])
>      x * y = array([10, 40, 90])
>      x @ y = np.int64(140) (Dot Product)
>      np.sqrt(x) = array([1.        , 1.41421356, 1.73205081])
>      np.sin(y) = array([-0.54402111,  0.91294525, -0.98803162])

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
