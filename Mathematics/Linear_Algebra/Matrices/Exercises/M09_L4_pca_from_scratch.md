# M09 — PCA From Scratch on the Diabetes Dataset

[← Matrices](../README.md) · [Solution](../Solutions/M09_L4_pca_from_scratch.py)

## Category
Matrices — Eigenvalues (application to machine learning)

## Difficulty
Advanced — **Level 4** (real data)

## Objective
Implement Principal Component Analysis with the eigen-decomposition of the covariance matrix,
and interpret the components.

## Dataset
[`Projets_M104/hafsa_khadija/Healthcare-Diabetes.csv`](../../../../Projets_M104/hafsa_khadija/Healthcare-Diabetes.csv)
(2 768 patients, 8 medical features + `Outcome`) — data of the M104 *Diabetes* project.

## Problem Statement
1. **Clean.** In `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin`, `BMI`, a value of 0
   is physically impossible: it encodes a missing value. Count them, replace them by the
   column median.
2. **Standardise** the 8 features (z-scores). Why is this essential for PCA? (Think of
   `Insulin` in µU/mL vs `DiabetesPedigreeFunction` ≈ 0.5.)
3. Compute the covariance matrix C = ZᵀZ / n. Check it is symmetric. What are its diagonal
   entries after standardisation?
4. Use `np.linalg.eigh(C)`; sort eigenvalues in decreasing order. Compute the **explained
   variance ratio** of each component. How many components keep ≥ 80 % of the variance?
5. Project the data on the first 2 components. Compare the average PC1 score of diabetic vs
   non-diabetic patients. Look at the PC1 loadings: which features drive it?
6. Verify your result against `np.linalg.svd(Z)`: how are singular values and eigenvalues
   related?

## Example
```
Input:  Z = [[1, 1], [-1, -1]]   (two perfectly correlated features)
Output: eigenvalues [2, 0] → PC1 explains 100 %, direction ±(1, 1)/√2
```

## Hints
<details><summary>Hint 1</summary><code>df[cols].replace(0, np.nan)</code> then <code>fillna(df[cols].median())</code> — compute the median <em>after</em> removing zeros.</details>
<details><summary>Hint 2</summary>The trace of C equals the sum of the eigenvalues — after standardisation, it equals the number of features.</details>
<details><summary>Hint 3</summary>The sign of an eigenvector is arbitrary: fix a convention (e.g. largest loading positive) to compare results.</details>

## Mathematical Reasoning (think first)
Why are the eigenvectors of C orthogonal, and why does the eigenvalue equal the variance of
the data projected on its eigenvector? (Compute Var(Zv) = vᵀCv.)

## Solution
[`../Solutions/M09_L4_pca_from_scratch.py`](../Solutions/M09_L4_pca_from_scratch.py)

## Complexity Analysis
Covariance for n samples × p features; eigen-decomposition?

## Edge Cases
- constant column (std = 0), missing values, features with very different units, sign
  ambiguity.

## Challenge
Plot PC1 vs PC2 coloured by `Outcome` with Matplotlib. Then train a logistic regression on
the 2 components only and compare its accuracy with the full model of the M104 notebook.
