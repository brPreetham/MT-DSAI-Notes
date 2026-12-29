---
{"dg-publish":true,"permalink":"/notes/exercise-pds-unit2/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.565+05:30","updated":"2026-12-29T16:26:03.566+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["07.Functions"],"SubModule":["99.Exercises"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null,"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

Unit 2:
2a.Explain Recursive functions with an example code. – 4 Marks
- Recursive function call itself recursively. 
- Two parts the function.
	- Base Case  or Exit criteria. 
	- Recursive Case. 
- It is important that the exit criteria is worked out with care or recursionerror once the recursion reach certain depth.
-
- Example
```python
def factorial( n ) :
	if ( n == 0 ):
		return 1
	return  n * factorial(n-1)
```

2b. Mention any four different ways of importing any module/library/package. – 4 Marks
- import numpy 
- import numpy  as np
- from functools import reduce
- from functools import reduce as rd

2c. Describe the differences between map and filter in python – 4 Marks
What they does
- Map transforms each item in the input list to another value using the rule provided
- Filter outputs the list of the items from the given list which match a certain condition. 
Which package
- Map is from builtin  package
- filter  is from builtin package
Retruns 
- Filter object vs map obeject.

2d. What is the output of below codes when executed separately?- 5 marks
i) #
numbers = [1,2,3,4]
result = list(map(lambda x: x*2, numbers))
print(result)

[2,4,6,8]

ii) #
from functools import reduce
numbers = [1,2,3,4]
result = reduce(lambda x,y: x+y, numbers)
print(result)

10

iii) #
numbers = [1,2,3,4,5]
result = list(map(lambda x:x*10,filter(lambda x:x>2,numbers)))
print(result)

[3,4,5]

iv) #
words = ["apple","sky","orange","fly","umbrella"]
result = list(filter( lambda x:x[0] in "aeiou", words]))
print(result)

["apple","orange","umbrella"]

v) #
words = ["banana","apple","mango"]
result = list(map(lambda x:x.count('a'),words))
print(result)

[3,1,1]

2d.Implement a Python program to store the details(SRN, First_Name, Last_Name, Age) of n students
from the user. Display the SRN and Fullname of all students whose age is above 20 – 8 Marks

```
n = int(input("Enter the number of records:"))
l1 = []
for i in range(n) :
	srn = input("Enter SRN : ")
	Fn = input("Enter First Name : ")
	Ln = input("Enter Last Name :" )
	Ag = int(input("Enter  Age: "))
	record = {"SRN":srn, "FN":Fn, "LN":Ln, "Age":Ag }
	l1.append( record )
for record in l1 :
	if (record["Age"]  > 20 ) :
		print(record)
```

---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
