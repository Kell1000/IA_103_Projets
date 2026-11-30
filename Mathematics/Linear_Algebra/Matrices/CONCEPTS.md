# Matrices — Concepts

[← Matrices section](README.md) · [Mathematics](../../README.md) · [Home](../../../README.md)

A **matrix** A of shape (m, n) is a table of m rows and n columns. In data science, a dataset
of m samples and n features *is* a matrix **X**; a neural-network layer *is* a matrix **W**.

---

## 1. Representation and dimensions
```python
import numpy as np
A = np.array([[1, 2, 3],
              [4, 5, 6]])   # shape (2, 3): 2 rows, 3 columns
A[0, 2]   # → 3  (row 0, column 2)
```

## 2. Addition, subtraction, scalar multiplication
Entry-wise, **same shape required**: (A + B)ᵢⱼ = Aᵢⱼ + Bᵢⱼ, (cA)ᵢⱼ = c·Aᵢⱼ.

## 3. Matrix multiplication
(AB)ᵢⱼ = Σₖ Aᵢₖ Bₖⱼ = (row i of A) · (column j of B).
- Defined when **columns of A = rows of B**: (m, n) × (n, p) → (m, p).
- **Not commutative**: AB ≠ BA in general. Associative: (AB)C = A(BC).
- Interpretation: applying transformation B *then* A.
- Cost of the naive algorithm: m·n·p multiplications → O(n³) for square matrices.

`A @ B` is the matrix product; `A * B` is the **entry-wise** product (a classic bug).

## 4. Transpose
(Aᵀ)ᵢⱼ = Aⱼᵢ. Rules: (AB)ᵀ = BᵀAᵀ, and XᵀX is always square and symmetric.

## 5. Determinant (square matrices)
- 2×2: det [[a, b], [c, d]] = ad − bc.
- Geometric meaning: |det A| = factor by which A scales **areas/volumes**; sign = orientation.
- det A = 0 ⇔ A squashes space into a lower dimension ⇔ A is **not invertible**.
- det(AB) = det A · det B; a row swap changes the sign.

## 6. Inverse
A⁻¹ satisfies AA⁻¹ = A⁻¹A = I. Exists ⇔ det A ≠ 0. For 2×2:
A⁻¹ = (1 / (ad − bc)) · [[d, −b], [−c, a]].
In practice, **never compute A⁻¹ to solve Ax = b** — use `np.linalg.solve` (faster, more accurate).

## 7. Rank
Number of independent rows (= independent columns) = number of pivots after elimination.
For A of shape (m, n): rank ≤ min(m, n). *Full rank* = maximal.

## 8. Systems of linear equations — Gaussian elimination
Ax = b. Reduce the augmented matrix [A | b] to row-echelon form, then back-substitute.

| Situation (Rouché–Capelli) | Solutions |
|---|---|
| rank(A) < rank([A \| b]) | none (inconsistent) |
| rank(A) = rank([A \| b]) = n (number of unknowns) | exactly one |
| rank(A) = rank([A \| b]) < n | infinitely many (n − rank free parameters) |

**Partial pivoting** (choose the largest pivot in absolute value) avoids dividing by tiny
numbers and is what LAPACK does.

## 9. Eigenvalues and eigenvectors
A non-zero vector v is an **eigenvector** of A if Av = λv: A only stretches it, by the factor λ
(the eigenvalue).
- Found from the characteristic polynomial det(A − λI) = 0.
- For 2×2: λ² − tr(A)·λ + det(A) = 0, so λ₁ + λ₂ = tr A and λ₁λ₂ = det A.
- Symmetric matrices (like covariance matrices) have **real** eigenvalues and **orthogonal**
  eigenvectors.
- *Power iteration* (repeat v ← Av/‖Av‖) converges to the dominant eigenvector.

## 10. Applications in machine learning

| Concept | Where |
|---|---|
| X @ w | predictions of a linear model; forward pass of a dense layer (M108) |
| XᵀX, solve | normal equations of linear regression |
| rank / determinant | multicollinearity, singular XᵀX |
| eigen-decomposition of the covariance matrix | PCA (dimensionality reduction) |
| dominant eigenvector of a transition matrix | PageRank, Markov chains |

---

➡ Practise: [Exercises](README.md#exercises)
