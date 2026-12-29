---
{"dg-publish":true,"permalink":"/notes/two-sample-tests-unpaired/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:04.159+05:30","updated":"2026-12-29T16:26:04.159+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["12.Inferential Statistics - Hypothesis Testing - Specific Tests"],"SubModule":["01."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Unpaired 2-Sample Test","Unpaired Two Sample Test"]}}
---

# Abstract

> [!NOTE] Unpaired Two sample tests
>  1-Sample Test : Testing claims on a population parameter by checking statistic derived from a single sample
>  2-Sample Test : Testing two samples to determine their statistic match and thus establish if both samples are from same population.

---
# Breakdown

- Two samples tests establish if the two samples under consideration come from same population. 
- This is done by calculating their statistic and check if their population means are close to each other


## Core Calculation : Test statistic T0

$$
& T_0 = ((accent(X,-)_1 - accent(X,-)_2) - (mu_1 - mu_2)) / "SE"_(accent(x,-)_1 - accent(x,-)_2) \ \
& "SE"_(accent(x,-)_1 - accent(x,-)_2)  = sqrt( "Var"_1/n_1 + "Var"_2/n_2)  \ \ 
& "Where" \
& "SE"_(accent(x,-)_1 - accent(x,-)_2) : "Standard Error of Difference between Means (Unpooled)"  \
& accent(X,-)_1 : "Sample mean for first Sample" \
& accent(X,-)_2 : "Sample mean for seconde Sample" \
& mu_1 : "Population mean for seconde Sample" \
& mu_2 : "Population mean for seconde Sample" \
& "Var"_1 : "Population or Sample Variance of first sample" \
& "Var"_2 : "Population or Sample Variance of second sample" \
& n_1, n_2 : "Size of samples"
$$

### Sample Variances  & degrees of Freedom

| Variance of Samples                                                                                | Sample Variance Equality | df - ( $nu$)                                        | Variance                                            |
| -------------------------------------------------------------------------------------------------- | ------------------------ | --------------------------------------------------- | --------------------------------------------------- |
| Unequal<br>(Use this method when<br>problem states "Assume **un**equal Variance")                  | $s_1^2!= s_2^2$          | min( $nu_1 , nu_2$) <br>     or <br>min(n1-1, n2-1) | <br>$s_1^2 , s_2^2$                                 |
| Equal                                                                                              | $s_1^2 = s_2^2$          | $nu_1+nu_2$  <br>    or<br>(n1+n2-2)                | <br>$s_1^2 = s_2^2 = s^2$                           |
| pooled<br>(combined Variance)<br>(Use this method when<br>problem states "Use **equal** Variance") | $s_1^2 != s_2^2$         | $nu_1+nu_2$  <br>    or<br>(n1+n2-2)                | <br>$s^2 = ((n_1-1) s_1^2 +(n_2 -1)^2)/(n_1+n_2-2)$ |

## Steps for testing

