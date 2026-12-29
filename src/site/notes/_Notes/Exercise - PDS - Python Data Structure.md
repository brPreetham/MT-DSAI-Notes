---
{"dg-publish":true,"permalink":"/notes/exercise-pds-python-data-structure/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.558+05:30","updated":"2026-12-29T16:26:03.559+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["04.Data Types"],"SubModule":["99.Exercise"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null,"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---


1a. Mention any 4 characteristics of Lists in Python – 4 Marks
	- Mutable.
	- Indexable.
	- Data can be repeated .
	- Sliceable 

1b. Say True or False: - 5 marks
i) Set is mutable
 - True
ii) Tuple is immutable
 - True
iii) The function input() returns a list type.
- False
iv) The function print() uses sep and end as keyword arguments
 - True
v) print(type(10)) results in <class ‘tuple’>
- False

1c. List any five functions/operations related to string type in python. – 5 Marks
- s.toupper()
- len(s)
- s.find()
- s.strip()
- s.isdigit()
1d. Given a list, Marks = [99,45,56,78,100] , Write python expressions to do the following. – 6 Marks
i) Display the Maximum marks
- print("Max Marks"max(Marks))
ii) Display the Average of all marks
- print("Average : ", sum(Marks)/len(Marks))
iii) Display the number of subjects for which the marks have been stored.
- print("Number of Subjects:",len(Marks))
iv) Display the Marks in ascending order.
- print("Sorted marks : ", sorted(Marks))
v) Add marks of new subject at the end of this list and display the new list.
- Marks.append( 20)
- print(Marks)
 
1e) Write the output of each expression. – 5 Marks
Given d1 = {"r":"red","g":"gren","b":"blue","r":"dark orange"}
i) print(len(d1))
- 4
ii) print(d1["r"])
- 'dark orange'
iii) print(d1.items())
- \[('r','red'),('g','green'),('b','blue'),('r','dark orange')]
iv) print(d1.keys())
- \['r,'g','b']
v) print(d1.reverse())
- {"r":"dark orange","b":"blue","g":"green"}

Note: 
1. The dictionary has two assignment to the same key. Hence only the later assignment survives.
2. d1.items produces a list of tuples.


---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
