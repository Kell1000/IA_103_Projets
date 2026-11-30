# Learning Roadmap

[← Home](README.md) · [Progress](PROGRESS.md) · [Problem tracker](PROBLEM_TRACKER.md)

A sequential path from Python basics to the mathematics used in the M104 and M108 modules.
Each stage lists **what to read**, **what to solve**, and a **checkpoint** — move on when you
can do the checkpoint without looking at the solution.

Rhythm suggestion: 4–6 hours per week → about 10–12 weeks. Spend at least 20–30 minutes on
an exercise before opening a hint, and redo exercises marked 🔁 a week later.

---

## Stage 1 — Python problem-solving foundations (week 1–2)

- Read: [Python/README.md](Python/README.md) — the 5-step method.
- Solve: **P01** (hash map) → **P02** (binary search) → **P04** (stack).
- ✅ Checkpoint: explain why P01 goes from O(n²) to O(n), and state the loop invariant of P02.

## Stage 2 — Vectors (week 2–3)

- Read: [Vectors/CONCEPTS.md](Mathematics/Linear_Algebra/Vectors/CONCEPTS.md) §1–7.
- Solve: **V01 → V02 → V03 → V04 → V05**.
- Python link: **P06** (build your own `Vector` class).
- ✅ Checkpoint: from memory, derive the projection formula and explain why feature scaling
  changes a nearest-neighbour prediction (V03).

## Stage 3 — Descriptive statistics (week 4)

- Read: [Statistics CONCEPTS.md](Mathematics/Statistics_Probability/CONCEPTS.md) §1.
- Solve: **S01 → S02 → S03**. Python link: **P03** (sliding window / moving average).
- ✅ Checkpoint: explain n vs n − 1, and why the 3-sigma rule can miss outliers that Tukey's
  fences catch.

## Stage 4 — Matrices and linear systems (week 5–6)

- Read: [Matrices/CONCEPTS.md](Mathematics/Linear_Algebra/Matrices/CONCEPTS.md) §1–8.
- Solve: **M01 → M02 → M03 → M04 → M05**, then **V06** and **M06** (rank).
- ✅ Checkpoint: solve a 3×3 system by hand with Gaussian elimination, and classify a system
  as none / unique / infinite with ranks only.

## Stage 5 — Probability (week 7)

- Read: Statistics CONCEPTS §2–3.
- Solve: **S04 → S05 → S06**. Python link: **P05** (counting paths ↔ combinatorics).
- ✅ Checkpoint: explain the base-rate fallacy with a table of 10 000 people.

## Stage 6 — Inferential statistics (week 8–9)

- Read: Statistics CONCEPTS §4–6 and the M104 decks
  ([hypothesis tests](Projets_M104/hypothese_test.pptx), [ANOVA](Projets_M104/ANOVA_test.pptx)).
- Solve: **S07 → S08 → S09**.
- ✅ Checkpoint: state what a p-value is *and is not*; explain the difference between
  "significant" and "important".

## Stage 7 — Eigenvalues, bases and the geometry of data (week 10)

- Read: Matrices CONCEPTS §9 and Vectors CONCEPTS §8–9.
- Solve: **V07 → M07**.
- ✅ Checkpoint: explain why power iteration converges and what the stationary distribution of
  a Markov chain is.

## Stage 8 — Real-world data science (week 11–12)

All Level 4 exercises use the datasets of the M104 projects.

- Solve: **S10 → M08** (regression two ways), **S11** (t-test pipeline), **S12** (χ²),
  **M09** (PCA), **V08** (text similarity).
- Then re-open one M104 project notebook (see [Projets_M104](Projets_M104/README.md)) and
  rewrite its statistical test from scratch with your own functions.
- ✅ Checkpoint: present one L4 analysis in 5 minutes: question, hypotheses, data cleaning
  decisions, test, effect size, conclusion.

## Stage 9 — Towards machine learning (after the roadmap)

- The ML ideas already met: k-NN (V03), cosine similarity (V08), linear & ridge regression
  (M08, S10), PCA (M09), precision/recall (S05), Markov chains (M07).
- Continue with [Projets_M108](Projets_M108/README.md): a dense layer is `W @ x + b` (M02),
  L2 regularisation is the ridge penalty (M08 challenge).
- Suggested next exercises to add (see [PROGRESS.md](PROGRESS.md#next-steps)): gradient descent,
  logistic regression from scratch, ANOVA from scratch, k-means.
