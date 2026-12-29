---
{"dg-publish":true,"permalink":"/notes/command-line-arguments/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.364+05:30","updated":"2026-12-29T16:26:03.365+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["08. I/O & System interaction"],"SubModule":["00. Command line arguments"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Command Line Arguments"]}}
---

# Abstract

> [!ABST] Command line arguments
> arguments passed while invoking the program from commandline of a terminal. 


# Breakdown
There are two ways  of accessing command line argument.s

## sys.argv

- Represents the argument as a list of strings. 
- Quick and simple way to access command line args. 
- sys.argv - stores the each argument as a list of strings. 
- sys.argv[0] - is the name of the script being invoked.
- sys.argv[i] - is the ith argument passed tot he script.


## argparse 

Provides following functionality and is very useful in real command line programs
- Automatic type conversions
- Default values 
- Optional flags (like -v)
- error message 
- help menu (--help)


 
# Case Studies

## Argv

```python
import sys
i = 0
print(f"Name of the script {sys.argv[0] }")
for arg in sys.argv[1:]:
	print(f" {i}-th arg : {sys.argv[i]}")
	i=i+1
```

## argparse

```python
import argparse
# 1. Initialize the parser
parser = argparse.ArgumentParser(description="Add or multiply two numbers.")

# 2. Add positional (required) arguments
parser.add_argument("num1", type=int, help="First number")
parser.add_argument("num2", type=int, help="Second number")

# 3. Add optional arguments (flags)
parser.add_argument("-o", "--operation", choices=["add", "mul"], default="add", help="Operation to perform")
parser.add_argument("-v", "--verbose", action="store_true", help="Show detailed output")

# 4. Parse the arguments
args = parser.parse_args()

# 5. Use the parsed values
result = args.num1 + args.num2 if args.operation == "add" else args.num1 * args.num2

if args.verbose:
    print(f"The result of {args.operation} on {args.num1} and {args.num2} is {result}")
else:
    print(result)
```

> [!output|error]+ Output · Python · error · Dec 12, 7:17 AM
>
>     usage: tahoe_kernel.py [-h] [-o {add,mul}] [-v] num1 num2
>     tahoe_kernel.py: error: the following arguments are required: num1, num2

# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
