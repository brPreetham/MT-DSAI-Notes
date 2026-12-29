---
{"dg-publish":true,"permalink":"/notes/session-pds-05-revision/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.271+05:30","updated":"2026-12-29T16:26:03.272+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 04"],"Module":["00.Tasks"],"SubModule":null,"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---

# Abstract

# Breakdown
# Case Studies

```python
import pandas as pd
df1 = pd.DataFrame({"Name":["A","B","C"], "Age":[20,21,19],"Marks":[90,25,80] })
df2 = pd.DataFrame({"Name":["a","b","c"], "Age":[19,20,21],"Marks":[91,21,81],"Address":["BSK","VjyNgr","Jyngr"] })
print(df1)
print(df2)
df3 = pd.concat([df1,df2])
print(df3)
```

## Pivot table

```python
import pandas as pd
data ={"City":["1","2","2","1"], "Category":["A","B","A","B"], "Sales":[10000,20000,30000, 40000]}
df = pd.DataFrame(data)
# find the total sales for each city : ctiy, categor, sales
dfp = pd.pivot_table(df, values ="Sales", index ="City", columns="Category",aggfunc="sum",margins=True)
print(dfp)

## Count the number of the transacation for each city and category
df1 = pd.pivot_table(df, values ="Sales", index ="City", columns="Category",aggfunc="count",margins=True)
print(df1)
## Display the max sales.
df2 = pd.pivot_table(df, values ="Sales", index ="City", columns="Category",aggfunc="max",margins=True)
print(df2)
```

## handling duplicates

```python
import pandas as pd
data ={"City":["1","1","2","2","1","1"], "Category":["A","A","B","A","B","B"], "Sales":[10000,10000,20000,30000, 40000,40000]}
df = pd.DataFrame(data)
# find the total sales for each city : ctiy, categor, sales
print(f"Number of duplicated rows : {df.duplicated().sum()}")
df = df.drop_duplicates()
print(df)
```

## Grouping : by cols

```python
import pandas as pd
data ={"City":["1","1","2","2","1","1"], "Category":["A","A","B","A","B","B"], "Sales":[10000,10000,20000,30000, 40000,40000]}
df = pd.DataFrame(data)
df = df.drop_duplicates()
## find the total salse for each category
result = df.groupby("City")["Sales"].sum()
print(f"{result}")
print(f"{type(result)}")
result = df.groupby("City")["Sales"].sum().to_frame()
print(f"{result}")
print(f"{type(result)}")
```



``` python 
s1 = set([1,2,3])
s1 = set([1,2,3, [1,2,3]])
```


# Diverse




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
