---
{"dg-publish":true,"permalink":"/notes/exercise-pds-generators-modules/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.527+05:30","updated":"2026-12-29T16:26:03.528+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["09. Modules & Packages"],"SubModule":["99.Exercises"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---

# Abstract

# Breakdown

# Case Studies

# Diverse

# Python for Data Science - Practice Quiz
## Generators and Introduction to Modules

**Course:** Python for Data Science  
**Faculty:** Prof. Sindhu R Pai  
**Institution:** PES University

---

## Part 1: Python Generators

### Question 1: Generator Characteristics

Which statement about Python generators is correct?

a) Generators use `return` to yield values.

b) Generators maintain state between calls.

c) Generators cannot be used with loops.

d) Generators do not support iteration.

> [!success]- Answer
> **b) Generators maintain state between calls.**

---

### Question 2: Defining a Generator

Which of the following statements correctly describes the function below?

```python
def generator_example():
    yield 1
    yield 2
```

a) `generator_example()` is a generator function.

b) `generator_example()` does not return a generator object.

c) `generator_example()` cannot yield multiple values.

d) Generators cannot use `yield`.

> [!success]- Answer
> **a) `generator_example()` is a generator function.**

---

### Question 3: Generator Output

Which code produces the following output?

```python
[10, 20]
```

**Option a)**

```python
def my_gen():
    yield 10
    yield 20
    yield 30

gen = my_gen()
output = [next(gen) for _ in range(2)]
```

**Option b)**

```python
def my_gen():
    yield 10
    yield 20
    yield 30

gen = my_gen()
output = [next(gen) for _ in range(3)]
```

**Option c)**

```python
def my_gen():
    yield 20
    yield 10
    yield 30

gen = my_gen()
output = [next(gen) for _ in range(2)]
```

> [!success]- Answer
> **a)**

---

### Question 4: Generator Statements

Which Python statement is used to create a generator function that produces values on demand?

a) `while True`

b) `yield from`

c) `continue`

d) `yield`

> [!success]- Answer
> **d) `yield`**

---

### Question 5: Generator Behavior

Which statement about Python generators is **false**?

a) Generators produce values only when requested.

b) Generators automatically restart after completion.

c) Generators use `yield` instead of `return`.

d) Generators can be used to handle large datasets efficiently.

> [!success]- Answer
> **b) Generators automatically restart after completion.**

---

## Part 2: Python Modules

### Question 6: Importing Modules

What happens when a module is imported for the first time in Python?

a) The module is compiled into bytecode and stored in `__pycache__`.

b) Python checks the syntax of the code and runs it immediately.

c) Python creates a copy of the module in memory.

d) The module is ignored if it has been previously imported.

> [!success]- Answer
> **a) The module is compiled into bytecode and stored in `__pycache__`.**

---

### Question 7: Module Aliases

How can you make a module available with an alias in Python?

a) `import alias module`

b) `alias module import`

c) `module as alias import`

d) `import module as alias`

> [!success]- Answer
> **d) `import module as alias`**

---

### Question 8: Reloading Modules

What is the purpose of the `reload()` function in Python's `importlib` module?

a) To reload the current Python interpreter.

b) To reload a module and apply any changes made to it.

c) To reload a specific function from a module.

d) To reload the Python script after saving changes.

> [!success]- Answer
> **b) To reload a module and apply any changes made to it.**

---
#PDSRevision 
### Question 9: Module Search Path

What does the `sys.path` list in Python contain?

a) List of directories where Python will search for modules.

b) List of all imported modules in the current session.

c) List of all system-level variables.

d) List of all files in the current directory.

> [!success]- Answer
> **a) List of directories where Python will search for modules.**

---

### Question 10: Modifying sys.path

#PDSRevision 
How can you modify `sys.path` to include a new directory during runtime?

a) `sys.append('new_directory')`

b) `sys.add('new_directory')`

c) `sys.path.append('new_directory')`

d) `sys.path.insert('new_directory')`

> [!success]- Answer
> **c) `sys.path.append('new_directory')`**

---

### Question 11: Import Statements

What are the different ways in which the `import` statement can be used?

a) `import module_name`

b) `from module_name import entity1, entity2`

c) `import module_name as alias`

d) `from module_name import *`

e) All of these

> [!success]- Answer
> **e) All of these**

---

### Question 12: The __name__ Variable

What is the use of the following block in a module?

```python
if __name__ == "__main__":
```

a) To run the module as a standalone script.

b) To prevent the module from being imported.

c) To define a module's global variables.

d) To execute code only once during import.

> [!success]- Answer
> **a) To run the module as a standalone script.**

---

## Part 3: Module Imports and Function Name Conflicts

### Question 13: Importing from Multiple Modules

Find the output of the following code.
#PDSRevision 
**Main program:**

```python
from module1 import *
from module2 import *

print(f1())
print(f2())
```

**module1.py**

```python
def f1():
    return 1

def f2():
    return 2
```

**module2.py**

```python
def f2():
    return 3
```

> [!success]- Answer
> ```text
> 1
> 3
> ```

---

### Question 14: Importing Functions with the Same Name

What will be the output of the following Python code?

**mod1.py**

```python
def change(a):
    b = [x * 2 for x in a]
    print(b)
```

**mod2.py**

```python
def change(a):
    b = [x * x for x in a]
    print(b)
```

**Main program:**

```python
from mod1 import change
from mod2 import change

s = [1, 2, 3]
change(s)
```

> [!success]- Answer
> ```text
> [1, 4, 9]
> ```

---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
