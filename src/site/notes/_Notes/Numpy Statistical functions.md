---
{"dg-publish":true,"permalink":"/notes/numpy-statistical-functions/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.869+05:30","updated":"2026-12-29T16:26:03.869+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["10. Statistical Functions"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Numpy Statistical Functions"]}}
---

# Abstract

> [!ABST] Mathematical function
> numpy statistical functions


# Breakdown

| **Function & Arguments** | **Description**                                              | **Example**                |
| ------------------------ | ------------------------------------------------------------ | -------------------------- |
| `np.sum(a, axis =None)`  | Sum of array elements over a given axis.                     | `np.sum(arr, axis=0)`      |
| `np.prod(a, axis=None)`  | Product of array elements over a given axis.                 | `np.prod(arr, axis=1)`     |
| `np.mean(a)`             | Arithmetic mean along the specified axis.                    | `np.mean(arr)`             |
| `np.median(a)`           | Median value along the specified axis.                       | `np.median(arr)`           |
| `np.std(a)`              | Standard deviation (`ddof=1` for sample std dev).            | `np.std(arr, ddof=1)`      |
| `np.var(a)`              | Variance along the specified axis.                           | `np.var(arr)`              |
| `np.min(a)`              | Minimum value in an array along an axis.                     | `np.min(arr, axis=0)`      |
| `np.max(a)`              | Maximum value in an array along an axis.                     | `np.max(arr, axis=1)`      |
| `np.argmin(a)`           | Returns the **indices** of the minimum values along an axis. | `np.argmin([40, 10, 20])`  |
| `np.argmax(a)`           | Returns the **indices** of the maximum values along an axis. | `np.argmax([10, 50, 20])`  |
| `np.percentile(a, q)`    | Computes the q-th percentile (`0` to `100`) of the data.     | `np.percentile(arr, 90)`   |
| `np.cumsum(a)`           | Cumulative sum of elements along a given axis.               | `np.cumsum([1, 2, 3])`     |
| `np.cumprod(a)`          | Cumulative product of elements along a given axis.           | `np.cumprod([1, 2, 3, 4])` |
| `np.corrcoef(x)`         | Returns Pearson product-moment correlation coefficients.     | `np.corrcoef(x, y)`        |

# Case Studies

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
