---
{"dg-publish":true,"permalink":"/notes/exercise-pds-file-handling/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.517+05:30","updated":"2026-12-29T16:26:03.518+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Module":["08. I/O & System interaction"],"SubModule":["99.Exercises"],"Status":["TODO"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---


# Abstract

# Breakdown

# Case Studies

Problems on Files:
Solutions are available in this link:
<https://drive.google.com/file/d/1qXcU0VTS6d0E_ZKM4hjQ0G0ZC2QFjEiv/view?usp=drive_link>

## 1

Count the number of times the word - python is repeated in a file called python_programming.txt.

```python
fr = open("../_Attachments/python_programming.txt","r")
lines = fr.read()
print(f"Python word count in the file {lines.lower().count("python")}")
fr.close()
```

> [!output|success]+ Output · Python · 2 ms · Dec 11, 10:02 PM
>
>     Python word count in the file 8

## 2

Print the count of words which starts with the letter ‘p’ from the file
python_programming.txt. This count must be written to a new file p_count.txt.

```python
fr = open("../_Attachments/python_programming.txt","r")
lines = fr.readlines()
count  = 0
for line in lines:
 for word in line:
  if word.startswith('p'):
   count +=1
print(f" Count of Words beginning with p is { count }")
fr.close()
```

> [!output|success]+ Output · Python · 8 ms · Dec 11, 10:08 PM
>
>      Count of Words beginning with p is 6

## 3

Find the number of characters and words in a file data.txt. Write this count to a new file.

```python
fr = open("../_Attachments/python_programming.txt","r")
filecontent = fr.read()
word_list = filecontent.split()
count_chars = len(filecontent)
count_words = len(word_list)
fr.close()
fw = open("../_Attachments/count.txt","w")
print(f" Count chars in file python_programming.txt {count_chars}", file=fw)
print(f" Word Count in file python_programming.txt {count_words}", file=fw)

fw.close()

```

## 4

Copy the contents of one file to another file. Read the contents from the copied file
and display the contents on the terminal.

```python
fr = open("../_Attachments/python_programming.txt","r")
fw = open("../_Attachments/count.txt","w")
filecontent = fr.read()
fw.write(filecontent)
fr.close()
fw.close()
fr = open("../_Attachments/count.txt","r")
print(fr.read())
fr.close()


```

> [!output|success]+ Output · Python · 21 ms · Dec 11, 10:22 PM
>
>     This is a test file.
>     The content are really dummy.
>     Testing for the python program
>     FIle handling check
>     For my Python for data science course.
>     Python is such a cool language to work with.
>     I really like python
>     This is a test file.
>     The content are really dummy.
>     Testing for the python program
>     FIle handling check
>     For my Python for data science course.
>     Python is such a cool language to work with.
>     I really like python

## 5

Given a file matches.csv, find the number of matches played in 2009.

```python
import csv
with open("../_Attachments/data/matches.csv","r") as fp:
  reader = csv.DictReader(fp)
  count = 0
  for row in reader :
    if row["season"] == "2009" :
      count +=1
  print("Number of matches played in 2009 : ", count)
```

> [!output|success]+ Output · Python · 959 ms · Dec 13, 10:07 PM
>
>     Number of matches played in 2009 :  57

## 6

Create a file called input.txt with the contents “Keep apple and orange in the basket”.
Read the file input.txt. Create a new file named vowels.txt, which contain only those
words which start with a lowercase vowel (i.e. with 'a', 'e', 'i', 'o', ‘u’)
Output : The vowel.txt shall contain
“apple and orange in”

```python
with open("../_Attachments/data/input.txt","w") as fp:
  print("Keep apple and orange in the basket",file=fp)

with open("../_Attachments/data/vowels.txt","w") as fw, open("../_Attachments/data/input.txt","r") as fr:
  content = fr.read().split()
  for word in content:
    if word[0] in ('aeiou'):
      print(word,file=fw)
```

## 7

Find the length of the longest word in a text file along with the longest word.
```python 
with open("../_Attachments/data/input.txt","r") as fr:
	content = fr.read().split()
	longest_word =""
	for word in content :
		if len(word) > len(longest_word) :
			longest_word = word
	print("Longest word is" , longest_word, " len is ", len(longest_word))
```

> [!output|success]+ Output · Python · 10 ms · Dec 13, 10:23 PM
>
>     Longest word is orange  len is  6

## 8

Create a file called myfile.txt. Read the contents from the user and write the same to
that file till user says stop. Open this file and print the contents of the file to the
terminal. Also print the number of words in the file.
```python
with open("../_Attachments/data/myfile.txt","w") as fp:
	print()
```
# Diverse

---

# References

Derived From ::
Related To ::
Leads To ::
Opposes ::
