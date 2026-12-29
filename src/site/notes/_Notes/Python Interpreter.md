---
{"dg-publish":true,"permalink":"/notes/python-interpreter/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.990+05:30","updated":"2026-12-29T16:26:03.990+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["01.Fundamentals"],"SubModule":["01."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Python Interpreter
> Python uses a hybrid interpreter. The interpreter checks the code file for any syntax error first before executing the code line by line.  


# Breakdown


``` mermaid
---
Title: Hybrid Interpreter Operation
---
graph TD
a([Hybrid Interpreter Operation])
A[Code File] 
B[Syntax check]
C{{Syntax error}}
D[Line by Line Execution]
E{{Runtime errors}}
F[Output]

A --> B
B --> C
B --> D
D --> E
D --> F
```

# Case Studies

Syntax checking before line by line execution

```python
print("Hello World")  ## 
print("Hello World)   ## Hybrid interpreter should flag off this syntax issue before exeuting the previous line
```

> [!output|error]+ Output · Python · error · Dec 5, 1:24 PM
>
>       File "<​cell 1>", line 2
>         print("Hello World)   ## Hybrid interpreter should flag off this syntax issue before exeuting the previous line
>               ^
>     SyntaxError: unterminated string literal (detected at line 2)

Run time errors handled during line by line execution.

```python
print("Hello World")  ## Should be printed first
printspecial("Hello World") ## Only then this missing function gets flagged. This will result into name error
```

> [!output|error]+ Output · Python · error · Dec 5, 1:24 PM
>
>     Hello World
>     Traceback (most recent call last):
>       File "<​cell 2>", line 2, in <​module>
>         printspecial("Hello World") ## Only then this missing function gets flagged. This will result into name error
>         ^^^^^^^^^^^^
>     NameError: name 'printspecial' is not defined

# Diverse

## Types of Language Translator
### Assembler
Converts entire source code of low level language into a standalone executable machine code.
### Compiler
Converts entire source code of high level language into a standalone executable machine code.
### Interpreter
Translates and execute the source of high level language on line at a time. Does not generate standalone executable file.
### Hybrid Interpreter
- Combination of function of compiler and interpreter 
- Checks syntactical errors in the source code of whole file 
- Optionally converts the high level source code into intermediate format - Bytecode
- Executes Syntax check source code/bytecode line by line.

---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To::
Leads To :: [[_Notes/Python Interpreter - Operational Modes\|Python Interpreter - Operational Modes]]
Opposes ::
