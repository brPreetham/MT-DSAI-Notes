---
{"dg-publish":true,"permalink":"/notes/discrete-probability-distribution/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.461+05:30","updated":"2026-12-29T16:26:03.463+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":["08.RandomVariables & Probability Distribution"],"SubModule":["06."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Probability Mass Function","PMF"]}}
---

# Abstract

> [!NOTE] Discrete Probability Distribution
> A [[_Notes/Probability Distribution of a Random Variable\|Probability Distribution]] that describes the probabilities of the values taken by a [[_Notes/Random Variable in Probability#Discrete RV\|Discrete RV]]


> [!NOTE] Probability Mass Function
> The function that describes that probability distributions of Discrete RV is called Probability Mass Function (PMF)

> [!Formula] Notation of PMF
> $$
> P(X=x) = p_X (x)  \ \ 
>  "OR" \ \   
>  P(X=x) = f(x)
> $$
> 

---
# Breakdown

```mermaid
graph TD
A["<a class='internal-link' href='Discrete Probability Distribution'>Discrete Proabability Distribution</a>"]
B["<a class='internal-link' href='Uniform probability distribution'>Uniform Probability Distribution</a>"]
C["<a class='internal-link' href='Bernoulli Distribution'>Bernoull</a>"]
D["<a class='internal-link' href='Binomial Distribution'>Binomial </a>"]
E["<a class='internal-link' href='Poisson Distribution'> Poisson </a>"]

A --> B
A --> C
A --> D
A --> E
```

## Why "Mass" for PMF ??

In discrete distribution each value of X is a Discrete/Quantum values which has a non-zero Mass unlike the [[_Notes/Continuous Probability Distribution\|Continuous Probability Distribution]] where each value of the RV is a point value without any associated Mass. 

The discrete distribution represents this a Non-Zero Area blocks as opposed to thin zero area lines of continuous distribution

![PMF_PDF_CDF.jpg](/img/user/_Attachments/PMF_PDF_CDF.jpg)


## Properties of  Valid PMF

### Calculation

$$
P(X=x) = "Frequency of the RV having value x " / "Summation of frequencies of RV having any value"
$$
### Non-Negativity or range

$$
 0 lt.eq  p_X (x) lt.eq 1
$$

### Total Probability Sums to 1

$$
 sum_(forall x)  p_X (x) eq 1
$$

### Zero Probability Outside the Support

$$
  p_X (x) eq 0   "  ... " forall x in.not Omega 
$$
---
# Case Studies

> [!example] Examples
> X = Values of dice roll
> PMF = pX(x) = f(x) = 1/6
> 


---
# Diverse

Standard discrete distributions. 
1. [[_Notes/Bernoulli Distribution\|Bernoulli Distribution]]
2. [[_Notes/Binomial Distribution\|Binomial Distribution]]
3. [[_Notes/Poisson Distribution\|Poisson Distribution]]

## Bernoulli vs Binomial vs Poisson. 
 
<div class="transclusion internal-embed is-loaded"><a class="markdown-embed-link" href="/notes/comparison-bernoulli-vs-binomial-vs-poisson/#breakdown" aria-label="Open link"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="svg-icon lucide-link"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"></path><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"></path></svg></a><div class="markdown-embed">



# Breakdown

|                                                  | Bernoulli                | Binomial                        | Poisson                                                                                        |
| ------------------------------------------------ | ------------------------ | ------------------------------- | ---------------------------------------------------------------------------------------------- |
| Fixed Binary Probability of event Occurrence (p) | $checkmark$              | $checkmark$                     | $checkmark$                                                                                    |
| Trial Independence                               | NA                       | $checkmark$                     | $checkmark$                                                                                    |
| No. of Trials (n)                                | 1                        | n (Fixed)                       | $infinity$<br>n - no of occurrence in the unit length of window                                |
| Constant Avg Rate of event occurrence ($lambda$) | NA                       | NA                              | $$ lambda = n p$$                                                                              |
| Prediction (k)                                   | 1 success (k=1)          | k success <br>out of n          | k occurrence <br>in an unit time/space                                                         |
| PMF (P(X=k))                                     | $$ p^k . q^((1-k))$$     | $$ ""_n C_r * p^k.  q^((1-k))$$ | $$ (lambda ^k e^(-lambda))/ (k!) "or " (lambda ^k )/ (e^(lambda) k!)$$<br>                     |
| Expected Value<br>$mu$ = E[X]                    | $$E[X] = p$$             | $$E[X] = n p$$                  | $$E[X] = lambda $$ (nothing but np)                                                            |
| Variance<br>Var(X)                               | $$"Var"(X) = p q$$       | $$"Var"(X) = n p q$$            | $$"Var"(X) = lambda $$ (nothing but npq - as n-> $infinity$ p->0 q->1 and npq-> np = $lambda$) |
| Standard Deviation ($sigma$)                     | $$ sigma  = sqrt(p q) $$ | $$ sigma  = sqrt( n p q) $$     | $$ sigma  = sqrt( lambda ) $$                                                                  |


---

</div></div>



----
# References
Derived From ::  [[_Notes/Probability Distribution of a Random Variable\|Probability Distribution]]
Related To ::  [[_Notes/Random Variable in Probability\|Random Variable in Probability]]
Leads To ::  [[_Notes/Binomial Distribution\|Binomial Distribution]] [[_Notes/Poisson Distribution\|Poisson Distribution]] [[_Notes/Bernoulli Distribution\|Bernoulli Distribution]] [[_Notes/Expected Value of Random Variable(Probability)\|Expected Value]] [[_Notes/Variance of a Random Variable\|Variance of a Random Variable]]
Opposes ::  