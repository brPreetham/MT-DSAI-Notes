---
{"dg-publish":true,"permalink":"/notes/principle-component-analysis-pca/","tags":["#MTech","#DSAI","#AMES"],"created":"2026-12-29T16:26:03.941+05:30","updated":"2026-12-29T16:26:03.942+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["AMES"],"Session":["Session 05"],"Module":["17. Linear Algebra – Data Sciences and Engineering Applications"],"SubModule":["02."],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#AMES"],"aliases":["PCA"]}}
---

# Abstract

> [!Abstract] Principle Component Analysis (PCA)
> is an unsupervised linear dimensionality reduction technique that transforms 
> - a dataset of d **correlated** (**Linearly dependent / non-orthogonal**) features
> Into 
>- a new dataset of  k (<=d) **uncorrelated** (**Linearly Independent / Orthogonal**) features called **Principal Components**
>- the Principal components are ordered by amounts of variance they capture from the original data. 


> [!NOTE] Notation and Formula
> $$
> & X_C in RR^(n times d) : "Mean centered data Matrix of n observation of d features" \ \
> & sum = 1/(n-1) X_c^T X_c in RR^(d times d) : "Sample covariance Matrix" \ \
> & sum = q_1, q_2, ..., q_d in RR^(d) : "Unit normalized Eigen Vectors of " sum " (Principal Component Directions/Loadings)" \ \
> & lambda_1 >= lambda_2 >=  ... >=  lambda_d >= 0 : "Sorted Eigen Values of " sum " (Variance along each principal component)" \ \
> & Q_k = [q_1, q_2, ..., q_d] in RR^(d times k) : " Projection matrix formed by top k Eigen Vectors (k < d)" \ \
> & Z_c = X_c Q_k in RR^(n times d) : " Reduced dimensional Principal Component Scores." \ \
> $$

> [!NOTE] Core Formulae
> $$
> & bold(max_(u in RR^d)) " "bold(u ^T sum u) : "Optimization Objective (1st Principal Component)" \ \
> & sum q_i = lambda q_i "   with   Var"(X_c q_i) = q_i^T sum q_i : "Eigen vector solution." \ \
> & E V R_i = lambda_i/ (sum(j=1)^d lambda_j) = λ_i/ tr(sum) " : Explained Variance Ratio (EVR) of component i "\ \
> $$

---
# Breakdown

#TODO : Needs more theoretical backing. see [[_Notes/Untitled 2\|Untitled 2]]

## Six step PCA  process (*BSCEKZI* - Be Sexy ;-)

