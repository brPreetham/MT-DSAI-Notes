---
{"dg-publish":true,"permalink":"/notes/exercise-pds-comprehensions-functional-programming-constructs/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.511+05:30","updated":"2026-12-29T16:26:03.512+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["07.Functions"],"SubModule":["99.Exercises"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---

# Abstract

# Breakdown
# Case Studies

Duration : 1 hour - Compilete by prof Sindhu
## 1.
inventory = [ [10, 0, 25], [5, 15, 0], [20, 8, 12, 90]]
Write a Python program using list comprehension to:
### 1.1. Flatten the entire inventory into a single list.
#EO: [10, 0, 25, 5, 15, 0, 20, 8, 12, 90]
```python
from functools import reduce
inventory = [ [10, 0, 25], [5, 15, 0], [20, 8, 12, 90]]
print(f"{reduce( lambda x,y: x+y, inventory)}")
```

> [!output|success]+ Output · Python · 6 ms · Dec 11, 2:24 PM
>
>     [10, 0, 25, 5, 15, 0, 20, 8, 12, 90]

### 1.2. Remove all zero quantities.
#EO: [[10, 25], [5, 15], [20, 8, 12, 90\|10, 25], [5, 15], [20, 8, 12, 90]]

```python
from functools import reduce
inventory = [ [10, 0, 25], [5, 15, 0], [20, 8, 12, 90]]
print(f" { list(map(lambda y: list(filter( lambda x: x != 0, y)),inventory) ) }")
```

> [!output|success]+ Output · Python · 4 ms · Dec 11, 2:31 PM
>
>      [[10, 25], [5, 15], [20, 8, 12, 90\|10, 25], [5, 15], [20, 8, 12, 90]]

### 1.3. Extract quantities greater than 10.
#EO: [[25], [15], [20, 12, 90\|25], [15], [20, 12, 90]]
```python
from functools import reduce
inventory = [ [10, 0, 25], [5, 15, 0], [20, 8, 12, 90]]
print(f" { list(map(lambda y: list(filter( lambda x: x > 10, y)),inventory) ) }")
```

> [!output|success]+ Output · Python · 4 ms · Dec 11, 2:31 PM
>
>      [[25], [15], [20, 12, 90\|25], [15], [20, 12, 90]]

### 1.4. Generate a new matrix in which every quantity is increased by 5.
#EO: [[15, 5, 30], [10, 20, 5], [25, 13, 17, 95\|15, 5, 30], [10, 20, 5], [25, 13, 17, 95]]

```python
from functools import reduce
inventory = [ [10, 0, 25], [5, 15, 0], [20, 8, 12, 90]]
print(f" { list(map(lambda y: list(map( lambda x: x + 5, y)),inventory) ) }")
```

> [!output|success]+ Output · Python · 8 ms · Dec 11, 2:32 PM
>
>      [[15, 5, 30], [10, 20, 5], [25, 13, 17, 95\|15, 5, 30], [10, 20, 5], [25, 13, 17, 95]]

### 1.5. Generate a matrix containing only even quantities.
#EO: [[10, 0], [0], [20, 8, 12, 90\|10, 0], [0], [20, 8, 12, 90]]

```python
from functools import reduce
inventory = [ [10, 0, 25], [5, 15, 0], [20, 8, 12, 90]]
print(f" { list(map(lambda y: list(filter( lambda x: x %2 == 0, y)),inventory) ) }")
```

> [!output|success]+ Output · Python · 5 ms · Dec 11, 2:33 PM
>
>      [[10, 0], [0], [20, 8, 12, 90\|10, 0], [0], [20, 8, 12, 90]]

## 2.
A parking facility records vehicle registration numbers:
vehicles = ["Ka01AB1234", "KA03CD5678", "TN05EF1234","KA02GH7890", "MH04IJ2345"]
Using list comprehension:
### 2.1. Extract vehicles registered in Karnataka (registration begins with "KA").case insensitive
#EO: ['Ka01AB1234', 'KA03CD5678', 'KA02GH7890']

```python
from functools import reduce
vehicles = ["Ka01AB1234", "KA03CD5678", "TN05EF1234","KA02GH7890", "MH04IJ2345"]
print(f"{ list(filter(lambda x: ( x[0].lower() == 'k' and x[1].lower() =='a' ) ,vehicles)) }")
```

> [!output|success]+ Output · Python · 7 ms · Dec 11, 2:41 PM
>
>     ['Ka01AB1234', 'KA03CD5678', 'KA02GH7890']

### 2.2. Extract the last four characters of every registration number.
#EO: ['1234', '5678', '1234', '7890', '2345']
```python
from functools import reduce
vehicles = ["Ka01AB1234", "KA03CD5678", "TN05EF1234","KA02GH7890", "MH04IJ2345"]
print(f"{ list(map(lambda x: x[6:] ,vehicles)) }")
```

> [!output|success]+ Output · Python · 5 ms · Dec 11, 2:44 PM
>
>     ['1234', '5678', '1234', '7890', '2345']

### 2.3. Create a list containing the unique state codes of all vehicles in upper case. Assume first two letters
are state codes
#EO: ['MH', 'KA', 'TN']

```python
from functools import reduce
vehicles = ["Ka01AB1234", "KA03CD5678", "TN05EF1234","KA02GH7890", "MH04IJ2345"]
print(f"{ set(map(lambda x: x[0:2].upper() ,vehicles)) }" )
```

> [!output|success]+ Output · Python · 5 ms · Dec 11, 2:47 PM
>
>     {'MH', 'KA', 'TN'}

### 2.4. Extract the list of registration numbers ending with "1234".
#EO: ['Ka01AB1234', 'TN05EF1234']

```python
from functools import reduce
vehicles = ["Ka01AB1234", "KA03CD5678", "TN05EF1234","KA02GH7890", "MH04IJ2345"]
print(f"{ list(filter(lambda x: x[6:] == "1234" ,vehicles)) }" )
```

> [!output|success]+ Output · Python · 12 ms · Dec 11, 2:49 PM
>
>     {'Ka01AB1234', 'TN05EF1234'}

## 3.
An e-commerce platform maintains product names and prices separately:
products = ["Laptop", "Mobile", "Tablet", "Headphones", "Camera"]
prices = [55000, 25000, 18000, 3000, 42000]
Using functional programming constructs, do the following.
### 3.a. Combine product names and prices into a list of tuples.
#EO: [('Laptop', 55000), ('Mobile', 25000), ('Tablet', 18000), ('Headphones', 3000), ('Camera', 42000)]

```python
from functools import reduce
products = ["Laptop", "Mobile", "Tablet", "Headphones", "Camera"]
prices = [55000, 25000, 18000, 3000, 42000]
print(f"{ list(map(lambda x,y: (x,y) ,products,prices)) }" )
```

> [!output|success]+ Output · Python · 15 ms · Dec 11, 2:51 PM
>
>     [('Laptop', 55000), ('Mobile', 25000), ('Tablet', 18000), ('Headphones', 3000), ('Camera', 42000)]

### 3.b. Extract products costing more than ₹20,000 and store the product names in a list
#EO: ['Laptop', 'Mobile', 'Camera']

```python
from functools import reduce
products = ["Laptop", "Mobile", "Tablet", "Headphones", "Camera"]
prices = [55000, 25000, 18000, 3000, 42000]
print(f"{ list(map( lambda x: x[0], filter(lambda x: x[1]>20000 ,zip(products,prices)))) }" )
```

> [!output|success]+ Output · Python · 5 ms · Dec 11, 3:55 PM
>
>     ['Laptop', 'Mobile', 'Camera']

### 3.c. Apply a 15% discount to every product and display the list of tuples.
#EO: [('Laptop', 46750.0), ('Mobile', 21250.0), ('Tablet', 15300.0), ('Headphones', 2550.0), ('Camera',
35700.0)]

