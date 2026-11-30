"""V08 — Recommending Similar Projects With Cosine Similarity (solution).

Mathematical reasoning
----------------------
Each document becomes a vector of word counts in R^V. Cosine similarity
cos(x, y) = x·y / (||x|| ||y||) compares the word *proportions* (direction),
not the length: repeating "test" ten times scales part of the vector but a
document twice as long with the same proportions keeps cosine = 1, whereas
its Euclidean distance to others would grow.

Normalising rows (Xn = X / ||X||) makes every row a unit vector, so all
pairwise cosines are the entries of the Gram matrix S = Xn Xnᵀ (one BLAS call).

TF-IDF multiplies counts by log(N/df): words present in many documents
("test", "significant", "data") get a small weight, so similarity is driven
by distinctive words (e.g. "chi", "contingency", "anova"). Words present in
all documents get weight 0.

Answer (Q5): HR attrition → P9 Industry and P4 E-commerce in both weightings:
the three χ² / contingency-table projects. The 3rd neighbour changes
(P1 with counts, P8 with TF-IDF) because shared generic words lose weight.
TF-IDF is not magic: on 10 tiny documents, single shared words can still
dominate — always inspect the results.

Complexity
----------
Bag of words: O(total tokens). S = Xn Xnᵀ: O(N² V) time, O(N²) memory.

Edge cases
----------
empty document → zero row, left as zero after normalisation (similarity 0
with everything) instead of dividing by 0; ties → stable argsort order.
"""

from __future__ import annotations

import re

import numpy as np

# Paraphrased from Projets_M104/M104_IA.pdf (main question + test of each project).
PROJECTS = {
    "P1 Marketing A/B": "marketing campaign conversion rate version A version B proportion test "
                        "t-test uplift segments customers significant difference",
    "P2 Diabetes": "health patients glucose level diabetic non diabetic t-test BMI age "
                   "boxplots distribution significant difference",
    "P3 Education": "students performance learning method ANOVA gender socio economic level "
                    "comparative visualisation significant difference",
    "P4 E-commerce": "online retail purchase behaviour product category customer profile country "
                     "contingency table chi-square test dependence heatmap segments",
    "P5 Finance": "stock returns two assets mean returns t-test risk volatility time series "
                  "significant difference",
    "P6 HR attrition": "employees attrition department job role proportions contingency table "
                       "chi-square test dependence salary seniority dashboard",
    "P7 Transport": "NYC taxi trip duration periods of the day ANOVA peak hours variability "
                    "zones time visualisation",
    "P8 Social media": "instagram engagement content type ANOVA interactions publication hour "
                       "time trends dashboard",
    "P9 Industry": "manufacturing quality control defect rate machine contingency table "
                   "chi-square test dependence critical periods",
    "P10 Environment": "air quality pollution urban rural zones t-test pollutants seasonal "
                       "variations peaks significant difference",
}

STOP_WORDS = {"the", "of", "is", "a", "an", "and", "or", "to", "in", "on", "two", "version"}


def tokenize(text: str) -> list[str]:
    words = re.findall(r"[a-z]+", text.lower())
    return [w for w in words if len(w) > 1 and w not in STOP_WORDS]


def bag_of_words(docs: list[str]) -> tuple[list[str], np.ndarray]:
    tokens = [tokenize(d) for d in docs]
    vocab = sorted({w for t in tokens for w in t})
    index = {w: j for j, w in enumerate(vocab)}
    x = np.zeros((len(docs), len(vocab)))
    for i, t in enumerate(tokens):
        for w in t:
            x[i, index[w]] += 1
    return vocab, x


def tfidf(x: np.ndarray) -> np.ndarray:
    df = (x > 0).sum(axis=0)
    return x * np.log(x.shape[0] / df)


def cosine_matrix(x: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(x, axis=1, keepdims=True)
    xn = np.divide(x, norms, out=np.zeros_like(x, dtype=float), where=norms > 0)
    return xn @ xn.T


def recommend(i: int, s: np.ndarray, k: int = 3) -> list[int]:
    scores = s[i].copy()
    scores[i] = -np.inf
    return list(np.argsort(-scores, kind="stable")[:k])


def recommendations(name: str, weighting: str = "counts", k: int = 3) -> list[str]:
    names = list(PROJECTS)
    _, x = bag_of_words(list(PROJECTS.values()))
    if weighting == "tfidf":
        x = tfidf(x)
    return [names[j] for j in recommend(names.index(name), cosine_matrix(x), k)]


def check() -> None:
    assert tokenize("Is the A/B test significant?") == ["test", "significant"]
    vocab, x = bag_of_words(["data data test", "test", ""])
    assert vocab == ["data", "test"] and x.tolist() == [[2, 1], [0, 1], [0, 0]]
    s = cosine_matrix(x)
    assert np.allclose(np.diag(s)[:2], 1) and s[2].tolist() == [0, 0, 0]
    assert np.allclose(s, s.T)
    # scaling invariance: doubling a document keeps cosine = 1
    assert np.isclose(cosine_matrix(np.array([[1.0, 2.0], [2.0, 4.0]]))[0, 1], 1)
    hr = recommendations("P6 HR attrition", "tfidf", 2)
    assert set(hr) == {"P4 E-commerce", "P9 Industry"}  # the other chi-square projects
    assert tfidf(np.array([[1.0, 1.0], [1.0, 0.0]]))[:, 0].tolist() == [0.0, 0.0]


if __name__ == "__main__":
    check()
    for w in ("counts", "tfidf"):
        print(w, "→", recommendations("P6 HR attrition", w))
    print("V08: all checks passed")
