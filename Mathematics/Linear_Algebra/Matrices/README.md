# Matrices

[← Linear Algebra](../README.md) · [Mathematics](../../README.md) · [Home](../../../README.md)

**Start here:** read the lesson → [CONCEPTS.md](CONCEPTS.md) (includes systems of equations and
eigenvalues), then solve the exercises in order. Solutions are in [`Solutions/`](Solutions/)
and run with `python Mathematics/Linear_Algebra/Matrices/Solutions/<file>.py`.

Prerequisite: [Vectors](../Vectors/README.md) (V01–V06).

## Exercises

| ID | Level | Exercise | Concepts | Solution |
|---|---|---|---|---|
| M01 | 1 | [Matrix basics](Exercises/M01_L1_matrix_basics.md) | representation, shape, +, scalar ×, transpose | [py](Solutions/M01_L1_matrix_basics.py) |
| M02 | 1 | [Matrix multiplication from scratch](Exercises/M02_L1_matrix_multiplication.md) | row × column rule, AB ≠ BA, `@` vs `*` | [py](Solutions/M02_L1_matrix_multiplication.py) |
| M03 | 2 | [The determinant](Exercises/M03_L2_determinant.md) | cofactor vs elimination, area scaling, O(n!) vs O(n³) | [py](Solutions/M03_L2_determinant.py) |
| M04 | 2 | [Gaussian elimination](Exercises/M04_L2_gaussian_elimination.md) | systems Ax = b, partial pivoting, back-substitution | [py](Solutions/M04_L2_gaussian_elimination.py) |
| M05 | 2 | [Inverse with Gauss–Jordan](Exercises/M05_L2_matrix_inverse.md) | inverse, singularity, conditioning, toy cipher | [py](Solutions/M05_L2_matrix_inverse.py) |
| M06 | 3 | [Rank and solution sets](Exercises/M06_L3_rank_and_solution_sets.md) | RREF, rank, Rouché–Capelli, null space | [py](Solutions/M06_L3_rank_and_solution_sets.py) |
| M07 | 3 | [Eigenvalues and power iteration](Exercises/M07_L3_eigenvalues_power_iteration.md) | characteristic polynomial, Av = λv, Markov chains, PageRank | [py](Solutions/M07_L3_eigenvalues_power_iteration.py) |
| M08 | 4 | [Linear regression with matrices](Exercises/M08_L4_linear_regression_normal_equations.md) | normal equations, R², multicollinearity, ridge — *HR dataset* | [py](Solutions/M08_L4_linear_regression_normal_equations.py) |
| M09 | 4 | [PCA from scratch](Exercises/M09_L4_pca_from_scratch.md) | covariance matrix, eigen-decomposition, SVD — *Diabetes dataset* | [py](Solutions/M09_L4_pca_from_scratch.py) |

**Levels:** 1 = direct application · 2 = multi-step · 3 = combining concepts · 4 = real-world data science.

← [Vectors](../Vectors/README.md) · Next: [Statistics & Probability →](../../Statistics_Probability/README.md)