```python
from functools import reduce
products = ["Laptop", "Mobile", "Tablet", "Headphones", "Camera"]
prices = [55000, 25000, 18000, 3000, 42000]
print(f"{ list(map(lambda x,y: (x,y*.85) ,products,prices)) }" )
```

> [!output|success]+ Output · Python · 7 ms · Dec 11, 3:56 PM
>
>     [('Laptop', 46750.0), ('Mobile', 21250.0), ('Tablet', 15300.0), ('Headphones', 2550.0), ('Camera', 35700.0)]

### 3.d. Store the product names in a list whose discounted price is below ₹25,000.
#EO: ['Mobile', 'Tablet', 'Headphones']
```python
from functools import reduce
products = ["Laptop", "Mobile", "Tablet", "Headphones", "Camera"]
prices = [55000, 25000, 18000, 3000, 42000]
print(f"{ list(map( lambda x: x[0], filter(lambda x: x[1]*.85<25000 ,zip(products,prices)))) }" )
```

> [!output|success]+ Output · Python · 4 ms · Dec 11, 3:58 PM
>
>     ['Mobile', 'Tablet', 'Headphones']

### 3.e. Create a list of tuples containing these details - (product name, original price, discounted price).
#EO: [('Laptop', 55000, 46750.0), ('Mobile', 25000, 21250.0), ('Tablet', 18000, 15300.0), ('Headphones',
3000, 2550.0), ('Camera', 42000, 35700.0)]

