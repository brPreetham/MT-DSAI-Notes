---
{"dg-publish":true,"permalink":"/notes/file-handling-reading/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.639+05:30","updated":"2026-12-29T16:26:03.640+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["08. I/O & System interaction"],"SubModule":["02.02 File operations."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["file reading","File Reading"]}}
---

# Abstract

> [!ABST] file reading function
> Python offers several inbuilt functions for reading the content of the file.
>  read() -- reads all the content of the file in one shot
>  readline() -- reads a line from the text file
>  readlines() -- reads all the lines from the file as a list of strings.


# Breakdown

``` syntax
content = filepointer.read( size = -1) ## re
content = filepointer.readline( size = -1)
content = filepointer.readlines( hint = -1)

filepointer: Open file pointer
size =-1 : The max number of chars/bytes to read from file. Function stops from reading more. deafult no limits.
hint =-1 : The approximate number of chars/bytes to read from file. Function stops from reading more. deafult no limits.
```

## Various file reading function

| **Method**               | **Basic Description**                                                                 | **Return Type**    | **Best Used For**                                        | **Memory Impact**             |
| ------------------------ | ------------------------------------------------------------------------------------- | ------------------ | -------------------------------------------------------- | ----------------------------- |
| **`read(size=-1)`**      | Reads the entire file (or up to `size` <br>characters/bytes) as one continuous block. | `str` (or `bytes`) | Small files you want <br>as a single string              | Loads entire file into RAM    |
| **`readline(size=-1)`**  | Reads a single line up to and including the <br>newline (`\n`) character.             | `str` (or `bytes`) | Reading step-by-step or <br>checking headers             | Very low (one line at a time) |
| **`readlines(hint=-1)`** | Reads all remaining lines and stores each<br>line as an element in a list.            | `list` of `str`    | Indexing or slicing specific<br>lines (e.g., `lines[0]`) | Loads entire file into RAM    |

# Case Studies
See file write for examples
```python
```


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
