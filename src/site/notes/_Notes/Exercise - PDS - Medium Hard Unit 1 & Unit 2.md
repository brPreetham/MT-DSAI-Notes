---
{"dg-publish":true,"permalink":"/notes/exercise-pds-medium-hard-unit-1-and-unit-2/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.533+05:30","updated":"2026-12-29T16:26:03.534+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["06.Flow Control"],"SubModule":null,"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null,"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

Q1.
What is the output? 
li = [12,89,67,56] 
for j in li: 
	j = j + 5 
print(li, j)

A. [17, 94, 72, 61] 61
B. [12, 89, 67, 56] 61
C. [5, 5, 5, 5] 10
D. Error
Answer : B


Q2.
What is the output?
li = [12,89,67,56] 
for i in range(len(li)): l
	i[i] = li[i] + 5 
print(li)

A. [17, 94, 72, 61]
B. [12, 89, 67, 56]
C. [5, 5, 5, 5]
D. Error
Answer: A 

Q3.
What is the output of below code? 
def compare(*args): 
	return args 
print(compare(10,20,13)[1])

A. 10
B. 20
C. Error
D. (10,20,13)
Answer: B

Q4.
What gets printed? 
def compare(p, q='hello'): 
	return p > q 
print(compare('zebra'))

A. True
B. False
C. Error
D. None
Answer: A

Q5.
What is stored in d after executing the below expressions. 
d = { } 
d[1] = 100 
d[1] = 200 
print(d)

A. {1:100, 1:200}
B. {1:200}
C. {1:[100,200]}
D. Error
Answer: B

Q6.
How many times the condition is checked in if ? 
li = [88, 67, 90, 110, 70, 12] 
if i % 10 == 0: 
	print(i)

A. 6 times
B. Code results in Error
C. Only once
D. 90 110 70
Answer: c

Q7.
What is the output? 

```python
def f1(): 
	global a 
	a = 200 
a = 100 
f1() 
print(a)
```

A. 100
B. 200
C. Error
D. None
Answer : B


Q8.
What is the output?

```python
def modify(li_new): 
	li_new[1] = 100 
li= [1,2,5]
modify(li) 
print(li)
```

A. [1,2,5]
B. [1,100,5]
C. [100,2,5]
D. Error
Answer : B

Q9.
What is the output? 
s = 'Python 123 AI 56' 
count = 0 
for ch in s: 
	if ch.isdigit(): count += 1 
print(count)
A. 2
B. 3
C. 5
D. 8

Answer: C

Q10.
What is the output? 
```python
def compare(*args, **k):
	print(type(args))
	print(type(k)) 
compare(2,3,p=5)
```
A. list dict
B. tuple dict
C. tuple tuple
D. Error
Answer : B

Q11.
What is the output? 

```python
li = [12,89,67,56,90,5]
print(li[6:1:-1])

```

A. [5,90,56,67]
B. []
C. [5,90,56,67, 89]
D. [90,56,67]
Answer: A

Q12.
What is the output of below code when executed in batch mode?
```python
r = range(2,11)
iterator = iter(r)
list(iterator)
print(next(iterator))
```

A. [2 3 4 5 6 7 8 9 10]
B. StopIteration
C. 10
D. 2
Answer : B

Q13.
What is the output? 
```python
d = { }
words =['apple','banana','apple']
for word in words: 
	if word not in d: 
		d[word] = 0
	d[word] += 1
print(d)
```
A. {'apple':1,'banana':1}
B. {'apple':2,'banana':1}
C. {'apple':2}
D. Error
Answer: B


Q14.
What is the output? def 
```python
def compare(p, q, *args):
	return (args+(1,))	print(compare(10,20,70,67,90))
```

A. (10,20,70,67,90, 1)
B. (70,67,90, 1)
C. 67
D. Error
Answer 

Q15.
What is the output? li = (12,[89,67],56)
for i in li:
if type(i) == list:
i = i + [90]
print(li)
A. (12,[89,67,90],56)
B. (12,[89,67],56)
C. Error
D. [12,90,56]

Answer: B

Q16:
What is the output ?
def f(a, b = []):
b.append(a)
print(b)
f(70)
f([100, 200],[300, 400])
f(50)
A.
[70]
[300, 400, [100, 200]]
[50]
B.
[70]
[300, 400, [100, 200]]
[70, 50]
C.
[70]
[300, 400, 100, 200]
[70, 50]
D.
[70]
[300, 400, 100, 200]
[50]
Answer: B

Q17:
What is the output ?
```python
print(bool([ ]))
```
A. False
B. None
C. True
D. bool
Answer: A

Q18.
Which statement correctly explains the difference between #1 and #2 python statements related to lists in python? x += [4,5] #1 and x = x + [4,5] #2 A. Both always create new list objects.
B. '+=' modifies the existing list object in-place, while 'x = x + [...]' creates a new list object and rebinds the reference.
C. '+=' works only for tuples.
D. There is no difference between them.
Answer: B

Q19.
Which statement about Python variable scope is TRUE?
A. There is no block scope in python.
B. Variables declared inside functions become inaccessible outside the function.
C. Using the 'global' keyword allows modifying a global variable inside a function.
D. Using a ‘global’ keyword, yu can create global variable within the function.
E. All of these

Answer: C

Q20.
Which statement best describes deep copy in Python?
A. It recursively copies all nested objects.
B. It creates independent memory for first level nested objects.
C. All mutable objects are shared .
D. All of these
Answer : A




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
```
