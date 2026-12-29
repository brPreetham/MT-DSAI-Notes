---
{"dg-publish":true,"permalink":"/notes/numpy-datatypes/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.866+05:30","updated":"2026-12-29T16:26:03.866+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["01. Numpy Datatypes"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["numpy dataypes","Dataypes of Numpy"]}}
---

# Abstract

> [!ABST] Numpy Datatypes (d-type)
> define size, precision of the elements (which are homogenous) held by the np array. 
# Breakdown

| Category                | NumPy Types                                                  | Character Code                                                             | Description                                                           |
| ----------------------- | ------------------------------------------------------------ | -------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| **Integers (Signed)**   | `np.int8`, <br>`np.int16`, <br>`np.int32`, <br>`np.int64`    | `'i'` `'b'`<br>(`'i4'` -> 4 by int)<br>(`'i8'` -> 8 by int<br>-> np.int64) | Whole numbers (positive and negative); <br>bit width determines range |
| **Integers (Unsigned)** | `np.uint8`, <br>`np.uint16`,<br>`np.uint32`, <br>`np.uint64` | `'u'` (e.g., `'u1'`)                                                       | Non-negative whole numbers starting at `0`                            |
| **Floating-Point**      | `np.float16`, <br>`np.float32`,<br>`np.float64`              | `'f'` (e.g., `'f8'`)                                                       | Decimal numbers (`float64` is the default for floats)                 |
| **Complex Numbers**     | `np.complex64`, <br>`np.complex128`                          | `'c'`                                                                      | Numbers with real and imaginary parts                                 |
| **Boolean**             | `np.bool_`                                                   | `'?'`                                                                      | `True` or `False` values                                              |
| **Strings & Bytes**     | `np.str_` (`<U`), <br>`np.bytes_` (`\|S`)                    | `'U'`, `'S'`                                                               | Fixed-length Unicode or ASCII text strings                            |
| **Date & Time**         | `np.datetime64`, <br>`np.timedelta64`                        | `'M'`, `'m'`                                                               | Dates, timestamps, and time durations                                 |
| **Object & Void**       | `np.object_`, <br>`np.void`                                  | `'O'`, `'V'`                                                               | Arbitrary Python objects or raw memory chunks                         |

# Case Studies

## Strings and bytes 

```python
import numpy as np
print(f"{np.array(["True","Hello","World","Hi"], dtype='U4') = }") ### NOTE that it truncates bytes above 4 
print(f"{np.array(["True","Hello","World","Hi"], dtype='S4') = }") ### NOTE that it truncates bytes above 4 
print(f"{np.array(["True","Hello","World","Hi"], dtype='U10') = }") ### NOTE that it truncates size above 4 
```

> [!output|success]+ Output · Python · 704 ms · Dec 17, 11:52 AM
>
>     np.array(["True","Hello","World","Hi"], dtype='U4') = array(['True', 'Hell', 'Worl', 'Hi'], dtype='<​U4')
>     np.array(["True","Hello","World","Hi"], dtype='S4') = array([b'True', b'Hell', b'Worl', b'Hi'], dtype='|S4')
>     np.array(["True","Hello","World","Hi"], dtype='U10') = array(['True', 'Hello', 'World', 'Hi'], dtype='<​U10')

## complex 

```python
import numpy as np
print(f"{np.array([True,False,True,False], dtype='?') = }") ### This defaults to bin
print(f"{np.array([True,0,1,2,3,False], dtype='?') = }") ### This defaults to bin
print(f"{np.array([True,0,1,2,4,False], dtype=np.bool_) = }") 
```

> [!output|success]+ Output · Python · 748 ms · Dec 17, 11:50 AM
>
>     np.array([True,False,True,False], dtype='?') = array([ True, False,  True, False])
>     np.array([True,0,1,2,3,False], dtype='?') = array([ True, False,  True,  True,  True, False])
>     np.array([True,0,1,2,4,False], dtype=np.bool_) = array([ True, False,  True,  True,  True, False])

## complex 

```python
import numpy as np
print(f"{np.array([1,2,3,4], dtype='c8') = }") 
print(f"{np.array([-1,2,3,-4], dtype=np.complex128) = }") 
```

> [!output|success]+ Output · Python · 664 ms · Dec 17, 11:45 AM
>
>     np.array([1,2,3,4], dtype='c8') = array([1.+0.j, 2.+0.j, 3.+0.j, 4.+0.j], dtype=complex64)
>     np.array([-1,2,3,-4], dtype=np.complex128) = array([-1.+0.j,  2.+0.j,  3.+0.j, -4.+0.j])

## float 

```python
import numpy as np
print(f"{np.array([1,2,3,4], dtype='f2') = }") ## Invalid - 2 byte is the min size 
print(f"{np.array([-1,2,3,-4], dtype=np.float64) = }") ## Invalid - results in Overflow error.
print(f"{np.array([1,2,3,4], dtype='f1') = }") ## Invalid - 2 byte is the min size 
```

> [!output|error]+ Output · Python · error · Dec 17, 11:44 AM
>
>     np.array([1,2,3,4], dtype='f2') = array([1., 2., 3., 4.], dtype=float16)
>     np.array([-1,2,3,-4], dtype=np.float64) = array([-1.,  2.,  3., -4.])
>     Traceback (most recent call last):
>       File "main.py", line 4, in <​module>
>         print(f"{np.array([1,2,3,4], dtype='f1') = }") ## Invalid - 2 byte is the min size
>                  ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
>     TypeError: data type 'f1' not understood

## int - unsigned

```python
import numpy as np
print(f"{np.array([1,2,3,4], dtype='u1') = }")
print(f"{np.array([-1,2,3,-4], dtype=np.uint16) = }") ## Invalid - results in Overflow error.
```
## int - unsigned

```python
import numpy as np
print(f"{np.array([1,2,3,4], dtype='u1') = }")
print(f"{np.array([-1,2,3,-4], dtype=np.uint16) = }") ## Invalid - results in Overflow error.
```

> [!output|error]+ Output · Python · error · Dec 17, 11:28 AM
>
>     np.array([1,2,3,4], dtype='u1') = array([1, 2, 3, 4], dtype=uint8)
>     Traceback (most recent call last):
>       File "main.py", line 3, in <​module>
>         print(f"{np.array([-1,2,3,-4], dtype=np.uint16) = }") ## Invalid - results in outp
>                  ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>     OverflowError: Python integer -1 out of bounds for uint16

## int - Signed

```python
import numpy as np
print(f"{np.array([-1,2,3,4], dtype='i1') = }")
print(f"{np.array([1,2,3,-4], dtype=np.int16) = }")
print(f"{np.array([1,-2,3,4], dtype='i8') = }")
print(f"{np.array([1,2,3,4], dtype='i3') = }") ## i3 invalid
```

> [!output|error]+ Output · Python · error · Dec 17, 11:30 AM
>
>     np.array([-1,2,3,4], dtype='i1') = array([-1,  2,  3,  4], dtype=int8)
>     np.array([1,2,3,-4], dtype=np.int16) = array([ 1,  2,  3, -4], dtype=int16)
>     np.array([1,-2,3,4], dtype='i8') = array([ 1, -2,  3,  4])
>     Traceback (most recent call last):
>       File "main.py", line 5, in <​module>
>         print(f"{np.array([1,2,3,4], dtype='i3') = }") ## i3 invalid
>                  ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
>     TypeError: data type 'i3' not understood


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