| #     | Step                                                                                | Critical Value Method (`T0` vs `T*`)<br>(Test Statistic method)                                                                            | p-Value Method (`p` vs $alpha$ )                                                                                                           | C. I Method ( $mu_1 -mu_1$ vs `CI`)                                                                                                                   |
| :---- | :---------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1** | ** State<br>Hypotheses (`H`)**                                                      | $H_0: mu_1 lt.eq.gt mu_2$<br> $H_1: mu_1 cancel(gt.eq.lt)mu_2$                                                                             | $H_0: mu_1 lt.eq.gt mu_2$<br> $H_1: mu_1 cancel(gt.eq.lt)mu_2$                                                                             | $H_0: mu_1 lt.eq.gt mu_2$<br> $H_1: mu_1 cancel(gt.eq.lt)mu_2$                                                                                        |
| **2** | **Choose <br>Distribution<br>(`T`)**                                                | Choose **z** ($sigma$ known) <br>        or<br>**t** ($s$ known)                                                                           | Choose **z** ($sigma$ known) <br>        or<br>**t** ($s$ known)                                                                           | Choose **z** ($sigma$ known) <br>        or<br>**t** ($s$ known)                                                                                      |
| **3** | **Core <br>Calculation**                                                            | **Compute Test Statistic ($T_0$):**<br>$$ T_0 = ((accent(X,-)_1 - accent(X,-)_2) - (mu_1 - mu_2)) / "SE"_(accent(x,-)_1 - accent(x,-)_2)$$ | **Compute Test Statistic ($T_0$):**<br>$$ T_0 = ((accent(X,-)_1 - accent(X,-)_2) - (mu_1 - mu_2)) / "SE"_(accent(x,-)_1 - accent(x,-)_2)$$ | **Lookup Critical Value ($T^*$):**<br>$$T^* = T(alpha/2) "  .. 2 tailed"\ T^* = T(alpha)  "   .. 1 tailed" $$                                         |
| **4** | **Benchmark /<br>Interval**                                                         | **Lookup Critical Value (`T*`):**<br>• 1-tailed: $T(alpha)$<br>• 2-tailed: $T(alpha/2)$                                                    | **Calculate p-Value (`p`):**<br>• 1-tailed: $1 - P(T <= \|T_0\|)$<br>• 2-tailed: $2 times (1 - P(T <= \|T_0\|))$                           | **Construct Interval (`CI`):**<br>$"ME" = T^* times "SE"_(accent(x,-)_1 - accent(x,-)_2)$<br>$"CI" = (accent(X,-)_1 - accent(X,-)_2) plus.minus "ME"$ |
| **5** | **Decision Rule**<br>(**Reject $H_0$** if)<br>(Failed to Reject<br>$H_0$ otherwise) | <br>$$\|T_0\| >= T^*$$                                                                                                                     | <br>$$p <= alpha$$                                                                                                                         | <br>$$(mu_1-mu_2) in.not "CI"$$<br>                                                                                                                   |

---
# Case Studies

## Large Population test.

> [!example] Examples
> Question: A study was carried out to understand amount of hemoglobin in blood for males and females. A random sample of 160 males and 180 females have means of 13 g/dl and 15 g/dl. The two samples have standard deviation of 4.1 g/dl for male donors and 3.5 g/dl for female donor . Can it be said the population means of hemoglobin are the same for men and women? Use α = 0.01.
> 
> nm = 160 , nf =180
> Xm- = 13  , Xf- = 15
> sm= 4.1,  sf = 3.5
> um = uf = Same 
> a = .01
> 1. State 
>  H0: um = uf    H1 : um != uf
>  
>  2. Chose T
>  Since sample sd is know we work with T distribution.
>  dfm = 159 , dff  = 179
>  but df is higher so t distribution == z distribution
>  we work with z distribution
>  
>  3. Calculate Z0
>  SEx1x2 = sqrt(sf^2/nf + sm^2/nm))
>  SEx1x2 = sqrt(3.5^2/180 + 4.1^2/160))
>  SEx1x2 = 0.4161
>  
>  Z0= ((Xm - Xf) - ( um-uf)) / SE(x1-x2)
>  Z0= ((13 - 15) - (u-u)) / 0.4161  ... Under H0 both means assumed same
>  Z0= (-2) / 0.4161  ... Under H0 both means assumed same
>  Z0= -4.8068
>  
>  4.1 Look up Z*(.01/2)
>   Z* = Z(.005) = -2.575
>   
>  4.2 Look up p valud
>  p = P ( Z < -4.80678) *2 ~= 0
>  
>  4.3 CI 
>  ME = T *  x  SEx1x2
>  ME = 2.575 * 4.80676 = 1.0175
>  
>  CI  = (Xm- Xf- ) +/- ME
>  CI  = -2 +/_ 1.0175
>  CI = -3.017 , -.9285
>   
>   5.1 Reject H0 if |Z0| > |Z*|
>   Yes 4.8068 > 2.575 ... Reject H0
>   We cannot conclude that the sample sample belong to sample population  with same means. 
>   
>   5.2 Reject  H0 if p <= a
>   Yes  0 > 0.01  .. reject H0
>   
>   5.3 reject H0 if  um-uf is not in CI.
>    Yes 0 is not in ci range -3.017 and -.9285 Reject H0
>    Men and women have different average hemoglobin counts.

## Left tail test

#AMESRevision 2 samples 1-tail test example. Assume u1-u2=0 for T0 calc.

