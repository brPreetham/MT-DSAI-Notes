---
{"dg-publish":true,"permalink":"/notes/csv-file-handling/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.429+05:30","updated":"2026-12-29T16:26:03.431+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["08. I/O & System interaction"],"SubModule":["02.05 File operations."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Open function."]}}
---


# Abstract

> [!ABST] CSV File handling
> csv system package has functions which allows us to work with CSV file easily.

# Breakdown

## Open & Close

- Open & Close the file using the open() and fp.close() 
- csv functions operate on the file pointer returned by the open

## csv.reader() function

``` syntx csv.reader
csv.reader(csvfile, dialect='excel', **fmtparams )

Parameters:
csvfile - filepointer or iterable which give strings per row of csv
dialect - format specs of the csv. 
** fmtparam - Various params.
  delimiter - ',' by default. Can be set to '\t' or ';' in case of tab or ; seperated variable.
  <<Several other params>>
  
retuns : _csv.reader iterator object. list of strings returned as item of iterable representing a single row of csv data.
```

## csv.DictReader
- csv.DictReader(fp) -- creates csv.DictReader iterator object.  returns a dictionary with colname as keys and corresponding row items for values.
## csv.writer
- csv.writer(fp) -- creates a csvwriter object. 
- csv.writer.writerow() - writes a list of values as comma separated row in the file of fp.
- csv.writer.writerows() - writes a list of list of values as comma separated row in the file of fp.

## csv.DictWriter
- csv.DictWriter(fp, filedname=\[ColName1, ColName2.....\]) -- creates a csv.DictWriter object. 
- csv.DictWriter.writeheader() - writes "ColName1,Colname2..." row header to file.
- csv.DictWriter.writerows( list of dictionary with colnames for keys ) - writes a list of list of values as comma separated row in the file of fp.
- 
# Case Studies

## csv.reader

```python
import csv
with open("../_Attachments/data/matches.csv","r") as fp:
	csvfile = csv.reader(fp)
	print(next(csvfile)) ## prints the very first row. Most often its the header row. 
	print(next(csvfile)) ## Next row.

```

> [!output|success]+ Output · Python · 9 ms · Dec 13, 9:06 PM
>
>     ['id', 'season', 'city', 'date', 'team1', 'team2', 'toss_winner', 'toss_decision', 'result', 'dl_applied', 'winner', 'win_by_runs', 'win_by_wickets', 'player_of_match', 'venue', 'umpire1', 'umpire2', 'umpire3']
>     ['1', '2008', 'Bangalore', '4/18/2008', 'Kolkata Knight Riders', 'Royal Challengers Bangalore', 'Royal Challengers Bangalore', 'field', 'normal', '0', 'Kolkata Knight Riders', '140', '0', 'BB McCullum', 'M Chinnaswamy Stadium', 'Asad Rauf', 'RE Koertzen', '']

## csv.writer
```python
import csv
with open("../_Attachments/data/temp.csv","w+",newline="") as fp:
 writer = csv.writer(fp)
 writer.writerow(["City","MatchCount"])
 writer.writerow(["Bangalore",20])
 writer.writerow(["Mumbai",30])
 writer.writerows([["Chennai",30],["Kolata",24]])
 fp.seek(0,0)
 csvrows = csv.reader(fp)
 for row in csvrows:
	 print(row)
```

> [!output|success]+ Output · Python · 23 ms · Dec 13, 9:12 PM
>
>     ['City', 'MatchCount']
>     ['Bangalore', '20']
>     ['Mumbai', '30']
>     ['Chennai', '30']
>     ['Kolata', '24']

## csv.DictReader()

```python
import csv
with open("../_Attachments/data/matches.csv","r") as fp:
	csvfile = csv.DictReader(fp) 
	print(type(next(csvfile))) ## Next row.
	print(next(csvfile)) ## Each row is a dictionary indexed by column names. 
```

> [!output|success]+ Output · Python · 6 ms · Dec 13, 9:38 PM
>
>     {'id': '1', 'season': '2008', 'city': 'Bangalore', 'date': '4/18/2008', 'team1': 'Kolkata Knight Riders', 'team2': 'Royal Challengers Bangalore', 'toss_winner': 'Royal Challengers Bangalore', 'toss_decision': 'field', 'result': 'normal', 'dl_applied': '0', 'winner': 'Kolkata Knight Riders', 'win_by_runs': '140', 'win_by_wickets': '0', 'player_of_match': 'BB McCullum', 'venue': 'M Chinnaswamy Stadium', 'umpire1': 'Asad Rauf', 'umpire2': 'RE Koertzen', 'umpire3': ''}
>     <​class 'dict'>

## csv.DictWriter()

```python
### From the IPL matches csv file make a new database of Cities and the number of matches played 
### in the city and write it to a new csv file using dictreader and dictwriter function.
import csv
from collections import defaultdict
with open("../_Attachments/data/matches.csv","r") as fp:
  reader = csv.DictReader(fp)
  cityCount = defaultdict(int)
  for match in reader :
     cityCount[match["city"]] +=1

cityCountDictList  = [ {"City": x, "MatchCount": cityCount[x] } for x in cityCount ]

with open("../_Attachments/data/cityMatchCount.csv","w",newline="\n") as fp:
 writer = csv.DictWriter(fp,fieldnames = ["City","MatchCount"])
 writer.writeheader()
 writer.writerows(cityCountDictList)

with open("../_Attachments/data/cityMatchCount.csv","r") as fp:
	content = fp.read()	
	print(content)
```

> [!output|success]+ Output · Python · 9 ms · Dec 13, 9:56 PM
>
>     City,MatchCount
>     Bangalore,59
>     Chandigarh,42
>     Delhi,54
>     Mumbai,80
>     Kolkata,55
>     Jaipur,33
>     Hyderabad,41
>     Chennai,49
>     Cape Town,7
>     Port Elizabeth,7
>     Durban,15
>     Centurion,12
>     East London,3
>     Johannesburg,8
>     Kimberley,3
>     Bloemfontein,2
>     Ahmedabad,12
>     Cuttack,7
>     Nagpur,3
>     Dharamsala,9
>     Kochi,5
>     Indore,2
>     Visakhapatnam,11
>     Pune,25
>     Raipur,6
>     Ranchi,7
>     Abu Dhabi,7
>     Sharjah,6
>     Rajkot,5
>     Kanpur,2

# Diverse

---

# References

Derived From ::
Related To ::
Leads To ::
Opposes ::
