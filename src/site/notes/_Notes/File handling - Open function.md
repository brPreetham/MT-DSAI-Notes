---
{"dg-publish":true,"permalink":"/notes/file-handling-open-function/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.631+05:30","updated":"2026-12-29T16:26:03.633+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["08. I/O & System interaction"],"SubModule":["02.01 File operations."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Open function."]}}
---


# Abstract

> [!ABST] open function
> open function opens a give file and returns a file point to the opened file.

# Breakdown

## Open

```syntax open()
filepointer = open(file, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)

file : file name or file descriptr of the file (Controlled by closeFd)
mode : mode of opening the file.
 'r' : readonly
 'w' : writeonly
 'a' :  Append
 'x' :  Exclusive creation
 'b'/'t': Binary or test mode - combined with r or w to form rb,rt, wb,wt
 '+': Updating - allow both reading and writing eg 'r+' 'w+'
buffering = -1: buffering policy how much to buffer before acutally reading/writing to file.
   0 - off
   1 - line bufferring in text mode
   >1  - chunk size for the buffer to read/write
errors=None : Specifies how encoding decoding errors are handled.
 'strict'
 'ignore'
 'replace'
newline = None : How universal newlines mode works
 None  - Do nothing to hande new lines in text mode
 ''  - insert nothing for ending the new line
 '\n' - insert newline at the end of the lin
 '\r' - Carriage returen
 '\r\n' - newline and carriage return
closefd = True : File pointer /file descriptor is passed insted of filename in file argument.
opener = None : Custom callable (callback ) function tha returns to open file and return fd.

```

## Close

```syntax close()
filepointer.close()

No parameters 
```

## Modes of handling file

| **mode**                | **mnemonic** | **reading** | **writing** | **File Existing**         | **File Not Existing**       | **Default Pointer Position** |
| ----------------------- | ------------ | ----------- | ----------- | ------------------------- | --------------------------- | ---------------------------- |
| readonly                | `"r"`        | ✅          | ❌          | Opens normally            | Error (`FileNotFoundError`) | Beginning                    |
| writeonly               | `"w"`        | ❌          | ✅          | Purge Contents            | Creates new file            | Beginning                    |
| append                  | `"a"`        | ❌          | ✅          | Keep contents             | Creates new file            | End                          |
| exclusive creation      | `"x"`        | ❌          | ✅          | Error (`FileExistsError`) | Creates new file            | Beginning                    |
| read & write            | `"r+"`       | ✅          | ✅          | Keep contents             | Error (`FileNotFoundError`) | Beginning                    |
| write & read            | `"w+"`       | ✅          | ✅          | Purge Contents            | Creates new file            | Beginning                    |
| append & read           | `"a+"`       | ✅          | ✅          | Keep contents             | Creates new file            | End                          |
| exclusive create & read | `"x+"`       | ✅          | ✅          | Error (`FileExistsError`) | Creates new file            | Beginning                    |

## Standard Pattern (with open(..))

- Open is used often with "with" to form a suite
- file operations (read/write) happen with in the block
- file handle is automatically closed by python at the end of with block.
- This prevents unintended file operations.

# Case Studies

## Open and close

```python
fp= open("../_Attachments/data/numbers.txt")
### Do any operation with file.
fp.close() ## close the file handle

```

```python
with open("../_Attachments/data/numbers.txt") as fp :
  print(f"Inside with : {fp =}") 
print(f"Outside with : {fp =}") ## fp.close() Automatically called before exiting the with block.

```

# Diverse

---

# References

Derived From ::
Related To ::
Leads To ::
Opposes ::