| #   | Name         | Calculation                                                                                                           | Notation/ Formula                                                                                                                                                 | Comments                                                                                                                                                                                                                                                                                                                     |
| --- | ------------ | --------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0   | Basic        | Collect Raw Data<br>No of Features<br>No of Observations<br>Calculate feature means <br>Calculate SD for each feature | X<br>d<br>n , n-1<br>$accent(x_1,-) , accent(x_2,-) , ..., accent(x_d,-)$<br>$s_1,s_2,...,s_d$                                                                    | Note: d = total original features; k = reduced components chosen later)                                                                                                                                                                                                                                                      |
| 1   | Standardize  | Mean center Raw Data<br><br>Standardize Mean Centered Data                                                            | $X_(c,i j) = x_(i j) - accent(x_j,-) " "... forall i <= n, j <= d$<br><br>$X_"std" = X_c_j "/" s_j" "... forall j<=d$  <br>" or " <br>$X_"std" = X_c$             | Calculate mean centered Cols  by subtracting col entries by corresponding feature means<br>Standardize by dividing by SD of feature - **Only necessary if features**<br> - Feature have different units of measurement ( cms vs newtons)<br> - Feature in same units but range vary widely ( Person's Height vs Toe length ) |
| 2   | $sum$ Matrix | Calculate Covariance Matrix                                                                                           | $sum = 1/(n-1) X_"std"^T X_"std"$<br>                                                                                                                             |                                                                                                                                                                                                                                                                                                                              |
| 3   | Eigen        | Eigen Values<br><br>Sort Eigen Values (Descending)<br>                                                                | $det(sum - lambda I ) = 0$<br><br>$lambda_1>= lambda_2 ...>=lambda_d$<br><br>                                                                                     | 2D: $lambda^2 -"tr"(A) lambda+ det(sum)=0$ for 2 features<br>3D: $lambda^3 -"tr"(A) lambda^2+ (M_(11)+M_(22) + M_(33)) lambda - det(sum)=0$ for 3 features                                                                                                                                                                   |
| 5   | Project (Z)  | Forward Projection/<br>Compression / PC                                                                               | $Z=X_"std" Q_k in R^(n times k)$<br><br>                                                                                                                          | $Q_K$ multiplication rotates X to align with Eigen Basis. And Projects <br>d-dimensional X onto k-dimensional eigen space - Captured by Z.<br>Some data about missing d-k dimension is lost in this step.                                                                                                                    |
| 6   | Inverse      | Inverse Reconstruction <br><br>Unscale                                                                                | $hat(X)_"std" = Z Q_k^T in RR^(n times d)$<br><br>$hat(X)_(i j) = hat(X)_"std, ij" s_j +accent(x,-)_j$  OR  <br>$hat(X)_(i j) = hat(X)_"std, ij"  +accent(x,-)_j$ | Project back to d-dimensional space via $Q_k^T$, then un-scale ($s_j$) and add back column means<br><br>Unscaling  $s_j$ in NOT necessary if we assigned $X_"std" =X_c$ in step 1 <br>i.e Skipped standardization - as we didn't scale down in the first place                                                               |




---
# Case Studies

> [!example] Examples
> > X = $mat(70,65; 80,75; 90,85;85,90;75,65)$
> 
> $bold(mu) = mat(80,76)$
> 
> 
> $X_c = mat(-10,-11; 0,-1; 10,9;5,14;-5,-11)$
> 
> 
> $X_c^T = mat(-10,0,10,5,-5; -11,-1,9,14,-11)$
> 
> 
> Cov matr 
> 
> 
> $sum = 1/(n-1) X_c^T X_c$
> 
> 
> $sum = 1/4 mat(-10,0,10,5,-5; -11,-1,9,14,-11) mat(-10,-11; 0,-1; 10,9;5,14;-5,-11)$
> 
> $sum = 1/4 mat(100 + 0+100 +25 +25, 110 +0 + 90+70+55; 110+0+90+70+55, 121+1+81+196+121)$
> 
> $sum = 1/4 mat(250, 325; 325, 520)$
> 
> Compute Eigen Values 
> 
> $lambda_1  + lambda_2 = 770$/4 = 192.5
> $lambda_1  *  lambda_2 = 1523.4375$
> 
> $lambda^2 -tr(sum) lambda + det(sum) = 0$
> $lambda^2 - 192.5 lambda + 1523.4375 = 0$
> 
> $lambda_1  ,  lambda_2 = 184.2308  , 8.2692$
> EVR_1 EVR_2 = 95.7%, 4.3% of total variances 
> 
> We keep k =1  as EVR1 > 95 and discard EVR2 as it contributes only 4.3% of total variance
> 
> Get Eigen Vectors. 
> 
> $mat(250/4 - 184.2308, 325/4; 325/4, 520/4 -184.2308) v = 0$
> 
> $mat(-121.7308, 81.25; 81.25, -54.2308) v = 0$
> 
> 
> v2 = 81.25/54.2308 = 1.498 v1
> set v1= 1
> 
> $v_1 = mat( 1; 1.498 )$
> 
> normalized v1 = q1
> 
> $q_1 = 1/sqrt(1*1  + 1.498^2) mat( 1; 1.498)$
> 
> $q_1 =  mat( .5552; .8317)$
> 
> Project Data to kD = 1D
> 
> Z = Xc q1
> 
> $Z =  mat(-10,-11; 0,-1; 10,9;5,14;-5,-11)   mat( .5552; .8317)$
> 
> 
> Z = $mat(-14.70;-.8317; 13.037; 14.4198;-11.9247)$
> 


---
# Diverse




----
# References
Derived From ::  
Related To ::  
Leads To ::  
Opposes ::  