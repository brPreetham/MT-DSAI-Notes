---
{"dg-publish":true,"permalink":"/notes/session-ames-02/","tags":["#MTech","#DSAI","AMES"],"created":"2026-12-29T16:26:03.257+05:30","updated":"2026-12-29T16:26:03.258+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 02"],"Module":null,"SubModule":null,"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","AMES"],"aliases":["SessionNotes2"]}}
---


Statistics 
- Descriptive
	- Description of the sample
	- Understanding 
- Inferential Statistic.
	- Drawing inferences about larger population.
	- Making prediction
	- Hypothesize

Type -  Best central tendency
Nominal  - Mode
ordinal  - Media 
Interval/Ration  - MEan

Weighted Mean 
 - Certain values of the dataset contributes more the mean value.
 - Values contributing more will have more weight.

$$
accent(x,-) = (sum_(i=1)^n w_i x_i)/(sum_(i-1)^n w_i)
$$

Trimmed Mean 
- Mean without considered the outlier. 
- This will avoid  mean being skewed by the outlier.

Taxonomy of statistics

```mermaid
graph LR
A[Statistical Methods]

B[Descriptive Methods]
C[Inferential Methods]

D[Univariate]
E[Bivariate]
F[Multivariate]

G[Applied to Mean]
H[Applied to statistic/parameters]

A --> B
A --> C

B --> D
B --> E
B --> F

C --> G
C --> H

```


# Probability 


Deterministic vs Stochastic
Deterministic 
- Definitive 
- Same input Same Output. 
- Example : 10 + 20 --> Definitive answer
- Probability is either 0 or 1

Stochastic / Random
- Probabilistic.
- Uncertainty in output
- Same input may not result in same Output. 
- Example:  Tossing of a coin  --> Uncertainty of in the output
- Probability value varies from 0 to 1


Exhaustive : All possible outcomes of an experiment
Mutual Exclusive 


# Introduction to probability 
## Probability 
Why study probability ? For inferring. 

Probability - Denotes chance of a certain event happening
- Likelihood of a event happening

Experiment : A process we perform that generates a results
  ex: Tossing a coin, Rolling a die.

Event : Is the outcome of an experiment. 

Space: All set of possible outcomes from an experiment

Discrete Samples space
- COuntable and has integets - 

Continuous Samples space
- COuntable and has Real Number  


Mutual Exclusive Events : Events that cannot happen together.  Or do not have a shared sample space
- Tossing a coin for head or tail

Equally likely event 
- All events are equally likely to happen in an experiement. 

Exhaustive Events: 
- Union of the exhaustive events creates a Sample space. 
- SampleSpace(A) U SampleSpace(B) = Sample Space(Die Roll)
- Ex: Head and Tails in a coin toss. 
- Ex: Event Number and Odd numbers in Die roll


Probability of equallyt likely events  is 
 P(E) = n(E)/n(S)
 n(E) total number of favorable events
 n(s) total number of  events

Probability of non-occurence of a n event  E (called failure ) P($accent(E,~)$) .
P($accent(E,~)$)  =  1- P(E)

Axiom 1 : 0 <= P(E) <= 1
Axiom 2 : Les S be the sample space. Then P(S) =1
Axiom 3: If E1 and E2 are mutually exclusive events then .
P(E1 U E2) = P(E1) + P(E2)
- Example : P(Heads U  Tails) = P(Heads) + P(Tails) = .5 + .5 = 1 (( Probability of a coin toss being a heads or tails))

Generally - P( A U B) = P(A) + P(B) - P( A $inter.big$ B)
in case  A intersection B is 0 then its mutually exclusive events. 


Independent events : 
Two events do  not dependent on each other.
Occurrence of one event  doesn't impact of the occurrence of other evnet. 

Ex: ???

Experiment
- Deterministic
	- Only one possible outcome and can be predicted in advance. 
	- Ex: Heating water to 100 c --> Steam
	- Probability is  either 0 or 1
- Random Exp
	- More than one possible outcome and cannot be predicted in adance
	- Probability is between 1 to 0
	- Ex: Coin toss


## Odds

Ratio  of number of observations in favor of an event to that of number of observation not in favor of the event.

