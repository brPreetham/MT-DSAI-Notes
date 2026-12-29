---
{"dg-publish":true,"permalink":"/notes/code-block-leader-and-suite/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.356+05:30","updated":"2026-12-29T16:26:03.357+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["02.Syntax & Structure"],"SubModule":["00."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Leader","Suite","Header","Block","CodeBlock"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Header and Block
> Header and Block - Work together to define a chunk of python code by grouping together a set of related statements.

> [!ABST] Header / Leader
> **Header** (aka **Leader**) - Is a single line of python code that  serves as the beginner for  a compound statement. 

> [!ABST] Block / Suite
> **Block** (aka **Suite**) - is a set of statements following the header/leader forming the body of code block.
> 
> 


# Breakdown

- Code Blocks are helpful to define functions, loops and conditional code blocks. 
- The leader/header always a single line  ending in a ':'
- Block/Suite can either span a single line or multiple lines.
- In Single line code block - suite follows the leader after : on the same line.
- When spanning multiple lines
	- Header sits on a starting line of code block.
	- Each line of the block will start on a separate line.
	- Each line should be indented to the same level
	- Each block may have several nested code blocks with in it,
	- A block ends when 
		- EOL is encountered.
		- A line of code is indented 1 or more level below other lines in the block

# Case Studies

## Single line code block

```python
def function1(): return 0  ## Single line code block def function1():  is the leader/header. return 0 is the suite/blcok.

print(function1())
```

## Multiline code block

```python
def func( a ):  ## Leader for code block 1
	## Code block 1
	if  a > 10 :
		## Nested code block in code block1
		print("Input > 10")
	else : ## Ends the previous block due to indentation level. Also starts a new leader
		## Another nexted block
		print("Input < 10")
## Both code blocks end here as the indentation is lesser than the both code blocks.
func(1)
```


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