```python
from functools import reduce
products = ["Laptop", "Mobile", "Tablet", "Headphones", "Camera"]
prices = [55000, 25000, 18000, 3000, 42000]
print(f"{ list(map(lambda x,y: (x,y,y*.85), products, prices)) }" )
```

> [!output|success]+ Output · Python · 6 ms · Dec 11, 4:00 PM
>
>     [('Laptop', 55000, 46750.0), ('Mobile', 25000, 21250.0), ('Tablet', 18000, 15300.0), ('Headphones', 3000, 2550.0), ('Camera', 42000, 35700.0)]

## 4. 
An organization maintains employee records in a nested dictionary:
employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 102: {"name": "Anu", "dept": "ECE", "salary":
60000}, 103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 104: {"name": "Meena", "dept": "ISE",
"salary": 52000}, 105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
Using functional programming constructs, do the following.
## 4.a. Extract names of employees belonging to CSE in a list
#EO: ['Ravi', 'Raj', 'Kiran']

#PDSRevision iterating through a dictionary just gives us the dictionary keys. To get values we must index the dictionary with key again. as in example below.

```python
from functools import reduce
employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 
102: {"name": "Anu", "dept": "ECE", "salary": 60000}, 
103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 
104: {"name": "Meena", "dept": "ISE", "salary": 52000}, 
105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
#print(f"{ list(filter(lambda k: k["dept"] == "CSE", employees)) }" )
print(f"{list(map(lambda x: employees[x]["name"], filter(lambda k: employees[k]["dept"] == "CSE" , employees)))}")
```

> [!output|success]+ Output · Python · 5 ms · Dec 11, 4:13 PM
>
>     ['Ravi', 'Raj', 'Kiran']

## 4.b. Extract employees earning more than ₹50,000 in a list.
#EO: ['Anu', 'Raj', 'Meena']

```python
from functools import reduce
employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 
102: {"name": "Anu", "dept": "ECE", "salary": 60000}, 
103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 
104: {"name": "Meena", "dept": "ISE", "salary": 52000}, 
105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
#print(f"{ list(filter(lambda k: k["dept"] == "CSE", employees)) }" )
print(f"{list(map(lambda x: employees[x]["name"], filter(lambda k: employees[k]["salary"] > 50000 , employees)))}")
```

> [!output|success]+ Output · Python · 6 ms · Dec 11, 4:14 PM
>
>     ['Anu', 'Raj', 'Meena']

## 4.c. Generate a dictionary containing employee IDs and salaries.
#EO: {101: 45000, 102: 60000, 103: 75000, 104: 52000, 105: 38000}

