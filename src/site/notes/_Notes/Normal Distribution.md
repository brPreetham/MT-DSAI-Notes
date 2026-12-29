---
{"dg-publish":true,"permalink":"/notes/normal-distribution/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.845+05:30","updated":"2026-12-29T16:26:03.847+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 03"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["13."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Standard Normal Distribution","Gaussian Distribution","Bell curve"]}}
---

# Abstract

> [!NOTE] Normal Distribution or Gaussian Distribution
> This is a type of continuous distribution where the probability density function assumes a shape of a bell curve. Variance and mean are the defining characteristics of Normal distribution and define the shape of the bell curve.
> 
> This is one of the most widely found and used distribution. This appears in all kinds of natural process. 


> [!NOTE] Notation
>  X ~ N($mu, sigma^2$) => Notation for Normal distribution with  given mean and variance


> [!NOTE] Formula - p.d.f
>$$
>f(x) = 1/ sqrt(2 sigma^2 pi) * exp(-(x - mu)^2/(2 sigma ^2)) \ \ 
>& "Where" \
>& x - "Range : " -infinity < x < +infinity \
>& mu - "Population Mean. Range : " -infinity < mu < +infinity \
>& sigma  - "Population SD > 0. Strictly positive" \
>& exp - "Exponent operator " e ^ y\
> $$


--- 
# Breakdown

## Characteristics

- Frequent observation in the middle and the distribution fades away "exponential" towards either side of the distribution.
	- That is the reason we find $e ^ (-y)$ in the pdf --> exponential Taper off either side of mean.
- Has a classic bell shape
- Depending on the var and mean value the shape of the bell curve varies. 
- mean == mode == median
- Symmetric about the mean. 
	- For X ~ N ($ mu, sigma^2$) , P(X>a ) = P(X < -a)
- Standard Normal distribution has mean 0 and var 1.
	- X~(0,1) --> Standard Normal Distribution
- For any normal distribution the distribution of the corresponding z score is a standard normal distribution
	- For X ~N($mu, sigma^2$), if Z =$(x - mu)/sigma$  then Z~N(0,1)

## Standard Deviation vs Population spread


| % of population | Found with Std Deviation range |
| --------------- | ------------------------------ |
| 68 %            | 1 $sigma$                      |
| 95 %            | 2 $sigma$                      |
| 99.7%           | 3 $sigma$                      |
![Spread of Popn vs SD in Normal Distribution.png\|600](/img/user/_Attachments/Spread%20of%20Popn%20vs%20SD%20in%20Normal%20Distribution.png)

## Shapes of Normal distribution.

- Shapes controlled by mean and variance/SD
- Different means shift the bell curve along the x axis
- Different Variance/SD will make the bell curve either thinner & tall or stout
![Z-Effect of Various Means.png](/img/user/_Attachments/Z-Effect%20of%20Various%20Means.png)

![Z-EffectOfVariousS.D.png](/img/user/_Attachments/Z-EffectOfVariousS.D.png)

## Z Table - Cumulative probability

- [[_Notes/Normal Table\|Z-Table]] is used to find the probability associated with a range of normal distribution. 
- This is done because integration between two values of the pdf become very hard. 
- So we convert the bounds of the RV to the corresponding z-score bounds and look up the probability values associated with bounds of the z values from the [[_Notes/Normal Table\|Z-Table]]

---
# Case Studies

> [!example] Examples of Normal distribution
> Distribution of heights or weights in  a population.
> Distribution of IQ in human popluation.


> [!Example] Title
> Monthly Bank balance of AC holder - Normally distributed - Mean - INR 500 and Var - INR 100. Calculate P(Balance > 513.5 INR)
> Let X be bank balance
>  $mu = 500$
>$sigma ^2 = 100$
> P(X > 513.5)  = integration 513.5 to infinity of pdf
> This becomes very difficult calculate using integration. 
> We Thus use [[_Notes/Normal Table\|Z-Tables]], but before using the z table we gotta map the RV (X) to the corresponding z score. 
> z = $( x - mu) / sigma$  = (513.5 - 500) / sqrt(100) = 13.5/100  = 1.35
> 
> Thus
> P(X > 513.5) = P(Z>1.35) --- look up the probability value corresponding to 1.35 from ztable
> But z table gives cumulative probability till Z< z. Thus P(Z>z) =  1 - P(Z< z)
> P(X > 513.5) = P(Z>1.35) = 1 - P(Z<1.35) = 1 - .9115 = .0885


---
# Diverse

## Binomial Distribution vs Normal

- Binomial distribution approaches normal with mean = np and var = npq for n and p such that np >=5 an nq >=5

$$
 X~"Binomial"(n,p) arrow.r.long  N ~(n p, n p q  ) \ \
 "When" n p gt.eq  5 "  and " n q >=5
$$


----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  