---
{"dg-publish":true,"permalink":"/notes/session-pds-04/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.267+05:30","updated":"2026-12-29T16:26:03.268+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["100.SessionNotes"],"SubModule":null,"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---


BASIC IO

## Input to program

### Command line argument

#### sys.argv

#### argparse

### input function

### File handling

#### Opening a file

- Using open() built-in function.
- returns a file reference

#### Closing a file

- use fp.close() to close

#### File opening Modes

| mode      | mnemonic | function       |
| --------- | -------- | -------------- |
| readonly  | "r"      | fp @ beginning |
| writeonly | "w"      |                |
| append    | "a"      |                |

- "r" readonly
  - writing not allowed in this mode
- "w" write-only
  - creates the file if not existing
  - Empties the content of existing file completely
  - Can NOT read from files
    - Trying to read will throw an exception
- "a" append
  - Opens the existing file
  - File pointer points to end of file
- "r+" read
  - file should be exisitng or exception
  - allows for read and write
  - Point points to the beginning
- "w+" read
  - allows for read and write
  - File created if not existing
  - Point points to the beginning?

#### Reading

- fr.read()
  - entire content is read in one shot
  - returns string
- fr.readline()
  - reads next line starting from first line
  - returns string
  - paired with string strip function to get rid of \n at the end
- fr.readlines()
  - reads all the lines in the file in one shot
  - returns list of string
  - paired with string strip function to get rid of \n at the end

#### writing

- fp.write(str)
  - Takes a string argument.
- fp.writelines(str)
  - Takes iterable of string type element (and single string is such iterable)
  - Writes each item of the iterable to the file without any whitespace chars in between
  - fp.writeline("Hello")
  - fp.writeline(["Hello","world","how","are","you?"]) --> Helloworldhowareyou.

```python
### read a file with numbers separated by whitespace and line
### Sum the numbers and output sum
### Write the even number into a separate file.
fp = open("../_Attachments/data/numbers.txt","w")
print("1 2 3 ", file=fp)
print("5 10 3 ", file=fp)
print("15 10 13 12", file=fp)
fp.close()
fp = open("../_Attachments/data/numbers.txt","r")
lines = fp.read()
fp.close()
numbers = lines.split()
nums = [ int(x) for x in numbers ]
evennums = [ int(x) for x in numbers if int(x) % 2 == 0 ]
print(f"Sum of numbers {sum(nums) = }")
fp = open("../_Attachments/data/evennumbers.txt","w")
for x in evennums:
    print(x,end=" ", file=fp)
fp.close()
```

- print() - with file kw argument
  - By default writes to standard output
  - Writing to file with kwarg file=fp
  - print(... file=fp)
  - Preferred approach over write
  - Takes non-string arguments and formatting is supported.

#### Seeking the file pointer

- fp.seek(cookie, whence=0)
  - repositions the file rw pointer to new position.
  - w.r.t to "whence" position rw point "cookie" (offset) bytes away
  - fp.seek(0,0) - resets the rw ptr to beginning.
  - whence values
    - SEEK_SET - beginging of file
    - SEEK_CUR - Current rw ptr
    - SEEK_END - End fo the file.

#### standard operation mode - with

- with block automatically handles the closure of the function
- Standard way of handling the file in python

```python
with open("../_Attachments/data/evennumbers.txt","r") as fp:
  content = fr.read()
  print(content)
  print(fr.closed)
print(fr.closed)
```

#### working with CSV files

- Python provides special functions to deal with CSV file.
- inbuilt module "csv"
- open the file and provide pointer to csv.reader(fp) function
- csv.reader() gives you a iterator object with items for each line of CSV file
- csv.reader()[0] --> header row.
- csv.DictReader()
  - Maps the column to individual col header.
  - Makes a dictionary for each row with key with col header
  - creates a iterable of dictionaries of every row.

```python
import csv
### get the mathces played per city
from collections import defaultdict
with open("../_Attachments/data/matches.csv","r") as fp:
  iplDict = csv.DictReader(fp)
  cityCount = defaultdict(int)
  for match in iplDict :
     cityCount[match["city"]] +=1

print (cityCount)

with open("../_Attachments/data/cityMatchCount.csv","w",newline="") as fp:
 writer = csv.writer(fp)
 writer.writerow(["City","MatchCount"])
 for x in cityCount:
  writer.writerow([x,cityCount[x]])
```

## Namespace

- List of names of the module/package names that the program can work with.
- import can be used to add packages to the namespace
- dir() function provide the list of names in the Namespace available for my program.

## Modules and Packages

Module is python source **file** handling a set of related functions
Package is set of related modules ... may be a folder of source files.
Ex: matplotlib --> Package module inside matplotlib -->pyplot.py

Three types

- System defined.
  - comes with python installation.
  - ex: builtin, sys
- User defined module
  - written by the programmer himself.
- Third party moduels
  - written by 3rd parties.
  - to be installed via pip into the system.
  - about 165k modules are available for python
  - ex; seaborn, numpy,panda,sklearn,tensorflow

- importing modules
  - When module is imported in another module. **package** folder gets created and within which the compiled version of imported module is placed
  - Once module is imported the compiled version is loaded in the memory and further changes to the source of the module will not affect the imported module.
  - reload() function will cause the module to be re-imported again.
  - all the code outside of functions (runnables) will be executed when module is imported.
    - Modules generally do not have runnable statement and they only have functions.
    - how about initialization code.
    - But when we need to have to testing runnables in module and still do not want to execute the runnables on import.
      - dunder functions or attribute can be used. \_\_name\_\_
    - This special dunder attribute evaluates --> module name if executed in the module or \_\_main\_\_ if executed in main/calling program

    ```
    if __name__ =="__main__"
     dotestcode

    ```

- Any function or global variable in module starting with _ will be treated as private to the module and not available to importing file/module

- Importing modules containing the same function names.
  - lets assume module a and b both with function f1()
  - import a , import b ... will both store the a and b in namespace
  - from a import _, from b import_ ... will import both f1() into namespace but the second import will overwrite second one.
  - use from a import f1 as af1 -- create aliases to avoid name clash

## numpy

- numerical python third party module
- provide similar function as that of list
- The concept of array is the heart of numpy
- numpy array - contiguous list of same kind of data
  - homogeneous element types.
- numpy has its own set of types.
  - python datatpes is a collection of data + operation => Object. ===> Overhead when handling large amount data.
  - numpy datatypes doesn't have overhead and hence faster
    - unique datatype without object overhead.
    - array is a contiguous set of same type of data

- installing.
  - pip install numpy
- importing.
  - import numpy as np

```python
import numpy as np
a1 = np.array([1,2,3,4,5])
print(a1)
print(type(a1))
```

> [!output|success]+ Output · Python · 255 ms · Dec 12, 12:45 PM
>
>     [1 2 3 4 5]
>     <​class 'numpy.ndarray'>

```python
import numpy as np
a1 = np.array(["1",2,3,4,5]) ## All other swill be converted to string
print(a1)
print(type(a1))
```

> [!output|success]+ Output · Python · 9 ms · Dec 12, 12:46 PM
>
>     ['1' '2' '3' '4' '5']
>     <​class 'numpy.ndarray'>

- memory efficiency w.r.t list

```python
import numpy as np
import sys
anp = np.array([1,2,3,4,5])
al = list([1,2,3,4,5])
print(f"List size {sys.getsizeof(al)} \n Size of np arrya {sys.getsizeof(anp)}")
print(f"List size {reduce(lambda x,y: x+y,sys.getsizeof(al)} \n Size of np arrya {sys.getsizeof(anp)}")  ### TOODO : list size should also accomodate the sum of sizes of the referenced elements.
```

> [!output|success]+ Output · Python · 8 ms · Dec 12, 12:51 PM
>
>     List size 104
>      Size of np arrya 152

- Array size is fixed when it is created - Immutability of np array
  - when appending a new element --- np creates an new array to accomodate the new element and copies existing data to it.
- Indexing and slicing is allowed.

### functions / attributes

- shapes
  - a1.shape -> give rows and columns
- dtype
  - a1.dtype -> type of elements stored
- size
  - a1.size -> number of elements in the array
- nbytes
  - a1.nbytes -- memory consumed by elements of the array.

```python
import numpy as np
a1d = np.array([1,2,4,5])
a2d = np.array([[1,2,4,5],[3,4,5,6]])
print(f"Dimension : { a1d.ndim = }")
print(f"Dimension : { a2d.ndim = }")

print(f"Size : { a1d.size = }")
print(f"Size : { a2d.size = }")

print(f"dtype : { a1d.dtype = }")
print(f"dtype : { a2d.dtype = }")

print(f"Storage  : { a1d.nbytes = }")
print(f"Storage : { a2d.nbytes = }")

```

> [!output|success]+ Output · Python · 6 ms · Dec 12, 1:09 PM
>
>     Dimension :  a1d.ndim = 1
>     Dimension :  a2d.ndim = 2
>     Size :  a1d.size = 4
>     Size :  a2d.size = 8
>     dtype :  a1d.dtype = dtype('int64')
>     dtype :  a2d.dtype = dtype('int64')
>     Storage  :  a1d.nbytes = 32
>     Storage :  a2d.nbytes = 64

```python
import numpy as np
ar = np.arange(2,10,2)
print(ar)

alsp = np.linspace(2,10,20)
print(alsp)
```

> [!output|success]+ Output · Python · 5 ms · Dec 12, 1:17 PM
>
>     [2 4 6 8]
>     [ 2.          2.42105263  2.84210526  3.26315789  3.68421053  4.10526316
>       4.52631579  4.94736842  5.36842105  5.78947368  6.21052632  6.63157895
>       7.05263158  7.47368421  7.89473684  8.31578947  8.73684211  9.15789474
>       9.57894737 10.        ]

```python
import numpy as np
a = np.full((2,3),3.5)
print(a)
```

> [!output|success]+ Output · Python · 4 ms · Dec 12, 1:17 PM
>
>     [[3.5 3.5 3.5]
>      [3.5 3.5 3.5]]

```python
import numpy as np
a = np.random.randn(2,3) ### Random number generation
print(a)
```

> [!output|success]+ Output · Python · 5 ms · Dec 12, 1:16 PM
>
>     [[ 0.90293198  2.85674427 -0.29795003]
>      [-1.74245225 -0.47554133  0.2568232 ]]

```python
import numpy as np
a = np.random.rand(2,3) ### Random number generation
print(f"{a = }")
print(f"{a.sum() = }")
print(f"{a.mean() = }")
print(f"{a.std() = }")
print(f"{a.var() = }")
print(f"{a.min() = }")
```

> [!output|success]+ Output · Python · 5 ms · Dec 12, 1:21 PM
>
>     a = array([[0.26116355, 0.66338129, 0.20994427],
>            [0.89963356, 0.99009142, 0.12761533]])
>     a.sum() = np.float64(3.151829421951704)
>     a.mean() = np.float64(0.5253049036586174)
>     a.std() = np.float64(0.34219719491842726)
>     a.var() = np.float64(0.11709892021004009)
>     a.min() = np.float64(0.1276153280318273)

```python
import numpy as np
a = np.random.rand(2,3) ### Random number generation
print(f"{a = }")
a.sort()
print(f"{a = }")
```

> [!output|success]+ Output · Python · 3 ms · Dec 12, 1:23 PM
>
>     a = array([[0.53357673, 0.82871368, 0.30616491],
>            [0.21753133, 0.69100684, 0.00993243]])
>     a = array([[0.30616491, 0.53357673, 0.82871368],
>            [0.00993243, 0.21753133, 0.69100684]])

```python
import numpy as np
a = np.random.rand(2,3) ### Random number generation
print(f"{a = }")
a.unique()
print(f"{a = }")
```

> [!output|error]+ Output · Python · error · Dec 12, 1:24 PM
>
>     a = array([[0.86270216, 0.50287084, 0.47586678],
>            [0.52699479, 0.22137085, 0.68860102]])
>     Traceback (most recent call last):
>       File "<​cell 35>", line 4, in <​module>
>         a.unique()
>         ^^^^^^^^
>     AttributeError: 'numpy.ndarray' object has no attribute 'unique'

```python
import numpy as np
a = np.array([2,3,4,4,6,7,8,9])
print(f"{a = }")
print(f"{a > 4 = }") ## Vectorized operations. it applies the same operation for every elements of array and results is given in another array
print(f"{a[a > 4] = }") ## Boolean indexing - creates array out of those elements which are true
print(f"{a + 4 = }") ## Vectorized operations. it applies the same operation for every elements of array and results is given in another array

```

> [!output|success]+ Output · Python · 4 ms · Dec 12, 1:30 PM
>
>     a = array([2, 3, 4, 4, 6, 7, 8, 9])
>     a > 4 = array([False, False, False, False,  True,  True,  True,  True])
>     a[a > 4] = array([6, 7, 8, 9])
>     a + 4 = array([ 6,  7,  8,  8, 10, 11, 12, 13])

```python
import numpy as np
a = np.array([2,3,4,4,6,7,8,9])
b = np.array([3,4,4,6,7,8,9,10])
### vectorized arthematic,
print(f"{a + b = }")  ## Should be of the same size else errorr
```

> [!output|success]+ Output · Python · 6 ms · Dec 12, 1:32 PM
>
>     a + b = array([ 5,  7,  8, 10, 13, 15, 17, 19])

```python
import numpy as np
a = np.array([2,3,4,4,6,7,8,9])
b = np.array([3,4,4,6,7,8,9,10])
print(f"{a=}")
print(f"{b=}")
### concatenate two arrayes
print(f"{np.append(a , b) = }")  ## Should be of the same size else errorr
print(f"{np.concatenate((a , b)) = }")  ## Should be of the same size else errorr
```

> [!output|success]+ Output · Python · 6 ms · Dec 12, 1:35 PM
>
>     a=array([2, 3, 4, 4, 6, 7, 8, 9])
>     b=array([ 3,  4,  4,  6,  7,  8,  9, 10])
>     np.append(a , b) = array([ 2,  3,  4,  4,  6,  7,  8,  9,  3,  4,  4,  6,  7,  8,  9, 10])
>     np.concatenate((a , b)) = array([ 2,  3,  4,  4,  6,  7,  8,  9,  3,  4,  4,  6,  7,  8,  9, 10])

# Pandas

- pandas is opeen source python module used for working with structured data.
- Unlike numpy can work with hetergenous data

## Creation

```python
import pandas as pandas

df = pd.Series([10,20,30,40, "Hello", "world"])
df = pd.Series([10,20,30,40, "Hello", "world"],[1,2,3,"4",[1],(6,1)])
### Second list is the indicess for the first. much like dicitionary
### accessingthe indices gets the values
print(df)
```

## Accesssing

- Indexing - much like dictionary
- slicing
- mutliple indices access at one go by passing the indices in a list. Rerturn pd.series.
  a \[\[0,3,8\]]

## rank ()

Rates each element in the series by by relational position with each other.
hightest number hiher ranking...next highest next ranking.... so on.

## pandas csv file operations

df = pd.read_csv(filename)

## iloc and loc

df.iloc\[rowid,colid] --> Gives us the element at intersection of row and col
each can be sliced again
or mutliple columns / columns can be indexed by giving the indices in a alist

df.iloc\[rowid,"NameOfCol"] --> Gives us the element at intersection of row and colname

## sorting

df.sort_values(["col1Name","col2Name"],ascending = True/False)

## Data frame is mutable

### adding col

df\["NewColName"\] = df.series(\[...\] )

```python
import pandas as pd
df = pd.read_csv("../_Attachments/data/matches.csv")
print(df.columns)
print(df.info())
df["Total"]
```

> [!output|success]+ Output · Python · 15 ms · Dec 12, 5:10 PM
>
>     Index(['id', 'season', 'city', 'date', 'team1', 'team2', 'toss_winner',
>            'toss_decision', 'result', 'dl_applied', 'winner', 'win_by_runs',
>            'win_by_wickets', 'player_of_match', 'venue', 'umpire1', 'umpire2',
>            'umpire3'],
>           dtype='str')
>     <​class 'pandas.DataFrame'>
>     RangeIndex: 577 entries, 0 to 576
>     Data columns (total 18 columns):
>      #   Column           Non-Null Count  Dtype
>     ---  ------           --------------  -----
>      0   id               577 non-null    int64
>      1   season           577 non-null    int64
>      2   city             577 non-null    str
>      3   date             577 non-null    str
>      4   team1            577 non-null    str
>      5   team2            577 non-null    str
>      6   toss_winner      577 non-null    str
>      7   toss_decision    577 non-null    str
>      8   result           577 non-null    str
>      9   dl_applied       577 non-null    int64
>      10  winner           577 non-null    str
>      11  win_by_runs      577 non-null    int64
>      12  win_by_wickets   577 non-null    int64
>      13  player_of_match  577 non-null    str
>      14  venue            577 non-null    str
>      15  umpire1          577 non-null    str
>      16  umpire2          577 non-null    str
>      17  umpire3          0 non-null      float64
>     dtypes: float64(1), int64(5), str(12)
>     memory usage: 81.3 KB
>     None

# OOPS and exception handling

OOP - Object oriented program
OBject - Attributes and operations assocaited with it.

Class --> is Template to create a user defined type.
Object --> instance of template.d

All classes are by default sub classes of class object and inherits all the methods of object class

```python
class Student:
  pass

s1 = Student()
print(type(s1))
```

> [!output|success]+ Output · Python · 5 ms · Dec 12, 5:29 PM
>
>     <​class '__main__.Student'>

Constructor is a special function of which initializes the object of the class.
by default it is \_\_init\_\_ inherited from object class and can be overridden
init function is automatically called while creating the function of the class

```python
class Student:
  def __init__(self,name,age,phno): ## first arg - self in this case - reference to current objects memory location
	  print("Student Object created")
	  self.name = name
	  self.age = age
	  self.phno = phno
  def display():
	  print(f"Name {self.name}, Age {self.age}, Phone {self.phno}")
  

s1 = Student("Helllo",21,"11232231")
print(type(s1))
```

> [!output|success]+ Output · Python · 5 ms · Dec 12, 5:37 PM
>
>     Student Object created
>     <​class '__main__.Student'>

name mangling

```python
class Student:
  def __init__(self,name,age,phno): ## first arg - self in this case - reference to current objects memory location
	  print("Student Object created")
	  self.__name = name
	  self.age = age
	  self.phno = phno
  def display(self):
	  print(f"Name {self.__name}, Age {self.age}, Phone {self.phno}")
  

s1 = Student("Helllo",21,"11232231")
print(type(s1))
s1.age = 22
s1.display() ### === s1.display(s1)
s1.__name = "EHLLOW" ## Throws an error. Name error - Name mangled.
s1.display()
print(Student.__bases__)
```

> [!output|success]+ Output · Python · 5 ms · Dec 12, 5:53 PM
>
>     Student Object created
>     <​class '__main__.Student'>
>     Name Helllo, Age 22, Phone 11232231
>     Name Helllo, Age 22, Phone 11232231
>     (<​class 'object'>,)

# Exception handling 

Gracefull handling of the errorcases. 

```python
try:
	a= int(input("enter a number"))
	print("In try block")
	list1 = [1,2,3]
	li[3]
except ValueError:
	print("ValueError - Please enter numbers only")
except IndexError:
	print("IndexError - check the list idx ")
except Exception:  ## Catch all block
	print("GeneralException - Some error occured")
except :
	## ANy other excpetion.
else:
	print(a)
finally:
	## THis will get executed at the end of the everything whether exception happedned or not.
```

> [!output|success]+ Output · Python · 5.35 s · Dec 12, 5:56 PM
>
>     enter a numberqsadas
>     ValueError - Please enter numbers only

### Exception tree.
object
- Exception
	- ValueError
	- NameError
	- ...
- KeyBoardInterrupt