```python
from functools import reduce
employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 
102: {"name": "Anu", "dept": "ECE", "salary": 60000}, 
103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 
104: {"name": "Meena", "dept": "ISE", "salary": 52000}, 
105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
print(f"{dict(map(lambda k: (k,employees[k]["salary"]), employees))}")
```

> [!output|success]+ Output · Python · 12 ms · Dec 11, 4:22 PM
>
>     {101: 45000, 102: 60000, 103: 75000, 104: 52000, 105: 38000}

## 4.d. Increase the salary of CSE employees by 10%, retaining other salaries unchanged. Create a revised
dictionary containing id as the key and (name, salary) as the value
#EO: {101: ('Ravi', 49500.0), 102: ('Anu', 60000.0), 103: ('Raj', 82500.0), 104: (‘Meena’, 52000), 105:
('Kiran', 41800.0)}

```python
from functools import reduce
employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 
102: {"name": "Anu", "dept": "ECE", "salary": 60000}, 
103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 
104: {"name": "Meena", "dept": "ISE", "salary": 52000}, 
105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
print(f"{ dict(map(lambda k: (k,(employees[k]["name"],employees[k]["salary"] if employees[k]["dept"] != "CSE" else employees[k]["salary"] * 1.1)), employees))}")
```

> [!output|success]+ Output · Python · 7 ms · Dec 11, 4:27 PM
>
>     {101: ('Ravi', 49500.00000000001), 102: ('Anu', 60000), 103: ('Raj', 82500.0), 104: ('Meena', 52000), 105: ('Kiran', 41800.0)}

## 4.e. Extract names containing more than four characters in a list
#EO: ['Meena', 'Kiran']

```python
from functools import reduce
employees = {
101: {"name": "Ravi", "dept": "CSE", "salary": 45000}, 
102: {"name": "Anu", "dept": "ECE", "salary": 60000}, 
103: {"name": "Raj", "dept": "CSE", "salary": 75000}, 
104: {"name": "Meena", "dept": "ISE", "salary": 52000}, 
105: {"name": "Kiran", "dept": "CSE", "salary": 38000}
}
print(f"{list(map(lambda i: employees[i]["name"], filter(lambda k: len(employees[k]["name"]) > 4 , employees)))}")
```

> [!output|success]+ Output · Python · 4 ms · Dec 11, 4:32 PM
>
>     ['Meena', 'Kiran']

## 5.
An organization maintains employee details as (name, salary) tuples:
employees = [("Ravi", 45000), ("Anu", 65000), ("Kiran", 38000), ("Meena", 80000), ("Arun", 55000)]
Using list comprehension, solve the below requirements.

### 5.a. Extract the list of names of employees earning more than ₹50,000.
#EO: ['Anu', 'Meena', 'Arun']
```python
from functools import reduce
employees = [("Ravi", 45000), ("Anu", 65000), ("Kiran", 38000), ("Meena", 80000), ("Arun", 55000)]
print(f"{ [x[0] for x in employees if x[1] > 50000] }")
```

> [!output|success]+ Output · Python · 14 ms · Dec 11, 4:34 PM
>
>     ['Anu', 'Meena', 'Arun']

### 5.b. Generate a list containing only employee names.
#EO: ['Ravi', 'Anu', 'Kiran', 'Meena', 'Arun']

```python
from functools import reduce
employees = [("Ravi", 45000), ("Anu", 65000), ("Kiran", 38000), ("Meena", 80000), ("Arun", 55000)]
print(f"{ [x[0] for x in employees ] }")
```

> [!output|success]+ Output · Python · 4 ms · Dec 11, 4:35 PM
>
>     ['Ravi', 'Anu', 'Kiran', 'Meena', 'Arun']

### 5.c. Generate revised (name, salary) tuples, applying a 10% increment to employees earning less than
₹50,000.
#EO: [('Ravi', 49500.0), ('Kiran', 41800.0)]

```python
from functools import reduce
employees = [("Ravi", 45000), ("Anu", 65000), ("Kiran", 38000), ("Meena", 80000), ("Arun", 55000)]
print(f"{ [ (x[0],round(x[1]*1.1, 3)) for x in employees if x[1] < 50000 ] }")
```

