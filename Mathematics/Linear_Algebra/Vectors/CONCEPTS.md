# Vectors — Concepts

[← Vectors section](README.md) · [Mathematics](../../README.md) · [Home](../../../README.md)

A **vector** in ℝⁿ is an ordered list of n real numbers. In data science, *every row of a
dataset is a vector*: a patient `(glucose, BMI, age)` is a vector in ℝ³.

---

## 1. Representation

```python
import numpy as np
u = [3, 4]              # plain Python list
v = np.array([3, 4])    # NumPy array (vectorised operations)
```
Geometrically, `u = (3, 4)` is an arrow from the origin to the point (3, 4).

## 2. Addition, subtraction, scalar multiplication

Component-wise, and **only between vectors of the same dimension**:

| Operation | Formula | Geometry |
|---|---|---|
| u + v | (u₁+v₁, …, uₙ+vₙ) | put v at the tip of u |
| u − v | (u₁−v₁, …, uₙ−vₙ) | arrow from v's tip to u's tip |
| c·u | (c·u₁, …, c·uₙ) | stretch (|c|>1), shrink (|c|<1), flip (c<0) |

## 3. Dot product

u · v = Σ uᵢ vᵢ = ‖u‖ ‖v‖ cos θ

- `> 0` → angle < 90° (same general direction)
- `= 0` → **orthogonal** (perpendicular)
- `< 0` → angle > 90°

```python
np.dot(u, v)    # or u @ v
```

## 4. Norms (lengths)

| Norm | Formula | Meaning |
|---|---|---|
| L1 (Manhattan) | Σ \|uᵢ\| | distance walking on a grid of streets |
| L2 (Euclidean) | √(Σ uᵢ²) = √(u·u) | straight-line length |
| L∞ (max) | max \|uᵢ\| | largest single component |

```python
np.linalg.norm(u, 1), np.linalg.norm(u), np.linalg.norm(u, np.inf)
```

## 5. Distance between vectors

d(u, v) = ‖u − v‖. The *cosine distance* 1 − cos θ compares **directions** and ignores length
(useful for text, where a long document should not look "far" from a short one on the same topic).

## 6. Unit vectors

û = u / ‖u‖ has length 1 and keeps the direction. The zero vector has **no direction**, so it
cannot be normalised.

## 7. Projection

The projection of **b** onto **a** is the "shadow" of b on the line of a:

proj_a(b) = (a·b / a·a) · a and b = proj_a(b) + (b − proj_a(b)), the second part ⟂ a.

This decomposition is the core idea of least squares regression.

## 8. Linear combination, independence, span

- A **linear combination** of v₁…v_k is c₁v₁ + … + c_kv_k.
- The vectors are **linearly independent** if the only combination equal to **0** is
  c₁ = … = c_k = 0, i.e. none of them is a combination of the others.
- Practical test: put them as rows of a matrix; they are independent ⇔ **rank = k**.
- In ℝⁿ, more than n vectors are **always** dependent.

## 9. Basis and dimension

A **basis** of ℝⁿ is a set of n independent vectors: every vector has **one unique** set of
coordinates in it. The **dimension** is the number of vectors in any basis.
An **orthonormal** basis (unit, mutually orthogonal vectors) makes coordinates trivial:
cᵢ = v · eᵢ. Gram–Schmidt builds one from any basis.

## 10. Where this appears in data science / ML

| Concept | Application |
|---|---|
| distance | k-nearest neighbours, k-means clustering (see *Fraud detection* project) |
| cosine similarity | search engines, recommender systems, embeddings |
| dot product | a neuron computes w·x + b (see M108 notebook) |
| projection | linear regression, PCA |
| independence / basis | multicollinearity, dimensionality reduction |

---

➡ Practise: [Exercises](README.md#exercises)
