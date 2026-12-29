---
{"dg-publish":true,"permalink":"/notes/exercise-pds-functional-programming-constructs/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.522+05:30","updated":"2026-12-29T16:26:03.523+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["07.Functions"],"SubModule":["99.Exercises"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---

# Abstract
# Breakdown
# Case Studies

Practice Programs

Try solving these problems using functional programming construct such as
map, filter, reduce, zip, min, max, lambda and list comprehension. Solutions
for a few are available in this link:
https://drive.google.com/file/d/170j1jGvy4xohiT-GT5RhFf4XKNBi99VG/view?usp=drive_link

## Problem 1: Convert Strings to Integers
Given a list containing numbers represented as strings:
nums_strs = ["4", "8", "6", "5", "3", "2", "8", "9", "2", "5"]
Create a new list containing the corresponding integers.

```python
nums_strs = ["4", "8", "6", "5", "3", "2","8","9","2","5"]
print(list(filter(lambda x: int(x)%2 == 0, nums_strs)))
```

> [!output|success]+ Output · Python · 6 ms · Dec 11, 7:13 AM
>
>     ['4', '8', '6', '2', '8', '2']

## Problem 2: Find Absolute Values

Given a list of numbers:

numbers = [-2, -1, 0, 1, 2]

Create a new list containing the absolute values of all the numbers.

```python
numbers = [-2, -1, 0, 1, 2]
print(list(map(lambda x: x if x>=0 else x*-1, numbers)))
```

> [!output|success]+ Output · Python · 8 ms · Dec 11, 7:24 AM
>
>     [2, 1, 0, 1, 2]

## Problem 3: Convert Negative Numbers to Absolute Values

Given a list of numbers:

numbers = [-2, -1, 0, 1, 2]

Create a new list by converting negative numbers to their absolute values while leaving non-negative numbers unchanged.

```python
numbers = [-2, -1, 0, 1, 2]
print(list(map(lambda x: x if x>=0 else x*-1, numbers)))
```

> [!output|success]+ Output · Python · 3 ms · Dec 11, 7:27 AM
>
>     [2, 1, 0, 1, 2]

## Problem 4: Modify Even and Odd Numbers

Given a list of numbers:

numbers = [9, 12, 4, 2, 7]

Create a new list by:

Adding 1 to each even number.
Subtracting 1 from each odd number.
```python
numbers = [9, 12, 4, 2, 7]
print(list(map(lambda x: x+1 if x%2 == 0 else x-1, numbers)))

```

> [!output|success]+ Output · Python · 8 ms · Dec 11, 7:28 AM
>
>     [8, 13, 5, 3, 6]

## Problem 5: Capitalize Strings

Given a list of strings:

strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]

Create a new tuple by capitalizing each word in the list.

```python
strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]
print(tuple(map(lambda x: x.capitalize(), strings_li)))

```

> [!output|success]+ Output · Python · 9 ms · Dec 11, 7:30 AM
>
>     ('Python', 'Computational', 'Problem', 'Solving')

## Problem 6: Conditionally Capitalize Strings

Given a list of strings:

strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]

Create a new tuple by capitalizing words only if they are entirely in uppercase.

```python
strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]
print(tuple(map(lambda x: x.capitalize() if x.isupper() else x, strings_li)))

```

> [!output|success]+ Output · Python · 5 ms · Dec 11, 7:32 AM
>
>     ('Python', 'computational', 'Problem', 'solving')

## Problem 7: Remove Leading and Trailing Dots

Given a list of strings:


Create a new list by removing leading and trailing dots from each string.

```python
with_dots = ["PYTHON..", ".computational..", "..PROBLEM", "solving..", "for", "first", "ye..ar."]
print(tuple(map(lambda x: x.strip('.'), with_dots)))

```

> [!output|success]+ Output · Python · 5 ms · Dec 11, 7:33 AM
>
>     ('PYTHON', 'computational', 'PROBLEM', 'solving', 'for', 'first', 'ye..ar')

## Problem 8

strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]
Create a list of ordinal values of all the first letters of the words in a given list.

```python
strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]
print(list(map(lambda x: x[0] , strings_li)))

```

> [!output|success]+ Output · Python · 9 ms · Dec 11, 7:36 AM
>
>     ['P', 'c', 'P', 's']

## Problem 9: Convert Strings into Tuples of Characters

Given a list of strings:

strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]

Create a list containing a tuple for each string in the given list. Each tuple should contain the individual characters of its corresponding string.

```python
strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]
print(list(map(lambda x: tuple(map(lambda y:y, x)), strings_li)))

```

