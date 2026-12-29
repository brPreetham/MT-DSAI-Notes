---
{"dg-publish":true,"permalink":"/notes/pds-unit4-case-study/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.915+05:30","updated":"2026-12-29T16:26:03.915+05:30","dg-note-properties":{"Status":["InProgress"],"Subject":["PDS"],"Semester":["Sem 1"],"Session":["Session 03"],"Module":["00.Tasks"],"SubModule":null,"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---


<https://drive.google.com/drive/folders/1ff-pkHINCq6AtiBzRo2R3aaRRqvxivp2#> Abstract

## Case Study 1: Vibration Analysis of Rotating Machines

Problem Statement: A mechanical industry monitors vibration levels of rotating machines to
detect imbalance and mechanical faults. Four machines are monitored for vibration amplitude
(mm/s) over 7 time intervals. Using NumPy, develop a system to:

1. Store vibration readings in a NumPy matrix from the CSV file – vibration_data.csv
2. Calculate:
   1. Average vibration of each machine
   2. Maximum vibration recorded
   3. Standard deviation of vibration
3. Identify machines with dangerous vibration levels (> 12 mm/s)
4. Determine the most stable machine (least variation)

```python
import csv
with open("../_Attachments/data/Machinedata.csv","r") as fp:
  csv.reader(fp)

```

