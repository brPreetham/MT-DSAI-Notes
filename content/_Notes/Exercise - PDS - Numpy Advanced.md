---
Subject:
  - PDS
Semester:
  - Sem 1
Session:
  - Session 03
Status:
  - Done
Module:
  - 10. Numpy
SubModule:
  - 99.02 Exercies
DueDate:
tags:
  - "#MTech"
  - "#DSAI"
  - "#PDS"
aliases:
---
# Advanced NumPy Questions
## Quarterly Reshaping and Reporting

Given:
monthly_sales = np.arange(101, 125)
Tasks:
1. Reshape the data into 4 quarters with 6 values each.
2. Find quarterly totals.
3. Find the quarter with highest sales.
4. Convert the matrix back to 1D using reshape(-1).

#PDSRevision flatten the n-d array to 1d using reshape(-1)
```python
import numpy as np
sales = np.arange(101, 125)
salesqly = sales.reshape((4,6))
salesqlysum = salesqly.sum(axis=1)
print(f" Sales by quaters {salesqly}")
print(f" Total by quaters {salesqlysum}")
print(f" Qs with Highest sales {salesqly[salesqlysum.argmax()]}")
print(f" Flatten sales data {salesqly.reshape(-1)}")
```



## Multi-Branch Revenue Comparison

Given:
revenue = np.array([[120,140,160,180],[100,130,150,170],[90,110,120,150]])
Tasks:
1. Normalize each branch revenue by its maximum value.
2. Find month-wise contribution percentage.
3. Identify branch-month combinations contributing above 35 percent.

```python
import numpy as np
r = np.array([[120,140,160,130],[100,130,150,180],[90,110,120,170]])
## Rows are branch. Cols are months
branches = np.array(["Branch A", "Branch B", "Branch C"])
months = np.array(["Jan", "Feb", "Mar","Apr"])

rbs = r.sum(axis = 1)
rbsn = np.round( (rbs/rbs.max()), 2)
rms = r.sum(axis = 0)
rmsc = r/rms
rbmc = np.round(r/rms,2)
bid, mid = np.where(rbmc > .35)
print(f" Total branchwise revenue:  {rbs}")
print(f" Total branchwise normalize revenue:  {rbsn}")
print(f" Total monthly Revenue : {rms}")
print(f" Total monthly  revenue contribution:  {np.round(rmsc * 100,2)}")
print(f" Month - Branch revenue contribution > 35%:  {list(zip(branches[bid].tolist(),months[mid].tolist()))}")
```




##  Sensor Matrix Classification

Given:
sensor = np.array([[12,15,14,16],[18,19,22,21],[9,10,11,10]])
Tasks:
1. Classify readings as Safe, Warning, or Critical
2. Find sensors with at least one critical reading.
3. Find sensors where all readings are above 10.

 #PDSRevision & or and: and operator evaluates the entire nparray to true / false raising a value error. & operator is overloaded in numpy for elementwise comparison
 #PDSRevision np.all row wise usage.
 
```python
import numpy as np
s = np.array([[12,15,14,16],[18,19,22,21],[9,10,11,10]])
## Convention : Row  -> Sensors  Col -> reading
sname = np.array(["S1","S2","S3"])
reading = np.array(["1","2","3","4"])

conds = [s<15, (s>=15) & (s<20), s>=20]  ### NOTE: & NOT and here.
labels = ["Safe","Warning","Critical"]
slbl = np.select(conds, labels, default = "Unknown") ## Note: default is mandatory

print(f"Raw Sensor data {s}")
print(f"Labelled Sensor data {slbl}")
sid,mid = np.where(slbl == "Critical")

print()
print(f"Sensors with atleast 1 critical value : { sname[list(set(sid))]}")
print()
smap = np.all(s > 10,axis=1)  ### NOTE: usage of np.all on individual rows. And it generate True/False value for each row. 
print(f"Sensors with all values greater than 10 : {sname[smap]}")
```



## Inventory Reordering System

Given:
stock = np.array([[20,50,10],[80,30,25],[15,60,40]])
Tasks:
1. Create a reorder mask for stock below 30.
2. Replace low-stock values with reorder level 100.
3. Count low-stock items per warehouse.

#PDSRevision Multiple fancy indexing  + assignment.

```python
import numpy as np
s = np.array([[20,50,10],[80,30,25],[15,60,40]])
roMask = np.where(s < 30, True, False)
r,c =np.where(s < 30)
print(f"Reorder Matrix: {roMask}")
print()
print(f"Reorder count : {np.count_nonzero(roMask)}")

print()
s[r.tolist(),c.tolist()] = 100 # Note: Fancy Indexing - Multiple
print(f"Restocked : {s}")
```


 
## Missing Value Imputation
Given:
data = np.array([[10,20,np.nan],[30,np.nan,50],[40,60,70]])
Tasks:
1. Find missing value locations.
2. Replace missing values with column means.
3. Find row-wise totals after imputation.

#PDSRevision you cannot compare data == np.nan use np.isnan() instead.
#PDSRevision use np.nanmean() to calculate mean without nan value. If we replace nan with 0 and calc avg then avg will be over 3 values instead of 2 that is wrong. 
#PDSRevision np.where can work with arrays for replacement data.

