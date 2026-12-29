---
{"dg-publish":true,"permalink":"/notes/mode/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.806+05:30","updated":"2026-12-29T16:26:03.806+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["00.Measure of Central Tendency"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---

# Abstract

> [!NOTE] Mode
> Mode is the most frequently occurring values in the data set / sample. 


---
# Breakdown

There may be multiple frequently occurring data. In this case it is called Multi-Modal

---
# Case Studies

> [!NOTE] Example
> $$
#import "@preview/statastic:1.0.0"
#let dataset1=( 1,2,3,4,4,5,6 )
#let dataset2=( 1,2,3,4,4,5,6,7,7)
#let dataset3=( 1,2,3,4,4,5,6,7,7,8,8,8)
#{
   [
   Mode #dataset1 = #statastic.arrayIntMode(dataset1)  \
   Mode #dataset2 = #statastic.arrayIntMode(dataset2) Multimodal \
   Mode #dataset3 = #statastic.arrayIntMode(dataset3) 
   ]
}
$$


---
# Diverse

> [!NOTE]
> Best suited central tendency for [[_Notes/Nominal variable\|Nominal Data]]


----
# References
Derived From :: [[_Notes/Measure of Central Tendency\|Measure of Central Tendency]]
Related To :: [[_Notes/Mean\|Mean]]   [[_Notes/Median\|Median]]
Leads To ::
Opposes ::