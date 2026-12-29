---
{"dg-publish":true,"permalink":"/notes/untitled-2/","created":"2026-12-29T16:30:30.258+05:30","updated":"2026-12-29T16:30:30.258+05:30","dg-note-properties":{}}
---


Core Intuition

Think of a high-dimensional dataset as a cloud of points. PCA rotates the coordinate system to find the "best camera angles":
• PC1 points along the direction of maximum variance (the widest spread).
• PC2 is perpendicular (orthogonal) to PC1 and captures the next largest remaining variance, and so on.
• Each principal component is a linear combination of the original variables, and keeping the top k components lets you compress the data while minimizing information loss.

Mathematical & Algorithmic Steps

1. Center (and usually standardize) the data: Subtract each feature's mean so the cloud sits at the origin. Standardizing (scaling to unit variance) is critical when features use different units
2. Compute the covariance matrix (or use SVD): The covariance matrix Σ captures pairwise variances and co-movements across features.
3. Eigendecomposition: Solve Σ v = λ v.
   • Eigenvectors (v) give the principal component directions.
   • Eigenvalues (λ) give the variance explained along each direction.
4. Select & project: Sort components by descending λ, pick the top k (for instance, using a scree plot or a cumulative variance threshold like 95%), and project the centered data onto those axes.

Dual Views of PCA

• Variance maximization: Chooses orthogonal axes that maximize the spread of projected points.
• Reconstruction error minimization: Equivalently minimizes the mean-squared perpendicular distance between the original points and their low-dimensional projections
