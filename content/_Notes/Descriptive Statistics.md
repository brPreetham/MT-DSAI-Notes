---
Semester:
  - Sem 1
Subject:
  - AMES
Session:
  - Session 01
Module:
  - 03. Foundation of Statistics
SubModule:
  - "02."
Status:
  - Done
DueDate:
tags:
  - "#MTech"
  - "#DSAI"
  - "#AMES"
aliases:
  - Descriptive Analysis
---
Statistics used to describe the main features in the [[data]] and organizing the data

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
Derived From :: [[Statistics]]
Related To :: 
Leads To :: [[Measure of Central Tendency]] [[Measure of Variability]]  [[Measure of Data Distribution]]
Opposes :: [[Inferential Statistics]]