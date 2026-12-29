---
{"dg-publish":true,"permalink":"/notes/numpy-numerical-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.855+05:30","updated":"2026-12-29T16:26:03.856+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["00.Intro"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Numpy"]}}
---

# Abstract

> [!ABST] Numpy - Numerical Python
> Is a popular Python Third party package that offers efficient and blazing fast processing of large collections of numerical data.


# Breakdown

## Architecture - Speed and Memory efficiency



![NdArray vs List in Memory.png](/img/user/_Attachments/NdArray%20vs%20List%20in%20Memory.png)

- Numpy is built around the concept ***ndarray*** - N-Dimensional array 
- ndarray is data structure that store numerical data in ***consecutive memory*** location
- ndarray always store ***homogenous*** type of data - thus the items are fixed ***stride away*** from each other.
- As opposed to list/iterators which store references to data objects scattered all over memory
- The primitives/functions of numpy is associated with and operates as a whole on the ndarray 
- ***CPU Caching*** : Consecutive and homogenous  data-storage makes repeated operation on data fast
- ***C-Code***: Built on compiled C code which adds to the speed of execution.

Refer : [[_Notes/Numpy - Numerical Python#Comparison between Numpy array and List\|Example code : List vs Ndarray execution speed]]

## Vectorization of operation.

- ***SIMD*** : Single instruction multiple data - same operation is applied on the ndarray as a whole is called ***Vectroized operation***
- Helps readability and datahandling become easy beyond repeated looping.

Refer : [[_Notes/Numpy - Numerical Python#Vectorization\|Example code : Vectorized operations]]
# Case Studies

## Comparison between Numpy array and List

```python
import numpy as np
import time

list1 = list(range(1000000))
arr = np.array(list1)

start = time.perf_counter()
total_list = sum(list1)
end = time.perf_counter()
print(f"Elapsed time (list sum):     {end - start:.6f} seconds")

start = time.perf_counter()
total_np = np.sum(arr)
end = time.perf_counter()
print(f"Elapsed time (np array sum): {end - start:.6f} seconds")

```

> [!output|success]+ Output · Python · 649 ms · Dec 16, 8:29 AM
>
>     Elapsed time (list sum):     0.007856 seconds
>     Elapsed time (np array sum): 0.001011 seconds

``` python
import numpy as np
arr1 = np.array(range(0,10,2))
arr2 = np.array(range(10,20,2))
print(f"{arr1 = }")
print(f"{arr2 = }")
print(f"{arr1+arr2 = }")
print(f"{arr1*arr2 = }")
```

> [!output|success]+ Output · Python · 644 ms · Dec 16, 9:25 AM
>
>     arr1 =array([0, 2, 4, 6, 8])
>     arr2 =array([10, 12, 14, 16, 18])
>     arr1+arr2=array([10, 14, 18, 22, 26])
>     arr1*arr2=array([  0,  24,  56,  96, 144])

# Diverse

## Installing numpy. 

- Being a third party package numpy needs to be installed separately using the following pip command. 
``` 
pip install numpy
```



---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: [[_Notes/Modules and Packages\|Modules and Packages]] [[_Notes/list datatype in python\|List]]
Leads To :: 
Opposes :: 