> [!output|success]+ Output · Python · 3 ms · Dec 11, 4:43 PM
>
>     [('Ravi', 49500.0), ('Kiran', 41800.0)]

### 5.d. Generate revised tuples with a 10% increment for every employee.
#EO: [('Ravi', 49500.0), ('Anu', 71500.0), ('Kiran', 41800.0), ('Meena', 88000.0), ('Arun', 60500.0)]

```python
from functools import reduce
employees = [("Ravi", 45000), ("Anu", 65000), ("Kiran", 38000), ("Meena", 80000), ("Arun", 55000)]
print(f"{ [ (x[0],round(x[1]*1.1, 3)) for x in employees ] }")
```

> [!output|success]+ Output · Python · 3 ms · Dec 11, 4:44 PM
>
>     [('Ravi', 49500.0), ('Anu', 71500.0), ('Kiran', 41800.0), ('Meena', 88000.0), ('Arun', 60500.0)]

## 6.
A food delivery application maintains order details as (item, unit price, quantity) tuples:
orders = [("Pizza", 250, 2), ("Burger", 120, 3), ("Pasta", 180, 1), ("Sandwich", 100, 4), ("Biryani", 220, 2)]
Write a program to:
### 6.a. Create a list contaning the item and total amount for each order.
#EO: [('Pizza', 500), ('Burger', 360), ('Pasta', 180), ('Sandwich', 400), ('Biryani', 440)]
```python
from functools import reduce
orders = [("Pizza", 250, 2), ("Burger", 120, 3), ("Pasta", 180, 1), ("Sandwich", 100, 4), ("Biryani", 220, 2)]
print(f"{ [ (x[0],round(x[1]*x[2], 3)) for x in orders ] }")
```

> [!output|success]+ Output · Python · 16 ms · Dec 11, 4:46 PM
>
>     [('Pizza', 500), ('Burger', 360), ('Pasta', 180), ('Sandwich', 400), ('Biryani', 440)]

### 6.b. Display the list of items whose total amount exceeds ₹400.
#EO: ['Pizza', 'Biryani']
```python
from functools import reduce
orders = [("Pizza", 250, 2), ("Burger", 120, 3), ("Pasta", 180, 1), ("Sandwich", 100, 4), ("Biryani", 220, 2)]
print(f"{ [ x[0] for x in orders if x[1] * x[2] > 400 ] }")
```

> [!output|success]+ Output · Python · 9 ms · Dec 11, 4:48 PM
>
>     ['Pizza', 'Biryani']

### 6.c. Use list comprehension to extract food item names.
#EO: ['Pizza', 'Burger', 'Pasta', 'Sandwich', 'Biryani']

```python
from functools import reduce
orders = [("Pizza", 250, 2), ("Burger", 120, 3), ("Pasta", 180, 1), ("Sandwich", 100, 4), ("Biryani", 220, 2)]
print(f"{ [ x[0] for x in orders ]}")
```

> [!output|success]+ Output · Python · 12 ms · Dec 11, 4:48 PM
>
>     ['Pizza', 'Burger', 'Pasta', 'Sandwich', 'Biryani']

### 6.d. Use reduce() to calculate the grand total of all orders.
#EO: 1880

```python
from functools import reduce
orders = [("Pizza", 250, 2), ("Burger", 120, 3), ("Pasta", 180, 1), ("Sandwich", 100, 4), ("Biryani", 220, 2)]
print(f"{reduce(lambda x,y: x + y[1]*y[2], orders,initial=0)}")
```

> [!output|success]+ Output · Python · 7 ms · Dec 11, 4:56 PM
>
>     1880

## 7.
A data analytics application receives a mixed dataset:
data = [10, "Python", 25, "AI", 30, "Data Science", 45, "ML", 50, "Deep Learning", 15, "Python"]
Using list comprehension:
### 7.a. Extract only integer values and copy to a list
#EO: [10, 25, 30, 45, 50, 15]

