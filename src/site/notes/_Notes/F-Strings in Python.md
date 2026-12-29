---
{"dg-publish":true,"permalink":"/notes/f-strings-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.614+05:30","updated":"2026-12-29T16:26:03.616+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["01.Fundamentals"],"SubModule":["03.Lexical Elements"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["f-strings","Formatted Strings","F-Strings","f strings","F Strings"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] F-String or Formatted Strings
> Fast, readable way to embed python to [[_Notes/Expressions in Python\|Expressions]] directly inside string literals.
> 


> [!NOTE] F-String Syntax
> ```python
> f"This is my string literal with my {embedded_expression}"
> ```

# Breakdown

- Python interpreter looks for the {} treats everything within {} as an expression.
- Python evaluates the expression to a value and replaces {} with the string-ified value of the expression  inside the string literal.
- Use {{  to escape the replacement and print literal {
- Self documenting debugging -  Using = inside {} triggers python to display the expression a string and expression values after the = 
- Conversion flags
	- !s --> {expression!s}  : outputs string value - human readable
	- !r --> {expression!r}  : outputs developer focussed representation of  string - " 'hello\n' "
	- !a -> {expression!a} : Prints values of non-ascii characters
- Formatting numbers and dates
	- This literally does the same job as % in C printf
	- Can be used to specify 
		- Decimal point precision 
		- Text Alignment
		- Percentage format
		- Padding and filling 
		- Number base - binary, hexa or oct
		- Date formatting
		- Thousand's place separator.

> [!NOTE]
> | Use Case                | Syntax              | Example Code           | Output                |
> | ----------------------- | ------------------- | ---------------------- | --------------------- |
> | **Decimal precision**   | `:.Nf`              | `f"{3.14159:.2f}"`     | `'3.14'`              |
> | **Thousands separator** | `:,` or `:_`        | `f"{1000000:,}"`       | `'1,000,000'`         |
> | **Percentage**          | `:.N%`              | `f"{0.856:.1%}"`       | `'85.6%'`             |
> | **Zero padding**        | `:0Nd`              | `f"{42:05d}"`          | `'00042'`             |
> | **Alignment & fill**    | `:[char]< / > / ^N` | `f"{'hi':*^6}"`        | `'**hi**'`            |
> | **Number bases**        | `:b` or `:x` or `:o`  | `f"{255:x}"`           | `'ff'`                |
> | **Date formatting**     | `:%Y-%m-%d`         | `f"{today:%B %d, %Y}"` | `'December 10, 2026'` |

- Quotes can be used within f strings without escaping
- Escape characters like \t or \n are not allowed inside {}
- We can use # to comment
- Multiline - f string can be spread over multiple line.

Do not use f-strings 
- SQL Queries - SQL injection vulnerabilities.
- 

# Case Studies

## Basic Example

```python
Var1 = 10
Var2 = 20

print(f"{{Var1}} = {Var1} and {{Var2}} = {Var2} => Sum = {Var1+Var2}")
```

> [!output|success]+ Output · Python · 9 ms · Dec 10, 12:28 PM
>
>     {Var1} = 10 and {Var2} = 20 => Sum = 30


## Self documenting debugging  using {  =}
This feature is added in 3.8 where = within {} triggers python to print the expression as a literal followed by it value

```python
var1 =10
var2 = 20
print(f"{var1 =}  and {var2=} , {var1+var2=}")
print(f" {30+40=}")
```

> [!output|success]+ Output · Python · 7 ms · Dec 10, 12:32 PM
>
>     var1 =10  and var2=20 , var1+var2=30
>      30+40=70

## Conversion flags
```python
Hello = "Hello 🌍 \n"
print(f"{Hello!s}")  ## Print the newline character 
print(f"{Hello!r}") 
print(f"{Hello!a}")
```

> [!output|success]+ Output · Python · 55 ms · Dec 10, 12:41 PM
>
>     Hello 🌍 
>     
>     'Hello 🌍 \n'
>     'Hello \U0001f30d \n'

## Formatting

```Python
print(f"{100.25:.1f}")
print(f"{100:06f}")
print(f"{100:x}")
```

> [!output|error]+ Output · Python · error · Dec 10, 1:10 PM
>
>     100.2
>     100.000000
>     64
>     Traceback (most recent call last):
>       File "<​cell 54>", line 4, in <​module>
>         print(f"{"10-12-27":%m,%y}")
>                 ^^^^^^^^^^^^^^^^^^
>     ValueError: Invalid format specifier '%m,%y' for object of type 'str'



# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