```python
import numpy as np
data = np.array([[10,20,np.nan],[30,np.nan,50],[40,60,70]])
## print(np.where ( data == np.nan ))  ## This will not work. nan value is not even considered. Use np.isnan() instead
r,c = np.where ( np.isnan(data) )
r = r.tolist()
c = c.tolist()
rc = list(zip(r,c))
print(f"0. Raw Data : {data}")
print()
print(f"1. Missing value location {rc}")
print()

#data[r,c] = 0
#data[r,c] = data.mean() ## Instead of avg over 2 values it does it for 3 including the 0 value. giving wrong mean

# 1. Calculate the mean of each column, ignoring NaNs
cmeans = np.nanmean(data,axis=0)
# 2. If nan Replace NaNs with the corresponding column mean otherwise use data
cleaned = np.where(np.isnan(data), cmeans,data)

print(f"2. Missing values with col mean :{cleaned} ")
print()

rsum = cleaned.sum(axis=1)
print(f"3. Row sum after Imputation :{rsum} ")
print()
```



## Customer Purchase Frequency
Given:
purchases = np.array([2,5,3,5,2,8,3,5,8,8,2])
Tasks:
1. Find unique purchase frequencies and their counts.
2. Identify the most common purchase frequency.
3. Sort frequencies in descending order of occurrence.

#PDSRevision  np.unique returns count,index,and values . argsort() returns sort order index list.

```python
import numpy as np
arr = np.array([2,5,3,0,5,2,8,3,5,8,8,2,5,8])
values, counts = np.unique(arr, return_counts=True)
mode = values[np.argwhere(counts == counts.max())].squeeze() 
print(f"\n1. Unique Purchases and Counts : {values}, {counts}")  
print(f"\n2. Most common frequency : {mode}")  
sortidx = np.argsort(-counts)
print(f"\n3.Unique Purchase and count (sorted descending): {values[sortidx]}, {counts[sortidx]}")
```



## Employee Bonus Computation
Given:
salary = np.array([50000,65000,80000,90000,120000])
performance = np.array([70,85,90,95,88])
Tasks:
1. Assign bonus rates based on performance.
2. Compute final salary after bonus.
3. Find employees whose final salary exceeds Rs. 1,00,000.

```python
import numpy as np
sal = np.array([95000,65000,80000,90000,120000])
perf = np.array([70,85,90,95,88])
maxBonus = .2 # Max of 10% of salary can earned as bonus
bonus  = np.round(sal * perf/100 * maxBonus, 2)  
fsal = sal + bonus

print(f"\n0. Base Salaries : {sal}")
print(f"\n1. Bonuses : {bonus}")
print(f"\n2. Final Salaries : {fsal}")
print(f"\n3. Employees with Final Salaries > 1,00,000  : {np.argwhere(fsal > 100000).squeeze()}")
```



## Correlation-Ready Data Preparation
Given:
x = np.array([10,20,30,40,50])
y = np.array([15,25,35,45,55])
Tasks:
1. Center both arrays by subtracting the mean.
2. Compute covariance numerator using vectorized operations.
3. Find whether both variables move in the same direction.

```python
import numpy as np
x = np.array([10,20,30,40,50])
y = np.array([15,25,35,45,55])

xc = x - x.mean() 
yc = y - y.mean() 
cov = (xc * yc).sum()/len(xc)
coeff = np.corrcoef(x,y)[0,1] # corrcoef returns 2x2 matrix of relation betwee x,x x,y , y,x and y,y. We choose x,y or y,x i.e [0,1] or [1,0] both are same.
direction = "Same" if coeff > .25 else "Opposite" if coeff < -.25  else "Neutral"
coeff = coeff * -1 if coeff < 0 else coeff
strength = "Strong" if coeff > .6 else "Weak" if .25 <= coeff <= .6  else "None"

print(f"\n0. Base data x , y: {x}, {y}")
print(f"\n1. Mean centered data : {xc}, {yc}")
print(f"\n2. Covariance : {cov}")
print(f"\n3. coeff(x,y) : {coeff}. Strength: {strength} Direction: {direction}") 
```



## Financial Portfolio Returns
Given:
prices = np.array([[100,105,110,115],[200,198,205,210],[50,55,53,60]])
Tasks:
1. Compute day-to-day returns.
2. Find asset with highest average return.
3. Find asset with highest volatility.

```python
import numpy as np
portfolio = np.array([[100,105,110,115],[200,198,205,210],[50,55,53,60]])
# Row -> Portfolio , Col -> Days.
basePrice = portfolio[:,0].reshape(3,1)
returns = portfolio - basePrice
percent_returns = returns/basePrice
finalReturns = percent_returns[:,3].reshape(3,1)
finalReturnsAbs = returns[:,3].reshape(3,1)
std = np.std(percent_returns, axis=1)
print(std)

print(f"\n0. Portfolio : {portfolio}")
print(f"\n1.1 Returns : {returns}")
print(f"\n1.2 Returns(percentages) : {percent_returns}")
print(f"\n2.1 Portfolio with Highest Returns(percentages) : {portfolio[np.argmax(finalReturns)]}")
print(f"\n2.2 Portfolio with Highest Returns(Absolute) : {portfolio[np.argmax(finalReturnsAbs)]}")
print(f"\n3 Portfolio with Maximum Volatility: {portfolio[np.argmax(std)]}")
```