odds =  P(A)/ (P($A^'$)) = Number of Observation in favor / Non favorable outcome

P(A)  = Odds in favor of A / (Odds in favor of A + Odds  in favor of $A^'$)
## Independence of events

Two events are said to be independent when the outcome of one event is not affecting the outcome of another. 

Ex: Experiment - 3 successive coin tosses.
A -  1st toss being head
B -  2nd toss being tail.
C - 1st Toss being tail

A and B are independent .
A and C are dependent

IN case of independent events 

> [!NOTE]
> P(A $inter$ B ) =  P(A) * P(B)

#TOOD : What is the relationship between mutual exclusivity adn independence. 

## Conditional Probability 

The conditional probability of event A is the probability that A occurring given that B has already occurred 

$$
P(A|B) = P(A inter  B) / P(B)
$$
P( A $inter$ B )  --> Joint Probability
P(B ) --> Marginal Probability 

ALSO 

P (A|B) = Favorable out come for A and B /  Favorable outcomes for B

Example : In deck of cards what is the P(King|RedCard) = P( King and Red Card)/ P(red card)
     =  2/52 / 26/52 =  2/52 / 1/2  = 4 /52 = 1/13
	= Number of cards that are red and king / number of red cards. 
	   = 2 / 26  = 1/13


Addition Theorem
P(A $U$ B  ) =  P(A) + P(B)  - P(A $inter$ B)

Multiplication Theorem 
P(A|B) = P(A $inter$ B) / P(B)
P(A $inter$ B ) =  P(B) * P(A|B)
## Bayes Theorem

Prior Prob - Probability of event A - P(A) - Given Probability of event A
Likelihood  - Likely hood of  A happening when B has happened P (A | B)
Evidence   - Evidence that B has happedn - P(B)
Posterior Probability =  What is probability the B is caused by A  - P(B|A)

ex: 40 %  spam 60% non spam
80 % of spam - Contains word Free
10% of non spam - Contains word Free

What is the prob - email is spam given that it contains the word free 

P ( Spam email | It contains word free)

P(SPam)  = Prior = .4
P(Free|Spam) = Posterior  = .8
P(Free|NS) = Likelihood = .1
P(Free) - New event.

Bayes theorem 

P( B being caused by A) = directly depends on likelihood  B happening on its own and  likelihood of A happening along with B. And inveresely to the  likelihood  of A happening on its own

> [!NOTE]
> P(B|A) = P(B) * P(A|B) / P(A)

In other words.

Likelihood of A being the causation of B. Is the likelihood of B happening on its own * B happening along side A /divided Likely hood of A happening on its own.


> [!NOTE]
> P(B | A) = P(B)  P(A) * P(A|B)
> P(B | A) = P(B) / P(A) * P(A|B)
> 

#TODO - looks like we are multiplying two probabilties. What does it mean 

> [!NOTE]
> P(B|A) = P(B)/P(A) * P(A $inter$ B)/P(A)
> 
> P(A $inter$ B)/P(A) ==> P(A|B)

Posterior   = Prior/Evidence  * conditionality that  
New belief = initial belief * conditional belief / Evidence
# Random Variable

RV is a set of possible values from sochastic experiment. 

RV X on Saple space S is a function X:S -> R from S to the set of release Numbers R (real number). which assigns a real number X(S) to each sample point $omega$ of samples space S.

RV X is a func from sample space S into the real numbers R



Ex: Rolling a die one
Soln: X - THe number show on the top of the fact
X = {1,2...6}

P(X) = 1/6


RV is a rule that assigns a numeric value to every possible outcome in the sampel space.

Function of RV is another RV that is derived from the original RV  by applying mathematic  function.

Funcitons of  RV 
-  Probability Density function (PDF)
-  Probability Mass function (PMF)
	- PMF  =  $sum$ x f(x)
-  Cumulative  Distribution function (CDF)
	- CF = F(X) = P(X <= x)
	- F(2) = P(X<=2) = P(X=0 ) + P(X=1) + P(X=2)
-  Expected  Value
-  Variance
-  Standard Deviation
-  Moment Generating function.
## Discrete RV

RV  which takes fintiet or countable number  distinct values
Probability Mass Function. 

mean of X  = $mu_x$ = $sum_x$xP(X=x)

P(x =x ) ==> PMF

Variance X is given by $sigma^2$ = $sum$(x-$mu$)^2 * f(x)

Ex: Accidents in a Highway.
## Continuous RV

RV  which takes continuous  values ie infinite number o possible values.
Probability Distribution Function

Ex: 
## Expected Values and Variance

Expected value is the most likely value that we get from the distribution. 
Basically in the long term what value will the how distribution will give.

Ex: ROll of dice 
RV here is the value that each die roll can take.
(1,2,3...6) possible outcome which is X. Each come with 1/6 prob,
Expected value = each value multiplied by probability sum
 = 1* 1.6 + 2* 1/6 ... 6*1/6  = 3.5
E(X) = x * f(x)


Variance X is given by $sigma^2$ = $sum$(x-$mu$)^2 * f(x)

Var(X) = E(x^2) - (E(x))^2

Karl pearson's coeffecient 
- Pearsons's coeff of skweness
		<< FOrmula >>
- Pearsons's coeff of correlation
		<< FOrmula >>


---
# References
Derived From ::  [[_Notes/AMES Gotchas\|AMES Gotchas]]
Peer/Related To ::  
Leads To ::  
Opposes ::  