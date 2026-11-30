# Statistics & Probability — Concepts

[← Statistics section](README.md) · [Mathematics](../README.md) · [Home](../../README.md)

Lecture decks already in the repo (M104): [hypothesis tests](../../Projets_M104/hypothese_test.pptx) ·
[normality tests](../../Projets_M104/Tests_Normalite.pptx) · [ANOVA](../../Projets_M104/ANOVA_test.pptx).

---

## 1. Descriptive statistics

| Measure | Formula / definition | Robust to outliers? |
|---|---|---|
| mean x̄ | Σxᵢ / n | no |
| median | middle value of the sorted data (mean of the 2 middle values if n even) | yes |
| mode | most frequent value(s) | yes |
| range | max − min | no |
| variance | population σ² = Σ(xᵢ − μ)² / n · sample s² = Σ(xᵢ − x̄)² / (n − 1) | no |
| standard deviation | √variance (same unit as the data) | no |
| quartiles Q1, Q2, Q3 | 25th, 50th, 75th percentiles | yes |
| IQR | Q3 − Q1 | yes |

- **Why n − 1?** x̄ is computed from the same data, so deviations from x̄ are slightly too
  small; dividing by n − 1 (Bessel) makes s² an *unbiased* estimator of σ².
- **Percentiles** have several conventions; NumPy's default is linear interpolation at
  position p·(n − 1) in the sorted data.
- **Outliers (Tukey):** below Q1 − 1.5·IQR or above Q3 + 1.5·IQR (what a boxplot shows).
- **Shape:** mean > median suggests right skew (incomes, trip durations).

## 2. Probability

- P(A) ∈ [0, 1], P(not A) = 1 − P(A), P(A ∪ B) = P(A) + P(B) − P(A ∩ B).
- **Conditional:** P(A | B) = P(A ∩ B) / P(B).
- **Independence:** P(A ∩ B) = P(A)·P(B) ⇔ P(A | B) = P(A).
- **Bayes:** P(A | B) = P(B | A)·P(A) / P(B), with
  P(B) = P(B | A)P(A) + P(B | not A)P(not A) (law of total probability).
- **Base-rate fallacy:** a 99 %-accurate test for a rare disease still produces mostly false
  positives.

## 3. Random variables and distributions

| Distribution | Models | Mean | Variance |
|---|---|---|---|
| Bernoulli(p) | one yes/no trial | p | p(1 − p) |
| Binomial(n, p) | # successes in n trials: C(n,k)pᵏ(1−p)ⁿ⁻ᵏ | np | np(1 − p) |
| Poisson(λ) | # rare events in an interval: e^(−λ)·λᵏ / k! | λ | λ |
| Uniform(a, b) | equally likely values | (a+b)/2 | (b−a)²/12 |
| Normal(μ, σ²) | sums of many small effects | μ | σ² |
| Exponential(λ) | waiting times | 1/λ | 1/λ² |

E[aX + b] = aE[X] + b, Var(aX + b) = a²Var(X). For independent X, Y:
Var(X + Y) = Var X + Var Y.

## 4. Sampling, CLT and confidence intervals

- The **sample mean** x̄ varies from sample to sample; its standard deviation is the
  **standard error** SE = σ / √n.
- **Central Limit Theorem:** for large n, x̄ ≈ Normal(μ, σ²/n) *whatever* the shape of the
  population.
- **95 % confidence interval** for μ: x̄ ± 1.96·s/√n (or t₀.₉₇₅,ₙ₋₁ instead of 1.96 for small n).
  Meaning: the *procedure* captures the true μ in 95 % of repeated samples.

## 5. Hypothesis testing

1. H₀ (no effect) vs H₁ (effect). 2. Choose α (often 0.05). 3. Compute a test statistic.
4. p-value = P(statistic at least as extreme | H₀). 5. Reject H₀ if p < α.

| Question | Test (used in M104 projects) |
|---|---|
| two means (independent groups) | Welch t-test (P2 Diabetes, P10 Air quality) |
| two proportions | z-test for proportions (P1 A/B testing) |
| ≥ 3 means | ANOVA (P3, P7, P8) |
| two categorical variables | χ² test of independence (P4, P6) |
| normality | Shapiro–Wilk, Kolmogorov–Smirnov |

- Type I error = rejecting a true H₀ (probability α); Type II = missing a real effect.
- **Statistical ≠ practical significance**: with huge n, tiny effects become "significant".
  Report an **effect size** (Cohen's d, difference of proportions) and a CI.
- A **permutation test** builds the null distribution by shuffling the group labels — no
  distributional assumption needed.

## 6. Covariance, correlation, regression

- cov(X, Y) = Σ(xᵢ − x̄)(yᵢ − ȳ) / (n − 1) — sign = direction of the joint variation.
- Pearson r = cov / (sₓ s_y) ∈ [−1, 1] measures **linear** association; Spearman = Pearson on
  ranks (monotonic association, robust).
- **Correlation is not causation**; one outlier can create or destroy a correlation.
- Simple linear regression ŷ = a + b·x with b = cov(x, y)/var(x), a = ȳ − b·x̄, and
  R² = r². Multiple regression → see [M08](../Linear_Algebra/Matrices/Exercises/M08_L4_linear_regression_normal_equations.md).

---

➡ Practise: [Exercises](README.md#exercises)
