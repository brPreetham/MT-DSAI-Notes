---
{"dg-publish":true,"permalink":"/notes/descriptive-statistics/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.448+05:30","updated":"2026-12-29T16:26:03.448+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 01"],"Module":["03. Foundation of Statistics"],"SubModule":["02."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["Descriptive Analysis"]}}
---

Statistics used to describe the main features in the [[_Notes/Data\|data]] and organizing the data

Highlights patterns in the data - helps understand the data but not arrive at conclusions. 
Not meant for generalizing drawing hypothesis

Example: Average Marks of the class, Average Salary of the company,  Describing the most popular sport in the high school.

Mnemonics : CVDPADs (quadpads)

```mermaid
graph LR
A[Descriptive Statistics]
B[Measure of Central Tendency]
C[Measure of Variability]
D[Measure of Data Distribution]
Q[Measure of Position]
U[Measure of Distribution Shape]
Y[Measure of Association]

E[Mean]
F[Mode]
G[Median]

H[Range]
I[Interquartile Range]
J[Five Number Summary]
b[Variance]
K[Standard Deviation]
O[Coefficient of Variation]

L[Histogram]
M[BoxPlot]
N[Piechart]
P[ScatterPlot]

R[Percentiles]
S[Deciles]
T[Quartiles]
X[Z-Score]

V[Skewness]
W[Kurtosis]


Z[Covariance]
a[Correlation]


A --> B
A --> C
A --> D
A --> Q
A --> U
A --> Y

B --> E
B --> F
B --> G

C --> H
C --> I
C --> J
C --> b
C --> K --> O

D --> L
D --> M
D --> N
D --> P

Q --> R
Q --> S
Q --> T
Q --> X

U --> V
U --> W

Y --> Z --> a

class A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,a,b internal-link;
```

----
# References
Derived From :: [[_Notes/Statistics\|Statistics]]
Related To :: 
Leads To :: [[_Notes/Measure of Central Tendency\|Measure of Central Tendency]] [[_Notes/Measure of Variability\|Measure of Variability]]  [[_Notes/Measure of Data Distribution\|Measure of Data Distribution]]
Opposes :: [[_Notes/Inferential Statistics\|Inferential Statistics]]