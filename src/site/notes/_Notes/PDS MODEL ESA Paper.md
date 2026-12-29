---
{"dg-publish":true,"permalink":"/notes/pds-model-esa-paper/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.907+05:30","updated":"2026-12-29T16:26:03.908+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["00.Tasks"],"SubModule":null,"Status":["TODO"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---

# Abstract

> [!ABST] Untitled
> 

[PDS_Model_PAPER_ESA-1.pdf](/img/user/_Attachments/PDS_Model_PAPER_ESA-1.pdf)

# Python for Data Science (PDS) - ESA Model Paper

## Unit 1: Python Fundamentals

### Question 1a: Lists (4 Marks)

Mention any four characteristics of Lists in Python.

**Answer:**

---

### Question 1b: True or False (5 Marks)

State whether the following statements are True or False.

1. Set is mutable.

2. Tuple is immutable.

3. The function `input()` returns a list type.

4. The function `print()` uses `sep` and `end` as keyword arguments.

5. `print(type(10))` results in `<class 'tuple'>`.

**Answer:**

1.

2.

3.

4.

5.

---

### Question 1c: String Operations (5 Marks)

List any five functions/operations related to string type in Python.

**Answer:**

1.

2.

3.

4.

5.

---

### Question 1d: List Operations (6 Marks)

Given the following list:

```python

Marks = [99, 45, 56, 78, 100]

```

Write Python expressions to perform the following:

1. Display the maximum marks.

2. Display the average of all marks.

3. Display the number of subjects for which marks have been stored.

4. Display the marks in ascending order.

5. Add marks of a new subject at the end of this list and display the new list.

**Answer:**

```python

# Write your code here

```

---

### Question 1e: Dictionary Operations (5 Marks)

Given the following dictionary:

```python

d1 = {

    "r": "red",

    "g": "gren",

    "b": "blue",

    "r": "dark orange"

}

```

Write the output of each expression.

**i)**

```python

print(len(d1))

```

**Answer:**

**ii)**

```python

print(d1["r"])

```

**Answer:**

**iii)**

```python

print(d1.items())

```

**Answer:**

**iv)**

```python

print(d1.keys())

```

**Answer:**

**v)**

```python

print(d1.reverse())

```

**Answer:**

---

## Unit 2: Functions and Functional Programming

### Question 2a: Recursive Functions (4 Marks)

Explain recursive functions with an example code.

**Answer:**

---

### Question 2b: Importing Modules (4 Marks)

Mention any four different ways of importing any module, library, or package in Python.

**Answer:**

1.

2.

3.

4.

---

### Question 2c: Map vs Filter (4 Marks)

Describe the differences between `map()` and `filter()` in Python.

**Answer:**

---

### Question 2d: Functional Programming Outputs (5 Marks)

What is the output of the following codes when executed separately?

**i)**

```python

numbers = [1, 2, 3, 4]

result = list(map(lambda x: x * 2, numbers))

print(result)

```

**Answer:**

**ii)**

```python

from functools import reduce

numbers = [1, 2, 3, 4]

result = reduce(lambda x, y: x + y, numbers)

print(result)

```

**Answer:**

**iii)**

```python

numbers = [1, 2, 3, 4, 5]

result = list(

    map(

        lambda x: x * 10,

        filter(lambda x: x > 2, numbers)

    )

)

print(result)

```

**Answer:**

**iv)**

```python

words = ["apple", "sky", "orange", "fly", "umbrella"]

result = list(

    filter(lambda x: x[0] in "aeiou", words)

)

print(result)

```

**Answer:**

**v)**

```python

words = ["banana", "apple", "mango"]

result = list(

    map(lambda x: x.count('a'), words)

)

print(result)

```

**Answer:**

---

### Question 2d: Student Information Program (8 Marks)

Implement a Python program to store the following details of `n` students from the user:

- SRN

- First_Name

- Last_Name

- Age

Display the **SRN and Full Name** of all students whose age is above 20.

**Answer:**

```python

# Write your program here

```

---

## Unit 3: NumPy and Pandas

### Question 3a: NumPy Functions (6 Marks)

Given:

```python

import numpy as np

```

Explain the following functions:

1. `np.linspace()`

2. `np.where()`

3. `np.reshape()`

**Answer:**

---

