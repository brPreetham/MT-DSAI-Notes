---
{"dg-publish":true,"permalink":"/notes/comments-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.368+05:30","updated":"2026-12-29T16:26:03.368+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["01.Fundamentals"],"SubModule":["03.Lexical Elements"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Comments"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Comments 
> Are Non executable elements of the python program. The interpreter simply ignore the comments line.  They serve as notes, reminders and documentation for human programmer


# Breakdown

## Single line Comments ' # '
- Single line Comment begin with #. Interpreter ignores any written after the # .
- Comments can be their own line 
- Comment may follow a expression or a statement and is called in line comments

### Comment Block ''' or """ (triple quotes)
- Block of comment can start with three single quote ''' or three  double quote """ 
- Comment block will be end on the matching triple quote 
- Comment block shall only start on a fresh line. 

# Case Studies

##  Comments with  \#

```python
# Full line comment. 
##########################
x = 10 # In line comment. 
##########################
# Multi 
# Line
# Coment.
###########################
```

## Block comments  with  '''

```python
'''
A 
 block
     of 
       comments 
'''
###########################
''' "Block comments with quotes" '''
###########################
a = 3 

'''Block of comments on
Multiple line starting from a 
line with code. 
'''
###########################
```

## Block comments with """

```python
###########################
a = 20 
""" Block of comments """ 
###########################
a = 20 
""" 
Block 
	 of 
		comments 
""" 
###########################
```

## Invalid Comments

```python
a = 10 ''' Block comments should start on a fresh line. So this is invalid '''
```

```python
 ''' Block comments should not have any identation before them. This is invalid'''
a = 10
```

# Diverse




---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: 
Leads To :: 
Opposes :: 
