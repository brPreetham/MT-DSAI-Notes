---
{"dg-publish":true,"permalink":"/notes/file-handling-cursor-repositioning-seek/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.622+05:30","updated":"2026-12-29T16:26:03.624+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["08. I/O & System interaction"],"SubModule":["02.04 File operations."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["file reading","File Reading"]}}
---

# Abstract

> [!ABST] Read/write position seeking 
> The current position of the cursor keeps advancing as we read and write from the file
> Seek function provides a way to reposition the file pointer to appropriate  position in the open file. 
> This allows us to jump to read and write from specific position in the file.


# Breakdown

> [!NOTE]
> ```
> file.seek(offset, whence=0)
> ```
> • offset: The number of bytes to move the pointer. (Can be negative when moving backward from the current position or end of the file).
> • whence (optional, defaults to 0): The reference point from which offset is calculated:
> >• 0 (os.SEEK_SET): Start of the file (default).
> >• 1 (os.SEEK_CUR): Current position of the pointer.
> >• 2 (os.SEEK_END): End of the file.
>
• Return value: Returns the new absolute position of the pointer (in bytes from the start of the file).

# Case Studies

```python
```


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