> [!output|success]+ Output · Python · 10 ms · Dec 11, 7:41 AM
>
>     [('P', 'Y', 'T', 'H', 'O', 'N'), ('c', 'o', 'm', 'p', 'u', 't', 'a', 't', 'i', 'o', 'n', 'a', 'l'), ('P', 'R', 'O', 'B', 'L', 'E', 'M'), ('s', 'o', 'l', 'v', 'i', 'n', 'g')]

## Problem 10: Calculate Element-wise Sum of Tuples

Given three tuples:

m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

Create a new list containing the element-wise sum of the three tuples. Consider only positions common to all three tuples.
Expected Output:
[9, 14, 18]

```python
m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)
print(list(map(lambda x,y,z:x+y+z, m1,m2,m3)))
```

> [!output|success]+ Output · Python · 7 ms · Dec 11, 7:43 AM
>
>     [9, 14, 18]

Problem 11: Combine Elements from Multiple Tuples

Given three tuples:

m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

Create a new list by combining elements from the three tuples at corresponding positions. Each element of the resulting list should be a list containing the values at that position.

Expected Output:

\[\[3, 1, 5], [5, 2, 7], [6, 3, 9]]

```python
m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)
print(list(map(lambda x,y,z:[x,y,z], m1,m2,m3)))
```

> [!output|success]+ Output · Python · 3 ms · Dec 11, 7:49 AM
>
>     [[3, 1, 5], [5, 2, 7], [6, 3, 9\|3, 1, 5], [5, 2, 7], [6, 3, 9]]

## Problem 12: Flatten Tuples by Corresponding Positions
Given three tuples:

m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

Create a single list by combining elements from the three tuples position-wise, taking one element from each tuple at a time. Ignore unmatched elements.

Expected Output:

[3, 1, 5, 5, 2, 7, 6, 3, 9]

```python
from functools import reduce
m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

#print(list(reduce(lambda x,y:list(x).extend(y), [m1,m2,m3], initial=list()))) ### This will cause an error as the return value of lis(x).xxx will be none.
## THus on the next iteration we are trying to operate on the nonetyp.e
print(list(reduce(lambda x,y: x+y, zip(m1,m2,m3)))) # This works because it creates a new copy
```

> [!output|success]+ Output · Python · 10 ms · Dec 11, 8:25 AM
>
>     [3, 1, 5, 5, 2, 7, 6, 3, 9]

## Problem 13: Concatenate Multiple Tuples into a List
#PDSRevision

Given three tuples:

m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

Create a single list containing all elements from the three tuples in their original order.

Expected Output:

[3, 5, 6, 1, 2, 3, 4, 5, 7, 9]

```python
from functools import reduce
m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

#print(list(reduce(lambda x,y:list(x).extend(y), [m1,m2,m3], initial=list()))) ### This will cause an error as the return value of lis(x).xxx will be none.
## THus on the next iteration we are trying to operate on the nonetyp.e
print(list(reduce(lambda x,y: x+y, [m1,m2,m3]))) # This works because it creates a new copy
```

> [!output|success]+ Output · Python · 3 ms · Dec 11, 8:18 AM
>
>     [3, 5, 6, 1, 2, 3, 4, 5, 7, 9]

## Problem 14: Element-wise Multiplication of Tuples

Given three tuples:

m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

Expected Output:

[15, 70, 162]

```python
m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

print(list(map(lambda x,y,z: x*y*z, m1,m2,m3))) 
```

> [!output|success]+ Output · Python · 7 ms · Dec 11, 8:28 AM
>
>     [15, 70, 162]

## Problem 15: Combine Tuples into a List of Tuples

Given three tuples:

m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

Expected Output:

[(3, 5, 6), (1, 2, 3, 4), (5, 7, 9)]

```python
m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

print(list(map(lambda x:x, [m1,m2,m3]))) 
print( [m1,m2,m3] )  ## !!! What a dumbass problem to solve
```

> [!output|success]+ Output · Python · 10 ms · Dec 11, 8:32 AM
>
>     [(3, 5, 6), (1, 2, 3, 4), (5, 7, 9)]
>     [(3, 5, 6), (1, 2, 3, 4), (5, 7, 9)]

## Problem 16: Interleave Elements from Multiple Tuples
#PDSRevision 
Given three tuples:

m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

Expected Output:

{3: 11, 1: 9, 5: 16}