### Question 3b: Pandas Operations (6 Marks)

Explain the following Pandas operations with suitable examples:

1. `merge()`

2. `groupby()`

**Answer:**

---

### Question 3c: NumPy Array Operations (6 Marks)

#### Part i: Rainfall Analysis

Given:

```python

rainfall = np.array([12, 15, 8, 20, 25, 18, 10])

```

Perform the following tasks:

A. Find total rainfall.

B. Identify days with rainfall above average.

C. Find maximum rainfall recorded.

**Answer:**

```python

# Write your code here

```

#### Part ii: Stock Management

Given:

```python

stock = np.array([

    [20, 50, 10],

    [80, 30, 25],

    [15, 60, 40]

])

```

Perform the following tasks:

A. Create a reorder mask for stock below 30.

B. Replace low-stock values with reorder level 100.

C. Count low-stock items per warehouse.

**Answer:**

```python

# Write your code here

```

---

### Question 3d: Pandas DataFrame Analysis (7 Marks)

You are a data scientist at **DataVille Analytics**.

Your manager, Priya, has handed you a sales DataFrame `df` with the following columns:

- city

- product

- revenue

- units

- date

- rep

- region

#### Part i: Loading and Inspecting Data

Priya provides a CSV file and asks you to load it.

Write Python code to:

1. Load the CSV file.

2. Print the first 8 rows.

3. Print the shape of the DataFrame.

4. Print the column names.

**Answer:**

```python

# Write your code here

```

#### Part ii: Data Quality and Descriptive Statistics

Before further analysis, your manager wants to determine whether the data is clean.

Write Python code to display:

1. Number of missing values per column.

2. Data types of each column.

3. Basic descriptive statistics for numeric columns.

**Answer:**

```python

# Write your code here

```

---

## Unit 4: Data Visualization

### Question 4a: Heatmap (2 Marks)

What is a Heatmap?

**Answer:**

---

### Question 4b: Fill in the Blanks (6 Marks)

Fill in the blanks.

1. The function used to display a graph in Matplotlib is __________.

2. The __________ parameter in Seaborn is used to color data by category.

3. A __________ plot displays relationships between two numeric variables using dots.

4. Seaborn is built on top of __________.

5. Swarm plot is the combination of __________ and __________ plots.

**Answer:**

1.

2.

3.

4.

5.

---

### Question 4c: Seaborn Functionalities

Mention any four functionalities of Seaborn.

**Answer:**

1.

2.

3.

4.

---

### Question 4d: Data Visualization (7 Marks)

Given the following data:

```python

departments = [

    'Cardiology',

    'Neurology',

    'Orthopedics',

    'Pediatrics'

]

patients = [120, 80, 100, 90]

colors = [

    'lightcoral',

    'lightskyblue',

    'yellowgreen',

    'gold'

]

```

Visualize the data as per the expected output shown in the question paper.

**Answer:**

```python

# Write your visualization code here

```

---

### Question 4e: Histogram Visualization

Given the following data in a file named `data.csv`:

| Date       | Day | Store_Type | Region | Marketing_Spend | Revenue | Units_Sold | Customer_Satisfaction |
| ---------- | --- | ---------- | ------ | --------------: | ------: | ---------: | --------------------: |
| 01-01-2026 | Thu | Boutique   | North  |             949 |    5279 |        299 |                   4.1 |
| 02-01-2026 | Fri | MegaStore  | North  |             869 |    8421 |        431 |                     5 |
| 03-01-2026 | Sat | MegaStore  | East   |             237 |    4877 |        318 |                     5 |
| 04-01-2026 | Sun | MegaStore  | South  |             429 |    4883 |        274 |                   4.5 |
| 05-01-2026 | Mon | Boutique   | South  |             564 |    3420 |        178 |                     5 |
| 06-01-2026 | Tue | Boutique   | North  |             762 |    5211 |        247 |                   4.9 |
| 07-01-2026 | Wed | Boutique   | West   |             637 |    5023 |        283 |                   3.2 |

| 08-01-2026 | Thu | MegaStore | South | 975 | 7484 | 458 | 4.7 |

Write a Python program to:

1. Create a histogram for `Customer_Satisfaction`.

2. Use `bins=5`.

3. Add a title and labels.

4. Display the graph.

**Answer:**

```python

# Write your code here

```




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
