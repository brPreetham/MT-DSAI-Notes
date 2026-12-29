---
{"dg-publish":true,"permalink":"/notes/input-function-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.718+05:30","updated":"2026-12-29T16:26:03.719+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["08. I/O & System interaction"],"SubModule":["01.01 Basic IO"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["print fucntion","basic output"]}}
---

# Abstract

> [!ABST] input function
> Primary means of interactively getting inputs from the user.
> Has the ability to print a prompt message. And it always returns the user the inputs as string literal
> 


# Breakdown

> [!NOTE] Syntax
> ``` 
> input(prompt="")
> 
> prompt - defaults to empty string. Or programmer given prompt to display.
> 
> returns - String literl as input from user.
> ```
> 


# Case Studies

```python
print("Enter any thing ")
a = input()
print("Entered Value is ", a)

a = input("Enter anything ")
print("Entered Value is ", a)

```

> [!output|success]+ Output · Python · 2.83 s · Dec 12, 6:54 PM
>
>     Enter any thing 
>     aaa
>     Entered Value is  aaa
>     Enter anythingaaa
>     Entered Value is  aaa


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
