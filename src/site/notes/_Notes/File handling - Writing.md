---
{"dg-publish":true,"permalink":"/notes/file-handling-writing/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.645+05:30","updated":"2026-12-29T16:26:03.647+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["08. I/O & System interaction"],"SubModule":["02.03 File operations."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["file reading","File Reading"]}}
---

# Abstract

> [!ABST] file writing functions
> Python offers several inbuilt functions for writing the content to the file.
>  write() -- reads single block of given content to the file .
>  writelines() -- writes  all items from an iterable of string type to the file back to back.
>  print() -- formats and writes objects to the file its a build in function.


# Breakdown

## Various file writing function

| **Method**               | **Basic Description**                                                                           | **Accepts**                                   | **Return Value**               | **Adds `\n` Automatically?** |
| ------------------------ | ----------------------------------------------------------------------------------------------- | --------------------------------------------- | ------------------------------ | ---------------------------- |
| **`write(s)`**           | Writes a single block of <br>text or bytes to the file.                                         | `str` (or `bytes`)                            | `int` <br>(char/bytes written) | ❌ No                         |
| **`writelines(lines)`**  | Writes all items from an <br>iterable of strings/bytes <br>back-to-back.                        | Iterable of `str` <br>(or `bytes`)            | `None`                         | ❌ No                         |
| **`print(..., file=f)`** | Formats and writes objects <br>to a file stream <br>(built-in function, <br>not a file method). | Any objects <br>(auto-converted <br>to `str`) | `None`                         | ✅ Yes (`end='\n'`)           |
| ~~**`writeline()~~       | Not a valid function<br>writelines already does this <br>job.                                   |                                               |                                |                              |
# Case Studies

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

> [!output|success]+ Output · Python · 479 ms · Dec 13, 9:02 PM
>
>     Sum of numbers sum(nums) = 74


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