> [!Example]
> A consumer tech magazine suspects that a new budget smartphone (Phone A) has a shorter battery life than its main competitor (Phone B) during continuous video streaming. They test random samples of both phones and record the screen-on time (in hours):
> • Sample 1 (Phone A): n₁ = 12, mean x̄₁ = 18.4 hours, standard deviation s₁ = 2.1 hours
> • Sample 2 (Phone B): n₂ = 15, mean x̄₂ = 20.2 hours, standard deviation s₂ = 2.4 hours
> Using a significance level of α = 0.05, is there enough evidence to support the magazine's suspicion that Phone A lasts less time than Phone B? (Assume unequal variances).
> 
> Answer
> Phone A : X1= 18.4  , n1 =12 , s1 =2.1
> Phone B: X2 = 20.2, n2 = 15, s2 = 2.4
> a = 0.05
> Claim : Phone A has less battery time than Phone B
> 1. State 
>    H0 : ua -ub >= 0   H1: ua-ub < 0
>    
> 2. Chose test statistic and calculate SE(x1-x2)
>   Since we know only s1 and s2 we choose t-statistic 
>   SE(x1-x2)  = Sqrt( s1^2/n1 + s2^2/n2)
>   SE(x1-x2)  = Sqrt( 2.1^2/12 + 2.4^2/15)
>   SE(x1-x2)  = .8669
>   
> 3.  Lookup t* 
>    t* = t(0.05, df=(min(n1-1,n2-1) 
>    t* = t(0.05, df=11) 
>    t* = -1.796
> 
> 4. Calculate CI and t0
>    t0 = ((X1-X2) - (u1-u2) ) / SE(x1-x2)  ## Assuming the case u1-u2 = 0 going by the null hypothesis
>    t0 = ((18.4-20.2) - 0 ) / .8669
>    t0 = -2.0764
>    
>    ME = t* x SE(x1-x2)
>    ME = 1.796  x .8669
>    ME =  1.5570
> 
>    CI  = (X1-X2) +/- ME
>    CI  = 18.4 - 20.2 +/- 1.5570
>    CI  = (-0.2430 ,-3.3550)
>    
> 5. Reject H0 if |t0| > t* or t0 doesn't belong to CI
>   yes 2.9764 > 1.796 
>   yes u1-u2 >=0  does not beloong is CI which is <0
>   H0 rejected. u1 < u2 is true
>  
> 
>  
> 
> 

## Pooled Variance / Equal variance

An experiment was conducted to compare the pain relieving hours of two new medicines. Two groups of 14 and 15 patients were selected and were given comparable doses. Group 1 was given medicine 1 and group 2 was given medicine 2. Following data is obtained from the two samples. Test whether the two populations give the same mean hours of relief. Assume the data comes from normal distribution has equal variance. [Use α = 0.01]

Med 1: n1 = 14, x1=6.4, s1=1.4
Med 2: n2 = 15, x2=7.3, s2= 1.5
a =.01
Basics:
Since equal variance are assume to be equal we calculate pooled variance.
s^2 = (s1^2 x (n1-1) + s2^2 x (n2-1) )/ (n1+n2-2)
s^2 = (1.4^2 x (14-1) + 1.5^2 x (15-1) )/ (14+15-2)
s^2 = 2.1104
s = 1.4527

df = v = n1 + n2 -2 = 27

SE(x1-x2) = s * sqrt(1/n1+1/n2)
SE(x1-x2) = 1.4527 * sqrt(1/14+1/15)
SE(x1-x2) = .5398

1 . State H0
H0 : u1-u2 = 0  H1: u1-u2 != 0

2 . Choose test statistic
no sigma - we work with t statistic

3 . Calculate t0

t0 = ((x1-x2) - (u1-u2))/SE(x1-x2)
u1-u2 = 0 assumed under H0
t0 = (6.4-7.3) /.5398 
t0 = -1.6673

4 . Look up t* at .01
since this is a two tailed test 
t* = t(a/2,df) = t (.005,27)
t* = 2.771

Calculate CI - (x1-x2) +/- t* SE(x1-x2)
 CI = (x1-x2) +/- t* SE(x1-x2)
 CI = (6.4-7.3) +/- 2.771* .5398
 CI  = -2.3958, .5958

5 . Reject H0 if |t0| > t*  or if (u1-u2) not in Ci
but 1.6673 < 2.771  also 0 belong to CI
Hence we fail to reject H0


---
# Diverse


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  