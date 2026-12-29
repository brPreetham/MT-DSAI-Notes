---
{"dg-publish":true,"permalink":"/notes/print-function-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.947+05:30","updated":"2026-12-29T16:26:03.948+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["08. I/O & System interaction"],"SubModule":["01.00 Basic IO"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["print fucntion","basic output"]}}
---

# Abstract

> [!ABST] print function
> widely used output function in python available in python's built in library. 
> Writes to the standard output by defualt. But can also write to files, memory buffers, network sockets, and standard error as well.
> 


# Breakdown

> [!NOTE] Syntax
> ``` 
> print(*objects, sep=' ', end = '\n', file = sys.stdout, flush = False)
> 
> *object - Any number of values or vairables to be output, separated by commas. Gets converted to strings automatically.
> sep - Ths string literal is inserted in between each of the values. space char by default
> end - Ths string literal is inserted at the end. By deault is newline
> file - standard output by default. But can take file reference, sys.stderr, memory buffers, network sockets
> flush - forces the buffer to flush to the output stream immediately
> 
> returns - None
> ```
> 


# Case Studies

```python
print("Hello", "World")
print("Hello","World", sep="..", end="!!!")
```

> [!output|success]+ Output · Python · 3 ms · Dec 12, 6:47 PM
>
>     Hello World
>     Hello..World!!!


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
