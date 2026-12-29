---
{"dg-publish":true,"permalink":"/notes/session-pds-03/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.264+05:30","updated":"2026-12-29T16:26:03.265+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["100.SessionNotes"],"SubModule":null,"Status":["TODO"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null,"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---


Generator

- Functions that Generates numbers in arithmetic progression.
- Two ways to go about Generator
  - Generator Functions
  - Gives a lazy object
  - uses yield instead of return
  - next() function gives the next yield

```python
def myfun():
  print("mygen func")
  return 1
  return 2 ## ignored
  return 3 ## ignored
def mygen():
  print("mygen func")
  yield 1 ## returns from here when called first time
  yield 2 ## returns from here when called second time
  yield 3 ## returns from here when called third time
print(myfun() )
print(myfun() )
print(myfun() )
print(mygen() )  ## Give the lazy iterator object - logic is stored but not numbers are created
print(mygen() )
print(mygen() )
iter = mygen()
print(next(iter))
print(next(iter))
print(next(iter))
print(next(iter))  ## Results in stopIterator

```

```python
def mygen():
  for i in range(4):
    yield i
iter = mygen()
print(next(iter))
print(next(iter))
lst1 = list(iter) ## create the list of UNITERATED values of Generator function
print(list1)
```

- Generator object via Expressions
  - Generates an eager iterator as opposed to lazy iterator of generator function
  - Uses same syntax as comprehension
  - lazy
  - Generator use () as opposed to comprehension which used []

```python
g = (i+1 for i in [2,3,4,5,6])
print(g)
print(next(g))
print(next(g))
print(next(g))

print()
#### comprehension with conditions
g = (i+1 for i in [2,3,4,5,6] if i%2 == 0)
for k in g :
  print(k)
```

# Functional programming and file handling

Imperative paradigm

- Line by line execution

Procedural paradigm

- Group of code into blocks of code under a name.
- Call the procedure to execute the blocks
- Emphasis on how to do certain thing - i.e process or procedure

Functional programming paradigm

- Focus on "What has to be done" or results over "how it is to be done""
- Implementation details are abstracted away in this framework
- Constructs of Functional programming paradigm
  - map
  - reduce
  - accumulate
  - filter
  - zip
  - max
  - min
  - comprehension
  - lambda
- The constructs wont modify the inputs at all.

## map function

- Builtin function
- Takes any number of iterable as input arg
- Same operation is applied/applicable to all the elements
- Number of elements in Output iterable numbers == number of element in inputs iterable numbers
- Returns a lazy iterable
- The function that is passed to the map should have exactly same number of arguments as the number of iterables passed to the map function

### Syntax

map is an builtin function that
map(function, iterable , / , *iterables, strict=False)

- function : mapping logic function
- iterable : iterable object

```python
def incr(x):
  return x + 1

li = [1,2,3,4,5]
mpd = map( incr, li)

print(mpd)
print(list(mpd))
print(list(mpd))

```

## Lambda function

- Anonymous function created using keyword lambda
- Generally encodes a brief logic

### Syntax

lambda arg1, arg2..argn : expression

Example of lambda

```python
m = map( lambda x:x+1 , [1,2,3,4])
print(m)
print(list(m))
```

## filter function

- Builtin function
- Takes any number of iterable as input arg
- Same operation is applied/applicable to all the elements
  - Only those elements matching the criteria (true value of callback function) given in the input function is kept
- Number of elements in Output iterable numbers <= number of element in inputs iterable numbers
- Returns a lazy iterable
- The input function take the same number of args as that of filter function

Example

```python
f = filter( lambda x: x>0, [-5, 1, -2, 3, 4, -2])
print(f)
print(list(f))
```

```python
f = filter( lambda x: len(x)>4, ["Hello", "My", "bad", "World"])
print(f)
print(list(f))
```

## reduce function

- imported from functools package
- reduces the whole iterable to 1 element
- Takes ONLY one iterable as input arg
- Callback function
  - Takes 2 args
  - returns 1 element
- Callback invocation
  - reduce calls callback with first two elements on first pass, and with output of previous callback and next element
  - incase of init value given the first invocation is with init and first element
- Number of elements in Output iterable numbers <= number of element in inputs iterable numbers
- Returns a lazy iterable
- The input function take the same number of args as that of filter function

Example

```python
from functools import reduce
## Greatest element of the list
r = reduce( lambda x,y: x if x > y else y, [-5, 1, -2, 3, 4, -2])
print(r)
```

## zip function

- builtin
- inputs - multiple iterable.
- output - single iterable. Lazy iterable.
- creates iterable of tuples - each ith tuple is the combo of ith element of the input iterables.
- only zips till the shortest of the all the input iterables

- NOTE: can also be used to unzip the zipped object - creates zipped object

```python
l1 = (1,2,3)
l2 = (3,4,5)
l3 = (6,7,8,9)
z = zip(l1,l2,l3)
print(z)
print(list(z))

z = zip(l1,l2,l3)
print(list(map(sum,z)))

###### UNZIPPING ########
z = zip(l1,l2,l3)
uz = zip( * z)
print(list(uz))

```

## zip_longest function

- same as zip with following change
  - zips till the longest of the all the input iterables
  - take None as the elements of iterables with lesser lengths.

```python
l1 = (1,2,3)
l2 = (3,4,5)
l3 = (6,7,8,9)
z = zip(l1,l2,l3)
print(z)
print(list(z))

z = zip_longest(l1,l2,l3)
print(list(map(sum,z)))
```

## Accumulate function

- imported from itertools package
- Accumulates the output of each successive invocation of callback in an iterable list
- Takes any number of iterable as input arg
- Outputs iterable with the same number of elements as inputs
- Callback function
  - Takes 2 args
  - returns 1 element
- Callback invocation
  - reduce calls callback with first two elements on first pass, and with output of previous callback and next element
  - incase of init value given the first invocation is with init and first element
- Number of elements in Output iterable numbers <= number of element in inputs iterable numbers
- Returns a lazy iterable
- The input function take the same number of args as that of filter function

Example

```python
from functools import reduce
## Greatest element of the list
r = reduce( lambda x,y: x if x > y else y, [-5, 1, -2, 3, 4, -2])
print(r)
```

# comprehensions

- short hand way operating on the iterables
  - list
  - set
  - dictionary

- syntax
  - List comprehension
    [ expr for element in iterable condition]
  - List comprehension
    { expr for element in iterable condition }
  - dictionary comprehension
    { key:value for element in iterable condition }

Example

```python
print([i+1 for i in [1,2,4,5,6,7,8] if i % 2 ]) ## List  comprehension
print({i+1 for i in [1,2,4,5,6,7,8] }) ## Set comprehension
print({i:i*i for i in [1,2,4,5,6,7,8] }) ## dictionary comprehension

```

# Exercises

create a list of int strings given string list

```python
list_str_num = ["1","2","3"]
list_num = [int(i) for i in list_str_num]
print(list_num)
```

List of Aboslute values

```python
l1 =  [-2,1,-3,-5,0]
l2 = list(map( lambda x: x if x > 0 else -1*x, l1))
print(l2)
```

List of Absolute values only for the negative values only

```python
l1 =  [-2,1,-3,-5,0]
l2 = list(filter( lambda x:  if x < 0, l1))
l3 = list(map( lambda x: -1*x, l2))
print(l3)
```

Create a new tuple by capitalizing the words in the list if the word is in upper case

```python
l1 = ["PYTHON", "compute", "PROB", "Solving"]
f  = filter(lambda x:x.isupper(), l1)

print(tuple(map(lambda x:x.capitalize(), f)))

```

# TODO rest of the exercises <https://drive.google.com/drive/folders/18tI8yQBznMCbzwGO4NDWVYHnBTFHGr4Q?usp=drive_link>

# TODO <https://drive.google.com/file/d/1snx0t0ajwpHQQj4KkBA_w8WlqpYWsy6C/view?usp=sharing>

# 1

inventory = [ [10, 0, 25], [5, 15, 0], [20, 8, 12, 90]]
Write a Python program using list comprehension to:

1. Flatten the entire inventory into a single list.
   #EO: [10, 0, 25, 5, 15, 0, 20, 8, 12, 90]

```python
inventory = [ [10, 0, 25], [5, 15, 0], [20, 8, 12, 90]]
print ( [ y for x in inventory for y in x ])

```

1. Remove all zero quantities.
   #EO: \[\[10, 25], [5, 15], [20, 8, 12, 90]]

```python
inventory = [ [10, 0, 25], [5, 15, 0], [20, 8, 12, 90]]
print( [x for x in inventory])
print( [[ y for y in x if y!=0] for x in inventory])
```

# 2

A parking facility records vehicle registration numbers:

# vehicles = ["Ka01AB1234", "KA03CD5678", "TN05EF1234","KA02GH7890", "MH04IJ2345"]

Using list comprehension:

1. Extract vehicles registered in Karnataka (registration begins with "KA").case insensitive
   #EO: ['Ka01AB1234', 'KA03CD5678', 'KA02GH7890']
2. Extract the last four characters of every registration number.
   #EO: ['1234', '5678', '1234', '7890', '2345']

```python
vehicles = ["Ka01AB1234", "KA03CD5678", "TN05EF1234","KA02GH7890", "MH04IJ2345"]
print ( [x[-4::] for x in vehicles] )
```

1. Create a list containing the unique state codes of all vehicles in upper case.Assume first two letters
   are state codes
   #EO: ['MH', 'KA', 'TN']

```python

vehinputcles = ["Ka01AB1234", "KA03CD5678", "TN05EF1234","KA02GH7890", "MH04IJ2345"]
print(list({x[0:2:].upper() for x in vehicles}))
```

1. Extract the list of registration numbers ending with "1234".
   #EO: ['Ka01AB1234', 'TN05EF1234']

```python
vehicles = ["Ka01AB1234", "KA03CD5678", "TN05EF1234","KA02GH7890", "MH04IJ2345"]
print ( [x for x in vehicles if x[-4::] == "1234" ])

```

# 4. An organization maintains employee records in a nested dictionary

employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 102: {"name": "Anu", "dept": "ECE", "salary":
60000}, 103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 104: {"name": "Meena", "dept": "ISE",
"salary": 52000}, 105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
Using functional programming constructs, do the following.
a. Extract names of employees belonging to CSE in a list

# EO: ['Ravi', 'Raj', 'Kiran']

```python
employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 102: {"name": "Anu", "dept": "ECE", "salary":
60000}, 103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 104: {"name": "Meena", "dept": "ISE",
"salary": 52000}, 105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
print([employees[x]["name"] for x in employees if employees[x]["dept"] == "CSE"])

```

b. Extract employees earning more than ₹50,000 in a list.

# EO: ['Anu', 'Raj', 'Meena']

```python
employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 102: {"name": "Anu", "dept": "ECE", "salary":
60000}, 103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 104: {"name": "Meena", "dept": "ISE",
"salary": 52000}, 105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
print([employees[x]["name"] for x in employees if employees[x]["salary"] > 50000])

```

c. Generate a dictionary containing employee IDs and salaries.

# EO: {101: 45000, 102: 60000, 103: 75000, 104: 52000, 105: 38000}

```python
employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 102: {"name": "Anu", "dept": "ECE", "salary":
60000}, 103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 104: {"name": "Meena", "dept": "ISE",
"salary": 52000}, 105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
print({x:employees[x]["salary"] for x in employees})

```

d. Increase the salary of CSE employees by 10%, retaining other salaries unchanged. Create a revised
dictionary containing id as the key and (name, salary) as the value
EO: {101: ('Ravi', 49500.0), 102: ('Anu', 60000.0), 103: ('Raj', 82500.0), 104: (‘Meena’, 52000), 105:

```python
employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 102: {"name": "Anu", "dept": "ECE", "salary":
60000}, 103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 104: {"name": "Meena", "dept": "ISE",
"salary": 52000}, 105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
print({  x: (employees[x]["name"], employees[x]["salary"])   if employees[x]["dept"] != "CSE"   else (employees[x]["name"], employees[x]["salary"]*1.1)   for x in employees })

```

('Kiran', 41800.0)}
e. Extract names containing more than four characters in a list
EO: ['Meena', 'Kiran']

# Command line arguments

- Arguments passed while invoking the program at the command line
- can be accessed via sys.argv fucniton.

```python
import sys
print ( sys.argv)

s=0
for i in sys.argv[1:] :
  s += int(i)

print(s)
```

# File handling

file types.

- Text file : human readable.
  - csv
  - txt
  - json
  - python code
- binary files : machine readable

Python modes of opening file.

- r : read only
- w : write to the new file
- a : Append to the existing file

## Syntax file opening

fileref = open(filename, mode)

```python
fr = open("data.txt","r")
print(fr)
print(type(fr))
```

## reading file

Used for reading from the field

Ways to read file.

- read() - reads all of the content of the function or the given number of bytes.
- readline() - Reads a data until after it encounters \n or \r\n and subsequent invocation carries off from where it left off on the previous call
- readlines() - Reads all lines of the file as list of lines.

read(file_reference,)

```python
fr = open("data.txt","r")
print(fr.read())

```

```python
fr = open("data.txt","r")
print(fr.readline())
print(fr.readline())
```

```python
fr = open("data.txt","r")
print(fr.readlines())
```

fr is an iterator

```python
fr = open("data.txt","r")
for i in fr :
  print(i)
```