## Log Data Anomaly Detection
Given:
logs = np.array([100,105,98,110,500,102,108,95,600])
Tasks:
1. Find mean and standard deviation.
2. Detect anomalies greater than mean + 2*std.
3. Print anomaly values and indices.

```python
import numpy as np
logs = np.array([100,105,98,110,500,102,108,95,600])
mean = logs.mean()
std = logs.std()
anamolies  = np.argwhere( np.abs(logs -  mean) > 2*std)
print(f"\n0. Data : {logs}")
print(f"\n1. Mean and Std : {mean}, {std}")
print(f"\n2. Anamolies and indices: {logs[anamolies]} , {anamolies}")
```



## Rank Products by Revenue
Given:
units = np.array([100,200,150,300])
price = np.array([20,15,25,10])
Tasks:
1. Compute revenue per product.
2. Sort products by revenue.
3. Find top 2 products.

```python
import numpy as np
units = np.array([100,200,150,300])
price = np.array([20,15,25,10])
prodrev = units * price 
sortidx = np.argsort(prodrev)
print(f"\n0. Units and Prices : {units}  , {price}")
print(f"\n1. Revenue product wise : {prodrev}")
print(f"\n2. Revenue product wise (sorted) : {prodrev[sortidx]}")
print(f"\n3. Top two revenue bringing products: {prodrev[sortidx][-2:]}")
```



## Matrix Broadcasting Challenge
Given:
scores = np.array([[80,90,70],[60,75,85]])
weights = np.array([0.3,0.4,0.3])
Tasks:

1. Use broadcasting to compute weighted scores.
2. Find final score per student.
3. Identify students with final score above 80.

```python
import numpy as np
scores = np.array([[80,90,70],[60,75,85]])
weights = np.array([0.3,0.4,0.3])
ws = scores  * weights
print(f"\n0. Scores and Weights : {scores}  , {weights}")
print(f"\n1. Weight Score : {ws}")
print(f"\n2. Sum of weighted scores:  {ws.sum(axis=1)}")
print(f"\n3. Student with weighted scores > 80:  {ws[np.argwhere(ws.sum(axis=1) > 80).squeeze()]}")
```




## Distance Computation
Given:
points = np.array([[1,2],[3,4],[5,6]])
ref = np.array([2,2])
Tasks:
1. Find Euclidean distance of each point from reference point.
2. Find nearest point.
3. Sort points based on distance.

```python
import numpy as np
points = np.array([[1,2],[12,13], [3,4],[5,6]])
ref = np.array([2,2])
diff = points - ref
edist = np.round(np.sqrt(diff[:,0] * diff[:,0] + diff[:,1]*diff[:,1]), 2)
sortidx = np.argsort(edist)

print(f"\n0. Points and Refe : {points}  , {ref}")
print(f"\n1. Euclidean Distance : {edist}")
print(f"\n2. Nearest to {ref} :  {points[np.argmin(edist)]}")
print(f"\n3. edist Sorted points :  {points[sortidx]}")
```



## Time-Series Rolling Window
Given:
sales = np.array([100,120,130,125,140,160,170])
Tasks:
21. Create 3-day moving averages using slicing.
22. Find periods where moving average exceeds 130.
23. Compare raw sales with moving average trend.

 #PDSRevision Shifted view of the np array
```python
import numpy as np
sales = np.array([100,120,130,125,140,160,170])
avg3 = np.round((sales[:-2] + sales[1:-1] + sales[2:])/3,2) ## Sumof( element(0 to last -2 ) , (1 to last -1) , (2 to last)))/3 .. we sacrifice first 2 elements in moving avg.
idx = np.argwhere( avg3 > 130).squeeze()
print(f"\n0. Sales : {sales}")
print(f"\n1. 3 day moving avg : {avg3}")
print(f"\n2. 3day avg > 130 : {avg3[idx]}  {idx}")
print(f"\n3. diff b/w moving avg and day > 130 : {sales[2:] -avg3}")
```



##  Combining Multiple Datasets
Given:
week1 = np.array([[10,12,14],[8,9,11]])
week2 = np.array([[15,16,18],[12,13,14]])
Tasks:
16. Merge week1 and week2 horizontally.
17. Merge them vertically.
18. Flatten the final result into one vector.

```python
import numpy as np
week1 = np.array([[10,12,14],[8,9,11]])
week2 = np.array([[15,16,18],[12,13,14]])
hmerge = np.hstack((week1,week2))
vmerge = np.vstack((week1,week2))
flat = vmerge.flatten()

print(f"\n0. Weeek1  : {week1} and week2 : {week2}")
print(f"\n1. hmerged : {hmerge}")
print(f"\n2. vmerged : {vmerge}")
print(f"\n3. flat : {flat}")
```




---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
