---
{"dg-publish":true,"permalink":"/notes/exercise-pds-numpy-basics/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:03.544+05:30","updated":"2026-12-29T16:26:03.546+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 03"],"Status":["Done"],"Module":["10. Numpy"],"SubModule":["99.01 Exercises"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":null}}
---

# Medium-Level NumPy Questions
## Rainfall Monitoring
Given:
rainfall = np.array([12, 15, 8, 20, 25, 18, 10])
Tasks:
1. Find total rainfall.
2. Identify days with rainfall above average.
3. Find maximum rainfall recorded.
 
```python
import numpy as np
rainfall = np.array([12, 15, 8, 20, 25, 18, 10])
print(f" Total Rainfall { np.sum(rainfall)}")
print(f" Rainfall above mean { rainfall[ rainfall > rainfall.mean()]}")
print(f" Rainfall Max { rainfall.max()}")
```

> [!output|success]+ Output · Python · 8 ms · Dec 12, 2:27 PM
>
>      Total Rainfall 108
>      Rainfall above mean [20 25 18]
>      Rainfall Max 25

## Inventory Management
Given:
stock = np.array(\[120, 80, 60, 150, 90])
Tasks:
1. Identify products with stock below 100.
2. Find total inventory.
3. Find product with highest stock.
. 
```python
import numpy as np
stock = np.array([120, 80, 60, 150, 90])
print(f"Inventory stock below 100 {stock[ stock > 100]}")
print(f"Total inventory (sum) {np.sum(stock)}")
print(f"Item with max inventory {np.max(stock)}")
```

> [!output|success]+ Output · Python · 8 ms · Dec 12, 2:30 PM
>
>     Inventory stock below 100 [120 150]
>     Total inventory (sum) 500
>     Item with max inventory 150

## Power Consumption
Given:
power = np.array(\[320, 350, 300, 410, 390, 370])
Tasks:
1. Find average consumption.
2. Identify peak usage.
3. Find consumption standard deviation.

```python
import numpy as np
power = np.array([320, 350, 300, 410, 390, 370])
print(f"Avg pow consumption {power.mean()}")
print(f"Peak usage  {np.max(power)}")
print(f"Std deviation {np.std(stock)}")
```

> [!output|success]+ Output · Python · 4 ms · Dec 12, 2:32 PM
>
>     Avg pow consumption 356.6666666666667
>     Peak usage  410
>     Std deviation 31.622776601683793

## Website Traffic
Given:
visitors = np.array([1200, 1400, 1350, 1500, 1800, 1700])
Tasks:
1. Find average visitors.
2. Find busiest day.
3. Find percentage increase from first day.

```python
import numpy as np
visitors = np.array([1200, 1400, 1350, 1500, 1800, 1700])
print(f"Avg Visitor {visitors.mean()}")
print(f"Peak day  {visitors.max()}")
print(f" Percentage increase from 1st  {np.round(visitors/visitors[0]*100, 2)}")
```

> [!output|success]+ Output · Python · 843 ms · Dec 17, 5:05 PM
>
>     Avg Visitor 1491.6666666666667
>     Peak day  1800
>      Percentage increase from 1st  [100.   116.67 112.5  125.   150.   141.67]

##  Product Ratings
Given:
ratings = np.array([4.5, 3.8, 4.9, 4.2, 3.5, 4.8])
Tasks:
1. Find average rating.
2. Count ratings above 4.
3. Find highest-rated product.

```python
import numpy as np
ratings = np.array([4.5, 3.8, 4.9, 4.2, 3.5, 4.8])
print(f"Avg rating {ratings.mean()}")
print(f"Number of Ratings above 4 : {np.count_nonzero([ratings > 4])}")
print(f" Highest rating  {np.max(ratings)}")
```

> [!output|success]+ Output · Python · 844 ms · Dec 17, 5:07 PM
>
>     Avg rating 4.283333333333334
>     Number of Ratings above 4  4
>      Highest rating  4.9

## Sales by Region
Given:
sales = np.array(\[\[120,130,140],\[100,110,120],\[150,160,170]])
Tasks:
 1. Find total sales per region.
 2. Find best-performing region.
 3. Find company-wide total sales.
#PDSRevision summing per row in numpy multidimensions array
```python
import numpy as np
sales = np.array([[120,130,140],[100,110,120],[150,160,170]])
regSum = np.sum(sales,axis=1)
print(f"Avg rating {regSum}")
print(f"Best performing Region { sales[regSum == np.max(regSum)]}")
print(f"Total sales {np.sum(sales)}")
```

> [!output|success]+ Output · Python · 5 ms · Dec 12, 2:50 PM
>
>     Avg rating [390 330 480]
>     Best performing Region [[150 160 170\|150 160 170]]
>     Total sales 1200

## A company records sales for 8 consecutive months in a NumPy array.
sales = np.array(\[12000, 15000, 18000, 20000, 22000, 25000, 28000, 30000]) 
1. Increment the sales by the square of each of the existing sale
2. The manager wants to divide the sales data into 4 equal groups for analysis and display each group.
3. The manager wants to divide the sales data into 3 groups for analysis and display each group.
4. The manager wants to prepare an experimental sales forecast for the next financial year. For each product category, calculate the square of its existing sales value and add it to the current sales figure to obtain an adjusted sales projection. 

#PDSRevision split vs array split :: equal vs non-equal split. row sums.

```python
import numpy as np
sales = np.array([12000, 15000, 18000, 20000, 22000, 25000, 28000, 30000]) 
salesSquare = sales + sales*sales
salesSplit4 = sales.reshape(4,2) ## or  np.split(sales,4) 
salesSplit3 = np.array_split(sales,3) ## print(sales.reshape(3,3)) Would NOT work.
print(f"Sales + Sq(sales)  {salesSquare}")
print(f"Sales split in 4  {salesSplit4}")
print(f"Sales split in 3  {salesSplit3}")
catSales = salesSplit4.sum(axis=1)
forecast= catSales + catSales*catSales
print(f"Sales Forecast for categories  {forecast}")

```

> [!output|success]+ Output · Python · 757 ms · Dec 17, 5:27 PM
>
>     Sales + Sq(sales)  [144012000 225015000 324018000 400020000 484022000 625025000 784028000
>      900030000]
>     Sales split in 4  [[12000 15000]
>      [18000 20000]
>      [22000 25000]
>      [28000 30000]]
>     Sales split in 3  [array([12000, 15000, 18000]), array([20000, 22000, 25000]), array([28000, 30000])]
>     Sales Forecast for categories  [ 729027000 1444038000 2209047000 3364058000]

##  Banking Transactions
Given:
transactions = np.array([5000,-1000,2000,-500,3000,-200])
Tasks:
1. Find total balance.
2. Find total deposits.
3. Find total withdrawals.

```python
import numpy as np
transactions = np.array([5000,-1000,2000,-500,3000,-200])

print(f"Total Balance {transactions.sum()}")
print(f"Total Deposits {np.count_nonzero(transactions[transactions > 0])}")
print(f"Total witdrawals {np.count_nonzero(transactions[transactions < 0])}")
print(f"Data Quality Check : # NAN {np.isnan(transactions).sum()} , # infs {np.isinf(transactions).sum()}")
```

> [!output|success]+ Output · Python · 636 ms · Dec 17, 6:26 PM
>
>     Total Balance 8300
>     Total Deposits 3
>     Total witdrawals 3
>     Data Quality Check : # NAN 0 , # infs 0

## Data Quality Check
Given:
data = np.array([12,15,np.nan,18,20,np.nan,22])
Tasks:
1. Count missing values.
2. Replace missing values with mean.
3. Find new average.

```python
import numpy as np
data = np.array([12,15,np.nan,18,20,np.nan,22])
print(f"Num of Missing value : {np.isnan(data).sum()}")
data_cleaned = np.nan_to_num(data)
print(f"Cleaned up Data:  {data_cleaned}")
print(f"Average :  {np.round(data_cleaned.mean(),2)}")
```

> [!output|success]+ Output · Python · 879 ms · Dec 17, 6:32 PM
>
>     Num of Missing value : 2
>     Cleaned up Data:  [12. 15.  0. 18. 20.  0. 22.]
>     Average :  12.43

##  Company Performance Dashboard
Given:
profit = np.array(\[\[12,15,18,20],\[10,12,14,16],\[20,22,25,28]])
Tasks:
5. Find annual profit of each division.
6. Find best division.
7. Find overall company profit.
8. Rank divisions based on profit.

#PDSRevision Reversing the sort results. 
```python
import numpy as np
profit = np.array([[12,15,18,20],[10,12,14,16],[20,22,25,28]])
print(f"Total profits per divistion: {profit.sum()}")
print(f"Best Divistion with highest  profits: {profit[profit.sum().argmax()]}")
print(f"Overall profits: {profit.sum()}")
print(f"Division Sorted by Profits: {profit[profit.sum(axis=1).argsort()[::-1]]}") ## by reversing the array using -1 stride
print(f"Division Sorted by Profits: {profit[np.argsort(-profit.sum(axis=1))]}")   ## Reversing the results by multiple array by -1
```

> [!output|success]+ Output · Python · 712 ms · Dec 17, 6:43 PM
>
>     Total profits per divistion: 212
>     Best Divistion with highest  profits: [12 15 18 20]
>     Overall profits: 212
>     Division Sorted by Profits: [[20 22 25 28]
>      [12 15 18 20]
>      [10 12 14 16]]



---
# References
Derived From :: 
Related To :: 
Leads To :: 
Opposes :: 