```python
from functools import reduce 
m1 = (3, 5, 6)
m2 = (1, 2, 3, 4)
m3 = (5, 7, 9)

print(list(map(lambda x: {x[0]:sum(x[1:])}, [m1,m2,m3]))) ### This creates a list of dicitionaries 
## To create a dictionary with multiple k:v pairs we use tuple instead.
print(dict(map(lambda x: (x[0],sum(x[1:])), [m1,m2,m3])))
```

> [!output|success]+ Output · Python · 6 ms · Dec 11, 8:56 AM
>
>     [{3: 11}, {1: 9}, {5: 16}]
>     {3: 11, 1: 9, 5: 16}

Problem 17: Create a Tuple Containing String Lengths

Given a list of strings:

strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]

Create a tuple containing each string and its corresponding length.

Expected Output:

(("PYTHON", 6), ("computational", 13), ("PROBLEM", 7), ("solving", 7))

```python
from functools import reduce 
strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]

print(tuple(map(lambda x: (x,len(x)), strings_li)))
```

> [!output|success]+ Output · Python · 5 ms · Dec 11, 8:58 AM
>
>     (('PYTHON', 6), ('computational', 13), ('PROBLEM', 7), ('solving', 7))

## Problem 18: List Files, Directories, and File Sizes
List all files and directories in the current folder along with the size of each file.

```python
import os
def get_size_of_file(name):
	return name,os.path.getsize(name)
for i in map(get_size_of_file,os.listdir(".")):
	print(i[0],"-===>",i[1])
```