#PDSRevision isinstance( var, type) How to identify numbers or strings or floats or bools in a heterogenous list
```python
from functools import reduce
data = [10, "Python", 25, "AI", 30, "Data Science", 45, "ML", 50, "Deep Learning", 15, "Python"]
print(f"{[ x for x in data if isinstance(x,int)]}")
```

> [!output|success]+ Output · Python · 5 ms · Dec 11, 5:00 PM
>
>     [10, 25, 30, 45, 50, 15]

### 7.b. Extract only unique string values and store it in a list in lowercase
#EO: ['python', 'ml', 'ai', 'deep learning', 'data science']

```python
from functools import reduce
data = [10, "Python", 25, "AI", 30, "Data Science", 45, "ML", 50, "Deep Learning", 15, "Python"]
print(f"{ list({  x.lower() for x in data if isinstance(x,str)})}")
```

> [!output|success]+ Output · Python · 6 ms · Dec 11, 5:03 PM
>
>     ['ml', 'ai', 'deep learning', 'python', 'data science']

### 7.c. Convert all Unique strings to uppercase and store in a list
#EO: ['DATA SCIENCE', 'ML', 'PYTHON', 'AI', 'DEEP LEARNING']

```python
from functools import reduce
data = [10, "Python", 25, "AI", 30, "Data Science", 45, "ML", 50, "Deep Learning", 15, "Python"]
print(f"{ list({  x.upper() for x in data if isinstance(x,str)})}")
```

> [!output|success]+ Output · Python · 13 ms · Dec 11, 5:04 PM
>
>     ['PYTHON', 'AI', 'ML', 'DATA SCIENCE', 'DEEP LEARNING']

### 7.d. Extract unique strings containing more than Six characters and store it in a list.
#EO: ['Deep Learning', 'Data Science']

```python
from functools import reduce
data = [10, "Python", 25, "AI", 30, "Data Science", 45, "ML", 50, "Deep Learning", 15, "Python"]
print(f"{ list({  x for x in data if isinstance(x,str) and len(x)>6})}")
```

> [!output|success]+ Output · Python · 8 ms · Dec 11, 5:06 PM
>
>     ['Deep Learning', 'Data Science']

### 7.e. Generate a list containing the squares of every integer and store it in a list
#EO: [100, 625, 900, 2025, 2500, 225]

```python
from functools import reduce
data = [10, "Python", 25, "AI", 30, "Data Science", 45, "ML", 50, "Deep Learning", 15, "Python"]
print(f"{ list([  x*x for x in data if isinstance(x,int) ])}")
```

> [!output|success]+ Output · Python · 616 ms · Dec 11, 5:53 PM
>
>     [100, 625, 900, 2025, 2500, 225]

### 7.f. Create the total of all integers
#EO: 175

```python
from functools import reduce
data = [10, "Python", 25, "AI", 30, "Data Science", 45, "ML", 50, "Deep Learning", 15, "Python"]
print(f"{reduce(lambda x,y: x+y, filter(lambda z: isinstance(z,int), data))}")
```

> [!output|success]+ Output · Python · 13 ms · Dec 11, 6:00 PM
>
>     175

### 7.g. Create the concatenation of all strings
#EO: PythonAIData ScienceMLDeep LearningPytHon

```python
from functools import reduce
data = [10, "Python", 25, "AI", 30, "Data Science", 45, "ML", 50, "Deep Learning", 15, "Python"]
print(f"{reduce(lambda x,y: x+y, filter(lambda z: isinstance(z,str), data))}")
```

> [!output|success]+ Output · Python · 13 ms · Dec 11, 6:01 PM
>
>     PythonAIData ScienceMLDeep LearningPython

# Diverse




---
# References
Derived From :: [[_Notes/Comprehension and Generator Expressions\|Comprehension]] [[_Notes/Functional programming constructs (map, reduce, filter, accumulate)\|Functional programming constructs (map, reduce, filter, accumulate)]]
Related To :: 
Leads To :: 
Opposes :: 
