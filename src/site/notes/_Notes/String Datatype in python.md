---
{"dg-publish":true,"permalink":"/notes/string-datatype-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.104+05:30","updated":"2026-12-29T16:26:04.104+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["04.Data Types"],"SubModule":["02.Sequence Types"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["String Datatype"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] String Datatype
> Stores text strings. It is a immutable data type although made from a series of character. Order of individual elements matter. (Ordered, Immutable,)


# Breakdown

Keyword : str
constructor : str() 

# Case Studies

```python
a = str("Hello WOrld")
b = "Hello"
c = "Hello" 
print(a,b,c)
```

```python
s1 = "dd","mm","yyyy"
print(s1)
sep = ":"
print(sep.join(s1))
print(type(s1))
```

```python
print( "This is my string".split(" ") )
```

```python
strg = "This**is** my** string"
strg.strip("*") ##??????
```



# Diverse

## Functions 

### Case conversion
- str1.upper() 
- str1.lower()
- str2.capitalize()
- str2.title() - title case
- str2.swapcase() 
- str2.casefold()  - Aggressive unicode conversion to English roman alphabets
### Trimming and padding
- .strip() - strip whitespces/given character leading and trailing   "  hi " -> "hi"
- .lstrip() - strip only leading spaces/character
- .rstrip() - strip only leading spaces/character
- .center(width,fillchar) - pads spaces/character at either ends making the new string "width" long and centered
- .zfill(width ) - pads leading zero for numeric string to make it "width" length long
### Search & replace
-  .replace(old, new) - "banana".replace('a', 'o') == bonona
-  .find(sub) - returns index of sub string, -1 if not found. "banana".find('ana') == 1
-  .index(sub) - same as find but "valueError" raised instead of -1
- .count( sub ) -  returns the count (non-overlapping count) of the substring inthe string
- .stratswith(prfix) - true if string starts with given prefix
- .endswith(suffx) - true if string starts with given suffix

### split and join
 - str.join(str1) - Joins a strings in str1 by placing str in betwen them
 - str.split(CharToSplitOn)  - Splits based on the provided character. and provides a list
 - str.splitlines()  - Splits on \n or  \r\n into list 
 - .partition(sep) - Gives a tuple of 3 strings (beforeSep, sep, afterSep)

### Validating. 
- isalpha() - alphabets only
- isalnum() - alpha numeric
- isdigit() - numberic chars only
- isupper() - upper case
- islower() - lower case

### formating and encoding
- .format(*args) = formats into place holders . ex; "hi {}".format("sam") --> hi sam... but this is replaced by f-strings in modern python
- .removeprefix( prefix) / removesuffix- cleanly removes prefix - "file.py".removesuffix("py") -- "file"
- .encode(encoding) - changes encoding to given encoding default is 'utf-8'

---
# References
Derived From :: [[_Notes/Non-Primitive Datatypes in Python\|Non-Primitive Datatypes in Python]]
Related To :: 
Leads To :: 
Opposes :: 
