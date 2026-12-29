---
{"dg-publish":true,"permalink":"/notes/mathematical-functions/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.769+05:30","updated":"2026-12-29T16:26:03.770+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["10. Numpy"],"SubModule":["09. Mathematical Function"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Numpy Math Functions"]}}
---

# Abstract

> [!ABST] Mathematical function
> numpy mathematical functions


# Breakdown

| **Function & Arguments**                      | **Description**                                                     | **Example**                   |
| --------------------------------------------- | ------------------------------------------------------------------- | ----------------------------- |
| `np.add(x1, x2)`  <br>`np.subtract(x1, x2)`   | Element-wise addition and subtraction (`+`, `-`).                   | `np.add(a, b)`                |
| `np.multiply(x1, x2)` <br>`np.divide(x1, x2)` | Element-wise multiplication and division (`*`, `/`).                | `np.multiply(a, b)`           |
| `np.power(x1, x2)`                            | Raises elements in `x1` to powers in `x2`.                          | `np.power(arr, 2)`            |
| `np.sqrt(x)`                                  | Calculates the non-negative square root of each element.            | `np.sqrt([4, 9, 16])`         |
| `np.exp(x)` / `np.log(x)`                     | Calculates \(e^{x}\) and natural logarithm (\(\ln \)) element-wise. | `np.log([1, np.e])`           |
| `np.sin(x)` / `np.cos(x)` / `np.tan(x)`       | Standard trigonometric functions (inputs in radians).               | `np.sin(np.pi / 2)`           |
| `np.round(a, decimals=0, out=None)`           | Evenly rounds to the given number of decimals.                      | `np.round([1.234, 5.678], 1)` |
| `np.floor(x)` / `np.ceil(x)`                  | Rounds elements down or up to the nearest integer.                  | `np.floor([1.7, -1.2])`       |
| `np.abs(x)`                                   | Calculates the absolute value element-wise.                         | `np.abs([-1, -5, 3])`         |
| `np.clip(a, a_min, a_max, out=None)`          | Limits (clips) values in an array to a `[a_min, a_max]` interval.   | `np.clip(arr, 0, 10)`         |

# Case Studies

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