> [!output|success]+ Output · Python · 22 ms · Dec 11, 9:34 AM
>
>     Addition Rule of Probabilities - For Union of Events.md -===> 2544
>     AI Winter.md -===> 257
>     AMES Gotchas.md -===> 1279
>     Assignment - PDS - Lab 1.md -===> 2474
>     Assignment - PSD - Lab1 - Implementation-Solution.docx -===> 276911
>     Assignment - PSD - Lab1 - Implementation.py -===> 6866
>     Bayes' Theorem.md -===> 3488
>     Bernoulli Distribution.md -===> 2220
>     Binomial Distribution.md -===> 3347
>     Binomial variable.md -===> 403
>     bool datatype in python.ipynb -===> 2272
>     bool datatype in python.md -===> 892
>     BoxPlot.md -===> 614
>     Built-in IO Functions of Python.ipynb -===> 5169
>     Built-in IO Functions of Python.md -===> 2634
>     Categorical Variable.md -===> 466
>     Central Limit Theorem.md -===> 1047
>     City Wide Real Time AI Traffic Controller.md -===> 796
>     Classes in Python.md -===> 961
>     Cluster Sampling.md -===> 584
>     Code Block - Leader and  Suite.ipynb -===> 4416
>     Code Block - Leader and  Suite.md -===> 2369
>     Coefficient of Variation.md -===> 813
>     Comments in Python.ipynb -===> 6066
>     Comments in Python.md -===> 2251
>     Comparison - Bernoulli vs Binomial vs Poisson.md -===> 2858
>     Complete Exercises and Slides from Prof Sindhu.md -===> 282
>     Complete ISA for Ames.md -===> 283
>     Complex datatype in python.ipynb -===> 2407
>     Complex datatype in python.md -===> 944
>     Comprehension and Generator Expressions.md -===> 5141
>     Conditional Execution Statements in Python.ipynb -===> 5587
>     Conditional Execution Statements in Python.md -===> 2493
>     Conditional Execution Statements in Python_tmp_jupytext_14232.ipynb -===> 4513
>     Conditional Probability.md -===> 2994
>     Confidence Interval based decision making.md -===> 3365
>     Confidence Interval.md -===> 4243
>     Contingency or Joint Probability table and Marginal - Joint probabilities.md -===> 3155
>     Continuous Probability Distribution.md -===> 2117
>     Continuous Variable.md -===> 430
>     Convenience Sampling.md -===> 371
>     Correlation.ipynb -===> 3433
>     Correlation.md -===> 1854
>     Correlation_tmp_jupytext_32404.ipynb -===> 3065
>     Covariance.ipynb -===> 3071
>     Covariance.md -===> 1638
>     Cumulative Distribution Function.md -===> 1677
>     Data.md -===> 421
>     data.txt -===> 38
>     Datatypes in Python.md -===> 1637
>     Deciles.md -===> 525
>     Descriptive Statistics.md -===> 1647
>     Dictionary datatype in python.ipynb -===> 7208
>     Dictionary datatype in python.md -===> 4481
>     Discrete Probability Distribution.md -===> 2767
>     Discrete Variable.md -===> 461
>     Enumerate helper function in Python.ipynb -===> 2972
>     Enumerate helper function in Python.md -===> 1506
>     Evolution of Intelligent Systems.md -===> 2467
>     Exercise - AMES - Basic Probability and Events.md -===> 3119
>     Exercise - AMES - Bernoulli, Binomial, Poisson and Normal Distributions.md -===> 3975
>     Exercise - AMES - Descriptive Statistics.md -===> 3337
>     Exercise - AMES - Hypothesis testing - CI, p-value, test-statistic..md -===> 14225
>     Exercise - AMES - Population, Sample, Parameter and Statistic.md -===> 1546
>     Exercise - AMES - Random Variables, Mean and Variance.md -===> 2268
>     Exercise - AMES - Total Probability and Bayes' Theorem.md -===> 2792
>     Exercise - PDS - Functional Programming Constructs..md -===> 11520
>     Exercise - PDS - Medium Hard Unit 1 & Unit 2.ipynb -===> 12230
>     Exercise - PDS - Medium Hard Unit 1 & Unit 2.md -===> 4552
>     Exercise - PDS - Python Data Structure.md -===> 2196
>     Exercise - PDS - Unit2.ipynb -===> 4621
>     Exercise - PDS - Unit2.md -===> 2796
>     Exercise - PDS - Unit3.md -===> 1722
>     Exercise - PDS - Unit4.md -===> 1986
>     Expected Value of Random Variable(Probability).md -===> 955
>     Exploratory Data Analysis (EDA).md -===> 671
>     Expressions in Python.ipynb -===> 3089
>     Expressions in Python.md -===> 1511
>     F-Strings in Python.md -===> 4501
>     Float datatype in python.ipynb -===> 2267
>     Float datatype in python.md -===> 848
>     Flow Control Statements in Python.md -===> 1231
>     Foundational Rules of Probabilities.md -===> 1169
>     Functional programming constructs.md -===> 5672
>     Functional Programming in Python.md -===> 2091
>     Functions In Python.ipynb -===> 10113
>     Functions In Python.md -===> 5282
>     Functions In Python_tmp_jupytext_16460.ipynb -===> 10034
>     Garbage Collection in Python.ipynb -===> 2911
>     Garbage Collection in Python.md -===> 1505
>     Garbage Collection in Python_tmp_jupytext_29084.ipynb -===> 2748
>     Generator Functions.md -===> 2778
>     Go thorugh Slide about probability from Bhargavi.md -===> 283
>     Histogram.md -===> 746
>     Hypothesis (Inferential Statistics).md -===> 2376
>     Hypothesis Testing - Decision Making Methods.md -===> 1353
>     Hypothesis Testing.md -===> 2846
>     Identifiers in Python.ipynb -===> 4115
>     Identifiers in Python.md -===> 2411
>     Identifier_tmp_jupytext_20204.ipynb -===> 3966
>     Immortal Objects in Python.ipynb -===> 4675
>     Immortal Objects in Python.md -===> 2116
>     Independent Probabilistic events.md -===> 897
>     Inferential Statistics.md -===> 902
>     int datatype in python.ipynb -===> 2287
>     int datatype in python.md -===> 902
>     Interquartile Range.md -===> 935
>     Interval Estimation.md -===> 780
>     Judgemental or Purposive Sampling.md -===> 404
>     Kurtosis.ipynb -===> 3939
>     Kurtosis.md -===> 2630
>     Lambda Functions in Python.ipynb -===> 6945
>     Lambda Functions in Python.md -===> 3083
>     Lambda Functions in Python_tmp_jupytext_28520.ipynb -===> 5761
>     Left Tailed Test.md -===> 989
>     List Comprehension in Python.ipynb -===> 3941
>     list datatype in python.ipynb -===> 8305
>     list datatype in python.md -===> 4367
>     LLM Based Brain Simulation.md -===> 783
>     Look at the additional slides shared on AMES.md -===> 344
>     Loop Control Statements in Python.ipynb -===> 5707
>     Loop Control Statements in Python.md -===> 2405
>     Looping constructs in Python.ipynb -===> 4266
>     Looping constructs in Python.md -===> 2046
>     Make a list of functions of list, sets... etc similar to strings..md -===> 405
>     Mean.md -===> 1338
>     Measure of Association.md -===> 683
>     Measure of Central Tendency.md -===> 645
>     Measure of Data Distribution.md -===> 627
>     Measure of Distribution Shape.md -===> 0
>     Measure of Position.md -===> 623
>     Measure of Variability.md -===> 630
>     Median.md -===> 1757
>     Mode.md -===> 1045
>     Mtech  Session Links.md -===> 316
>     Multiplication Rule of Probabilities - For Joint Events.md -===> 2232
>     Mutually Exclusive Events in Probability.md -===> 1166
>     Name Mangling.md -===> 1071
>     Nominal variable.md -===> 417
>     Non Probabilistic Sampling.md -===> 811
>     Non-Primitive Datatypes in Python.md -===> 1349
>     NoneType datatype in python.ipynb -===> 2180
>     NoneType datatype in python.md -===> 832
>     Normal Distribution.md -===> 4175
>     Normal Table.md -===> 1027
>     Numeric Variable.md -===> 484
>     Object Mutability.ipynb -===> 5539
>     Object Mutability.md -===> 1948
>     Objects in Python.ipynb -===> 3803
>     Objects in Python.md -===> 1762
>     Objects in Python_tmp_jupytext_11488.ipynb -===> 4176
>     Odds of Probabilitic Event.md -===> 1304
>     Operators in Python.ipynb -===> 19830
>     Operators in Python.md -===> 11306
>     Operators in Python_tmp_jupytext_29932.ipynb -===> 19356
>     Operators in Python_tmp_jupytext_30480.ipynb -===> 19830
>     Operators in Python_tmp_jupytext_7164.ipynb -===> 19785
>     Ordinal Variable.md -===> 558
>     Outliers.md -===> 1382
>     Parameter.md -===> 408
>     PDS Gotchas.md -===> 784
>     Percentiles.md -===> 624
>     Piechart.md -===> 0
>     Point Estimate.md -===> 1376
>     Poisson Distribution.md -===> 4312
>     Population.md -===> 603
>     Prepare for the AMES ISA.md -===> 283
>     Primitive Datatypes in Python.ipynb -===> 2069
>     Primitive Datatypes in Python.md -===> 1153
>     Probabilistic Event.md -===> 831
>     Probabilistic Sampling.md -===> 613
>     Probability Distribution of a Random Variable.md -===> 1857
>     Probability of an event in Random Experiment.md -===> 1258
>     Probability Rules for Compound Events.md -===> 1346
>     Probability value based decision making.md -===> 4550
>     Programming Paradigms.md -===> 1411
>     Proportions (Statistics).md -===> 1339
>     Python - Introduction.ipynb -===> 2957
>     Python - Introduction.md -===> 1560
>     Python Interpreter - Operational Modes.md -===> 1205
>     Python Interpreter.ipynb -===> 5530
>     Python Interpreter.md -===> 2877
>     Python keywords.ipynb -===> 3560
>     Python keywords.md -===> 1729
>     Python Magic Methods.md -===> 1104
>     Qualitative Data.md -===> 419
>     Quantitative data.md -===> 418
>     Quartiles.md -===> 558
>     Quota Sampling.md -===> 536
>     Random or Probabilistic Experiment.md -===> 777
>     Random Variable in Probability.md -===> 1724
>     Range - Helper Function in Python.ipynb -===> 3237
>     Range - Helper Function in Python.md -===> 1450
>     Range Datatype in python.ipynb -===> 3771
>     Range Datatype in python.md -===> 1299
>     Range.md -===> 819
>     Recursive Functions in Python.ipynb -===> 2528
>     Recursive Functions in Python.md -===> 1236
>     Resampling.md -===> 712
>     Review PDS Sample ISA and ESA Question papers.md -===> 257
>
> *… 60 more lines*

## Problem 19: Extract Unique Letters from Strings

Given a list of strings:

strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]

Get the unique letters from each word and make them into a string. The order of letters can be ignored.

Expected Output (as shown in the image):

['NHYPTO', 'oitahnumcpl', 'BEPLMRO', 'solving']

```python
from functools import reduce 
strings_li = ["PYTHON", "computational", "PROBLEM", "solving"]

## print(list(map(lambda x:str(set(map(lambda y: y, x))) , strings_li)))
print(list(map(lambda z: (reduce(lambda x,y: x if y in x else x+y, z)), strings_li)))
```

> [!output|success]+ Output · Python · 6 ms · Dec 11, 9:20 AM
>
>     ['PYTHON', 'computainl', 'PROBLEM', 'solving']

## Problem 20: Calculate the Sum of Digits

Find the sum of the digits of a number entered by the user
```python
num = ""
while num.isdigit() == False:
	num = input("Enter a number:")
else:
	print(f"Sum of digits of {num} is {reduce(lambda x,y: int(x) + int(y), num)}")
```

> [!output|success]+ Output · Python · 4.51 s · Dec 11, 9:30 AM
>
>     Enter a number:6678
>     Sum of digits of 6678 is 27

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
