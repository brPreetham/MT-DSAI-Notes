---
{"dg-publish":true,"permalink":"/notes/modules-and-packages/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.809+05:30","updated":"2026-12-29T16:26:03.810+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["09. Modules & Packages"],"SubModule":["00."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Modules","modules","Module","module"]}}
---

# Abstract

> [!ABST] Modules  & Package
> Module is a single python source file containing functions, classes, and variables. 
> A package is a folder containing one or more modules.  Which can further contain nested package called sub-packages.
> 
> A module may be a part of packages contain other related modules
> A package/module can be imported into another module to use the functionality that the module offers.


# Breakdown

## Importing a module/package

Keyword
- "import" keyword can be used to import a module inside another. 
	-  import math 
	- import adds the symbols to global namespace.
- "as" keyword can be used to manage the naming clashes.
	- import math as mt
- Any function inside the imported module can be used by prefixing the module name to that of module name.
	- import math
		- math.add(4,3)
	- import math as mt
		- mt.add(4,3)
Execution
- Upon importing the module any runnable code in the module is executed. 
	- This may be used for initialization of the module
-  \_\_init\_\_.py is run upon importing a package
	- This is used to init the package
- Upon importing python compiles the modules to bin file 
	- compile bin file is placed in package folder. 
	- Function call and variable is referred to this fuction.
- CAUTION: any changes to the modules after importing will not get reflected in loaded module
	- Module needs to be reloaded in such a case. 
		- import importlib
		- importlib.reload(module_to_reload)  ## Pass module name not string.
	- subpackages need to be explicitly reloaded.

## Using specific functions and variables from a module. 

- "from" and "import" keywords can be used together to refer to a specific functions.
- This allows use the function/variable name directly without prefixing with module name.
	- from math import add, PI
		- add(PI,PI)

## Classification of modules 

- User defined
	- written by the user to better organize his code
- Builtins
	- comes pre-installed with python
	- example: math, os, datetime.
- third party
	- written by other users or community of python programmers. 
	- ex: numpy ... both a module and package.
	- These needs to be installed separately vis pip to use.
		- command : pip install < module name >
	- About 165k 3rd party packages are available to be installed with pip.

## \_\_name\_\_ == "\_\_main\_\_" guard

- Any runnable (i.e main code outside all function) in a module is executed upon loading module/package.
- To guard against running test code in a module python uses \_\_name\_\_ as a gaurd.
	-  \_\_name\_\_ evaluates to "\_\_main\_\_" only if the module is executed standalone as a main program
	-  \_\_name\_\_ evaluates to "\_\_modulename\_\_" of the module name 
- Programmer use the following code block to run test code. 
``` 
if __name__ == "__main__":
	## Run test code here
	## This code is executed only when executing module in standalone mode. 
	## This code is skipped when the module is imported from another.
```

# Case Studies

```python
import math
print(math.pow(5,2))

import math as mt
print(mt.pow(4,2))

from math import pow as power
print(power(3,2))

print(globals()) ## Check for the symbols added after import in the global namespace.
```

> [!output|success]+ Output · Python · 7 ms · Dec 14, 10:57 AM
>
>     25.0
>     16.0
>     9.0
>     {'__name__': '__main__', '__builtins__': <​module 'builtins' (built-in)>, 'mt': <​module 'math' (built-in)>, 'math': <​module 'math' (built-in)>, 'power': <​built-in function pow>, '_': 1.0}


# Diverse


---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
