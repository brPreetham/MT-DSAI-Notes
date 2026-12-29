---
{"dg-publish":true,"permalink":"/notes/exercise-ames-descriptive-statistics/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.490+05:30","updated":"2026-12-29T16:26:03.491+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["06.Descriptive Statistics"],"SubModule":["99."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---


 The daily numbers of orders processed by a small Amazon fulfillment unit are: 42, 48, 50, 51, 55, 58, 62. Find the mean, median, and mode.

> [!NOTE]
> Mean = Sum (x)/ n = (366/7) = 52.2857 
> Median = Central element from the sorted list = 4th element = 51
> Mode = Most recurring element/elements = There is no mode here  as no element recurs.

 The numbers of products returned by eight customers are: 1, 2, 2, 3, 3, 3, 4, 6. Find the mean, median, and mode.

> [!NOTE]
> Mean = Sum (x)/ n = (24/8) = 3 
> Median = Mean element elements in sorted list = 4th element + 5th / 2	 = 3
> Mode = Most recurring element/elements =  3

For the dataset 5, 7, 8, 10, 12, 15, 18, find the five-number summary: minimum, Q1, median, Q3, and maximum.

> [!NOTE]
> 5, 7, 10,15, 18

For the ordered dataset 12, 14, 15, 18, 20, 22, 25, 28, 30, find the five-number summary and IQR. State the quartile convention you use.

> [!NOTE]
> Quartile convention -Exclusive-median convention, the overall median is not included in either halves
> Min = 12 , Max  =30 , Median = 20 , 
> Lower half  = 12 , 14,15,18   Upper Half = 22,25,28,30 
> Q1 = 14+15/2  = 14.5   Q2 = 25+28/2 = 26.5
> Five Number summary =  12, 14.5, 20, 26.5,30
> Treat the data 4, 6, 8, 10, 12 as a population. Calculate the population variance and population standard deviation.
> Mean = 8
> Var of Population  = sum ( mean-x)^2 / n  for all x 
>  16+ 4+ 0+4 + 16 = 40/5 = 8
> SD = 2.8284

Treat the data 4, 6, 8, 10, 12 as a sample. Calculate the sample variance and sample standard deviation. Compare your result with Question 32.

> [!NOTE]
> Formula for Var of  Sample  =sum ( mean-x)^2 / (n-1)  for all x
> Sample  variance =  16 + 4 + 0 + 4 +16 / 4 = 40 /4  = 10
> 

Sample variance is 10 as compared to population variance of 8. This is because of the Bessel’s correction (division with n-1 instead of n in case of Sample Var) applied to calculation of Sample var.

> [!NOTE]
> For the dataset 10, 12, 13, 14, 15, 16, 18, 40, find Q1, Q3, and IQR. Use the 1.5×IQR rule to determine whether 40 is a potential outlier.
> Median = 14+15 / 2=  14.5
> Q1 = 12+13/2 = 12.5
> Q3 = 16+18 /2 = 17
> IQR = Q3 -Q1= 17 – 12.5 = 5.5
> Bound for Outliers  = [Q1 – 1.5 IQR to Q3 +1.5IQR ] = [12.5 -8.25 to 17+8.25] = [4.25 to 25.25]
> Outlier rule =  1.5 * 12.5 = 18.75.  40 > 25.25 and hence it may be considered as a outlier. 
> 

For the dataset 21, 22, 23, 24, 25, 26, 27, 45, find the lower and upper outlier fences and identify any potential outliers.

> [!NOTE]
> IQR = Q3 – Q1  = 26.5 – 22.5 = 4 
> 1.5 IQR =  6
> Bounds of dataset for outlier = Q1- 1.5 IQR to Q3 +1.5IQR =  [ 22.5 – 6 to 26.5+6] = [16.5 to 32.5]
> 45 is a potential outlier. 

Dataset A has mean 100 and standard deviation 10. Dataset B has mean 50 and standard deviation 8. Calculate the coefficient of variation for each and determine which dataset has greater relative variability.

> [!NOTE]
> C.V  = SD/Mean * 100 
> CV of dataset A  = .1
> CV of Dataset B =  .16
> There is greater variability in dataset B
> 


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  