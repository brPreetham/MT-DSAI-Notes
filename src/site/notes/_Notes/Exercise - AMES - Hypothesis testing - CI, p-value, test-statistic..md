---
{"dg-publish":true,"permalink":"/notes/exercise-ames-hypothesis-testing-ci-p-value-test-statistic/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.494+05:30","updated":"2026-12-29T16:26:03.495+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["11.Inferential Statistics - Hypothesis Testing Foundations"],"SubModule":["99.00 Exercises"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":null}}
---


# Abstract

---

# Breakdown

---

# Case Studies

---

# Diverse

## Problem 1

A tea packaging machine is calibrated to fill pouches with an average of 250 grams (\(\mu_0 = 250\)), with a known population standard deviation of \(\sigma = 6\) grams. A quality inspector weighs a random sample of 36 pouches and finds a sample mean of 247.5 grams (\(\bar{x} = 247.5\)).
Test whether the machine is mis calibrated (filling differently than 250 grams) at a 5% significance level (\(\alpha = 0.05\)) using the Critical Value Method.
Given:
• \(\mu_0 = 250\), \(\sigma = 6\), \(n = 36\), \(\bar{x} = 247.5\), \(\alpha = 0.05\)
• Table Reference: \(z_{0.025} = 1.96\), \(z_{0.05} = 1.645\)

> [!NOTE]
> 
> 1. State H0 and H1
>    H0 : u = u0 = 250 , H1 : u != 250
> 
> 2. Chose Statistic to work with
>    Choosing z-statistic as Sigma know
> 
> 3. Calculate z0
>    SE = sigma / sqrt(n)
>    SE = 6 / sqrt(36)
>    SE = 1
> 
>    z0 = ($accent(x,-)$ - u0) / SE
>    z0 = ( 247.5 - 250) / 1
>    z0 = -2.5
> 
> 4. Calculate critical value z\*
>    Two tailed test z\* = z(a/2) = z(.025) = 1.96
> 
> 5. Reject H0 if |z0| > z\*
>    2.5 > 1.96
>    Reject H0 - Reject machine is not miscalibrated => Reject Machine is calibrated ==> Machine is miscalibrated.

## Problem 2

Required Method: p-Value Method
A courier company advertises that its express parcels arrive in an average of 24 hours. Suspecting delays, a consumer watchdog tracks a random sample of 49 express parcels and records a sample average delivery time of 25.2 hours. Assuming the delivery times have a known population standard deviation of 3.5 hours, test the watchdog's suspicion at a 1% significance level.

