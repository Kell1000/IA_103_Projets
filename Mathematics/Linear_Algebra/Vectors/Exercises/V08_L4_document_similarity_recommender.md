# V08 — Recommending Similar Projects With Cosine Similarity

[← Vectors](../README.md) · [Solution](../Solutions/V08_L4_document_similarity_recommender.py)

## Category
Vectors (application to data science)

## Difficulty
Advanced — **Level 4** (real-world application)

## Objective
Turn text into vectors, compare them with cosine similarity using **matrix operations**
instead of loops, and see why normalising lengths matters.

## Problem Statement
The M104 brief ([`Projets_M104/M104_IA.pdf`](../../../../Projets_M104/M104_IA.pdf)) describes
10 projects. Short descriptions are given in the solution file as `PROJECTS` (copy them, they
are the data, not the solution).

1. `tokenize(text)` → lowercase words, letters only, ignoring a small stop-word list.
2. `bag_of_words(docs)` → `(vocabulary, X)` where `X[i, j]` = count of word j in doc i
   (NumPy array, shape `(n_docs, n_words)`).
3. `cosine_matrix(X)` → the `(n_docs, n_docs)` matrix of cosine similarities, computed with
   **one matrix product** after normalising the rows.
4. `recommend(i, S, k)` → the k most similar projects to project i (excluding itself).
5. Which projects are recommended for the *HR attrition* project? Do the recommendations make
   sense in terms of **statistical test used**?
6. Replace raw counts by **TF-IDF** weights (`tf · log(N / df)`). Which recommendations
   change and why?

## Example
```
Input:  tokenize("Is the A/B test significant?")
Output: ['test', 'significant']   # 'is', 'the', single letters removed
```

## Hints
<details><summary>Hint 1</summary>Normalise each row: <code>Xn = X / np.linalg.norm(X, axis=1, keepdims=True)</code>. Then cos(i, j) = Xn[i]·Xn[j].</details>
<details><summary>Hint 2</summary>All pairwise dot products at once: <code>Xn @ Xn.T</code>.</details>
<details><summary>Hint 3</summary>To exclude the project itself, set its own similarity to −∞ before sorting (<code>np.argsort</code>).</details>

## Mathematical Reasoning (think first)
Why does a long description repeating "test" ten times not automatically become "closer" to
everything with cosine similarity, while it would with Euclidean distance?

## Solution
[`../Solutions/V08_L4_document_similarity_recommender.py`](../Solutions/V08_L4_document_similarity_recommender.py)

## Complexity Analysis
Building X for N docs and V words; computing S? Memory of S?

## Edge Cases
- an empty document (zero vector → division by zero)
- a word appearing in every document (IDF = 0)
- ties in similarity

## Challenge
Reduce the vectors to 2 dimensions with an SVD (`np.linalg.svd`) and plot the projects with
Matplotlib: do projects using the same statistical test cluster together?