> [!NOTE]
> Population:
> u0 = 24
> sigma = 3.5
> 
> Sample:
> n = 49
> x- = 25.2
> 
> a = .001
> 
> 1. State H0 and H1
>    H0 : u <= u0 = 24 , H1 : u > 24
> 
> 2. Chose Statistic to work with
>    Choosing z-statistic as Sigma known
> 
> 3. Calculate z0
>    SE = sigma / sqrt(n)
>    SE = 3.5 / sqrt(49)
>    SE = 0.5
> 
>    z0 = ((x- - u0) / SE
>    z0 = ( 25.2 -24)/.5
>    z0 = 2.4
> 
> 4. Calculate p value
>    Right Tailed test
>    p = P(z > \|z0\|) = 1 - P(z <= \|z0\|)
>    p = P(z > 2.4) = 1 - 0.99180
>    p = 0.0082
> 
> 5. Reject H0 if p <= a
>    0.0082 !< .01
>    Reject H0 ==> Average delivery timelines are significantly different than u0 of 24 hours
> 

## Problem 3 of 12

Required Method: Confidence Interval Method
A nutritionist wants to check whether the calorie count printed on a popular protein bar wrapper (220 calories) is accurate. She tests a random sample of 16 bars in a lab and finds a sample mean of 226 calories with a sample standard deviation of 10 calories. Evaluate the wrapper's claim at a 5% significance level.

> [!NOTE]
> 
> Population:
> u0 = 220
> 
> Sample:
> n = 16
> x- = 226
> s = 10
> 
> a = .05
> 
> 1. State H0 and H1
>    H0 : u = u0 = 220 , H1 : u != 220
> 
> 2. Chose Statistic to work with
>    Choosing t-statistic as Sigma unknown
> 
> 3. Compute t\*
>    Lookup t table for a = .05 @ df = n-1 = 15
>    t\* = 2.131
> 
> 4. Calculate CI
> 
>    SE = s / sqrt(n)
>    SE = 10 / sqrt(16)
>    SE = 2.5
> 
>    ME = t\* x SE
>    ME = 2.131 * 2.5
>    ME = 5.3275
> 
>    CI = x- +/- ME  
>    CI = 226 +/- 5.3275
>    CI = [220.6725, 231.3275]
> 
> 5. Reject H0 CI doesnt contain u0
>    220 is not in the CI
>    Reject H0 ==> Calorie count printed on the wrapper is not accurate

## Problem 4 of 12

Required Method: Critical Value Method
A municipal water authority states that the average lead concentration in city tap water is 12.0 ppb (parts per billion). An environmental group suspects the true concentration is lower than reported. They collect 25 water samples across the city and find a sample mean of 11.1 ppb with a sample standard deviation of 2.5 ppb. Test the group's claim at a 5% significance level.

> [!NOTE]
> Population:
> u0 = 12
> sigma = unknown
> 
> Sample:
> n = 25
> x- = 11.1
> s = 2.5
> 
> a = .05
> 
> 1. State H0 and H1
>    H0 : u >= u0 = 12 , H1 : u < 12
> 
> 2. Chose Statistic to work with
>    Choosing t-statistic as Sigma not known
> 
> 3. Calculate t0
>    SE = s / sqrt(n)
>    SE = 2.5 / sqrt(25)
>    SE = .5
> 
>    t0 = (x- - u0) / SE
>    t0 = (11.1 - 12) / .5
>    t0 = -1.8
> 
> 4. Calculate critical value t\*
>    Left Tailed test. Lookup t table for 1-tailed
>    t\* = t(a) = z(.05, df=n-1=24) = 1.711
> 
> 5. Reject H0 if |t0| > t\*
>    1.711 ! > 2.054
>    Failed to Reject H0 - lead concentration is not less than 12 ppb
> 

## Problem 5 of 12

Required Method: p-Value Method
A semiconductor fab monitors the thickness of silicon wafers, which is supposed to average 500 micrometers with a known population standard deviation of 12 micrometers. An engineer pulls a random sample of 64 wafers and measures a sample mean thickness of 496.7 micrometers. Determine whether the wafer thickness has drifted away from target at a 5% significance level.

> [!NOTE]
> Population:
> u0 = 500
> sigma = 12
> 
> Sample:
> n = 64
> x- = 496.7
> s = NA
> 
> a = .05
> 
> 1. State H0 and H1
>    H0 : u = u0 = 500 , H1 : u != 500
> 
> 2. Chose Statistic to work with
>    Choosing z-statistic as Sigma is Known
> 
> 3. Calculate z0
>    SE = sigma / sqrt(n)
>    SE = 12/ sqrt(64)
>    SE = 12/8 = 1.5
> 
>    z0 = (x- - u0) / SE
>    z0 = (496.7 - 500) / 1.5
>    z0 = -2.2
> 
> 4. Determine p value P(Z>\|z0\|)
>    Two tailed test
>    p = 2 _P(Z>\|z0\|)
>    p = 2_ (1 - P(Z<=\|z0\|))
> 
>    Lookup P(z < = 2.2 ) = .98610
> 
>    p = 2 * (1 - 0.98610)
>    p = 0.0278
> 
> 5. Reject Ho if p < a
>    0.0278 < .05
>    Reject H0 ==> Wafer has indeed drifted away fro mean of 500

## Problem 6 of 12

Required Method: Confidence Interval Method
A battery manufacturer claims its AA alkaline batteries power a standard LED flashlight for an average of 40.0 hours, with a known population standard deviation of 4.0 hours. An independent testing lab runs 100 batteries and observes a sample mean runtime of 39.1 hours. Evaluate the manufacturer's claim at a 1% significance level.

> [!NOTE]
> Population:
> u0 = 40
> sigma = 4
> 
> Sample:
> n = 100
> x- = 39.1
> s = NA
> 
> a = .01
> 
> 1. State H0 and H1
>    H0 : u = u0 = 40 , H1 : u != 40
> 
> 2. Chose Statistic to work with
>    Choosing z-statistic as Sigma is Known
> 
> 3. Lookup z*
>    z(.01/2)= z(.005) = 2.575
> 
> 4. Construct CI
>    SE = sigma/sqrt(n)
>    SE = 4/sqrt(100)
>    SE = .4
> 
>    ME = z\* x SE
>    ME = 2.575 * 0.4
>    ME = 1.03
> 
>    CI = x- +/- ME
>    CI = 39.1 +/- 1.03
>    CI = (38.07, 40.13)
> 
> 5. Reject H0 if u0 not in CI
>    40 is in CI
>    Fail to reject H0 ==> Sample mean of 39.1 is not significantly different than manufacturer claim of 40% at 1% significance
> 

## Problem 7 of 12

Required Method: p-Value Method
A logistics startup claims its automated warehouse robots pick and pack an order in an average of 90 seconds. An operations auditor suspects the robots are actually slower than claimed. She times a random sample of 16 orders and finds a sample mean of 96 seconds with a sample standard deviation of 12 seconds. Test the auditor's suspicion at a 5% significance level.

> [!NOTE]
> Population:
> u0 = 90
> sigma = ???
> 
> Sample:
> n = 16
> x- = 96
> s = 12
> 
> a = .05
> 
> 1. State H0 and H1
>    H0 : u <= 90 , H1 : u > 90
> 
> 2. Chose Statistic to work with
>    Choosing t-statistic as Sigma not known
>    Right tailed
>    Table - 1 Tailed t-table
> 
> 3. Calculate t0
>    SE = s/sqrt(n)
>    SE = 12/sqrt(16)
>    SE = 12/4
>    SE = 3
> 
>    t0 = (x- - u)/Se
>    t0 = (96 - 90)/3
>    t0 = 2
> 
> 4. Lookup p P(T >= \|T0\|)
>    p = P( T >= \\T0\|)
>    p = P( T >= 2) = (1 - P(T<2)) ... on tailed
>    lookup t value from t-table 1 tailed .
>    p = (1 - P(T<2))  
>    p = (1 - P(T<2, df = 15))  
>    p = 1 - .9663 = 0.03366
> 
> 5. Reject H0 p < a
>    .03366 < .05
>    Reject H0 - Significant difference between sample and population mean ==> Robot is slower and takes more time.

## Problem 8 of 12

Required Method: Critical Value Method
A cloud database provider guarantees an average API query response time of 50 milliseconds, with a known population standard deviation of 8 milliseconds. A developer suspects response times have increased and logs 64 random API calls, finding a sample mean of 52.1 milliseconds. Test the developer's suspicion at a 1% significance level.

> [!NOTE]
> Population:
> u0 = 50
> sigma = 8
> 
> Sample:
> n = 64
> x- = 52.1
> s = NA
> 
> a = .01
> 
> 1. State H0 and H1
>    H0 : u <= 50 , H1 : u > 50
> 
> 2. Chose Statistic to work with
>    Choosing z-statistic as Sigma known
>    Right tailed
>    Table - z table
> 
> 3. Calculate t0
>    SE = sigma/sqrt(n)
>    SE = 8/sqrt(64)
>    SE = 8/8
>    SE = 1
> 
>    t0 = (x- - u)/Se
>    t0 = (52.1 - 50)/1
>    t0 = 2.1
> 
> 4. Lookup z*
>    since it right tailed test we do not halve the alpha
>    z* = z(.01) ... lookup z table for z value corresponding to probability 1-.01 = .99
>    z* = 2.325
> 
> 5. Reject H0 if \|z0\| > z*
>    2.1 < 2.325
>    we fail to reject H0 => Sample mean API response time is not statistically significantly different to that of population mean of 50 ms.
> 

## Problem 9 of 12

Required Method: Confidence Interval Method
A coffee roaster labels its bags of espresso beans as having a net weight of 500 grams. A food safety inspector weighs a random sample of 25 bags and finds a sample mean of 494 grams with a sample standard deviation of 10 grams. Test whether the bags are accurately filled at a 1% significance level.

> [!NOTE]
> Population:
> u0 = 500
> sigma = NA
> 
> Sample:
> n = 25
> x- = 494
> s = 10
> 
> a = .01
> 
> 1. State H0 and H1
>    H0 : u = 500 , H1 : u <> 500
> 
> 2. Chose Statistic to work with
>    Choosing t-statistic as Sigma not known
>    two tailed
>    Table - t table -
> 
> 3. Lookup critical t*
>    t* = t(.01)
>    lookup .99 in two tailed t-table for df=24
>    t* =2.797
> 
> 4. Calculate the CI
>    SE = s/sqrt(25)
>    SE = 10/5
>    SE = 2
> 
>    ME = t*x SE
>    ME = 2.797* 2
>    ME = 5.594
> 
>    CI = x- +/- ME
>    CI = 494 +/- 5.594
>    CI = 488.406, 499.594
> 
> 5. Reject if u0 is not in CI
>    500 is not in CI
>    Reject H0 => CI based on the sample doesn't accommodate the population average hence we reject the claim that the net weight is 500 .

## Problem 10 of 12

Required Method: p-Value Method
A textile factory claims its new dyeing process reduces water consumption below the historical average of 120 liters per batch. An auditor monitors 9 batches and records a sample mean consumption of 114 liters with a sample standard deviation of 9 liters. Test the factory's claim at a 5% significance level.

> [!NOTE]
> Population:
> u0 = 120
> sigma = na
> 
> Sample:
> n = 9
> x- = 114
> s = 9
> 
> a = .05
> 
> 1. State H0 and H1
>    H0 : u => 120, H1 : u < 120
> 
> 2. Chose Statistic to work with
>    Choosing t-statistic as Sigma not known
>    Left tailed test
>    Table - t table
> 
> 3. Calculate t0
>    SE = s/sqrt(n)
>    SE = 9/sqrt(9)
>    SE = 3
> 
>    t0 = (x- - u)/Se
>    t0 = (114 - 120)/3
>    t0 = -2
> 
> 4. Calculate the p
>    p = P( T > \|t0\|)
>    p = P( T > 2 )
>    p = 1 - P( T <= 2 ) or P(T <= -2)
>    lookup 1 tailed t-table for P(T <= -2, df = 8)
>    p = 0.0403
> 
> 5. Reject H0 if p < a
> 
> .0403 < .05
> Rejecting H0 the sample average significantly differs from historical average. Hence the new dyeing process reduces the average below 120 liters.
> 

## Problem 11 of 12

Required Method: Critical Value Method
A high-speed train operator states that the average commuter boarding time at a central station is 3.0 minutes, with a known population standard deviation of 0.6 minutes. Following a platform redesign, a station manager times 36 boarding events and finds a sample mean of 2.75 minutes. Test whether the boarding time has changed at a 1% significance level.

> [!NOTE]
> Population:
> u0 = 3
> sigma = .6
> 
> Sample:
> n = 36
> x- = 2.75
> s = na
> 
> a = .01
> 
> 1. State H0 and H1
>    H0 : u = 3, H1 : u != 3
> 
> 2. Chose Statistic to work with
>    Choosing z-statistic as Sigma known
>    Two tailed test
>    Table - z table
> 
> 3. Calculate z0
>    SE = sigma/sqrt(n)
>    SE = .6/sqrt(36)
>    SE = .1
> 
>    t0 = (x- - u)/Se
>    t0 = (2.75 - 3)/.1
>    t0 = -2.5
> 
> 4. Lookup z*for a
>    z* = z(a/2)
>    z*= z(.01/2)
>    z* = z(.005)
>    lookup z for .005 from ztable.
>    z* = 2.575
> 
> 5. Rejet H0 if z* < \|z0\|
> 
>    2.575 !< 2.5
>    Fail to reject the H0 . The boarding times are still the same even after the platform redesign

## Problem 12 of 12

Required Method: Confidence Interval Method
A pediatric clinic states that healthy newborns at their facility have an average birth weight of 3,400 grams. A researcher reviews records for a random sample of 25 newborns from the past month and finds a sample mean birth weight of 3,260 grams with a sample standard deviation of 300 grams. Evaluate whether the average birth weight differs from 3,400 grams at a 5% significance level.

> [!NOTE]
> Population:
> u0 = 3400
> sigma = NA
> 
> Sample:
> n = 25
> x- = 3260
> s = 300
> 
> a = .05
> 
> 1. State H0 and H1
>    H0 : u = 3400, H1 : u != 3400
> 
> 2. Chose Statistic to work with
>    Choosing t-statistic as Sigma not known
>    Two tailed test
>    Table - t table
> 
> 3. Lookup critical value t*
>    t* = t(.05, df=24)
>    lookup the 2-tailed t table of .95 at df 25
>    t* = 2.064
> 
> 4. Calculate the CI for the sample
>    SE = s/sqrt(n)
>    SE = 300/sqrt(25)
>    SE = 300/5
>    SE = 60
> 
>    ME = t*x SE
>    ME = 2.064* 60
>    ME = 123.84
> 
>    CI = x- +/- ME
>    CI = 3260 +/- 123.84
>    CI = (3136.16, 3383.84)
> 
> 5. Reject H0 if u0 not is CI  
>    3400 is not in CI = (3136.16, 3383.84)
>    Reject H0 - Average birth weight calculated from the sample differ significantly from that of the population average

---

# References

Derived From ::  
Related To ::  
Leads To ::  
Opposes ::
