"""M09 — PCA From Scratch on the Diabetes Dataset (solution).

Mathematical reasoning
----------------------
PCA looks for the unit direction v maximising the variance of the projected
data Var(Zv) = vᵀ C v (Z centred, C = ZᵀZ/n). Maximising vᵀCv subject to
||v|| = 1 (Lagrange) gives C v = λ v: the best direction is the eigenvector of
the largest eigenvalue, and the variance captured is exactly λ.
C is symmetric → real eigenvalues, orthogonal eigenvectors (spectral theorem),
so the components are uncorrelated.

Standardisation: without it, Insulin (std ≈ 100) would dominate the variance
and PC1 would just be "Insulin". After z-scoring, diag(C) = 1 and
trace(C) = Σλ = p = 8.

Zeros: impossible values (BMI = 0, Glucose = 0 …) are missing values; left
as 0 they create artificial extreme points that distort the covariance.

SVD: Z = U S Vᵀ ⇒ ZᵀZ/n = V (S²/n) Vᵀ ⇒ λ_i = s_i² / n and the right singular
vectors are the principal directions.

Interpretation (values printed by main): PC1 has positive loadings on all 8
features, the largest on Glucose, SkinThickness, BMI and Age — an "overall
risk" axis. Diabetic patients score ≈ 1.0 on average vs ≈ -0.5 for the
others. PC1 explains only ≈ 28 %; 5 components are needed for ≥ 80 %: the
medical features are not strongly redundant.

Complexity
----------
Covariance O(n p²); eigh O(p³). Here p = 8, so the covariance dominates.

Edge cases
----------
std = 0 → feature dropped (cannot be standardised); sign of eigenvectors fixed
by making the largest |loading| positive.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

REPO = next(p for p in Path(__file__).resolve().parents if (p / "Projets_M104").is_dir())
DATA = REPO / "Projets_M104" / "hafsa_khadija" / "Healthcare-Diabetes.csv"
FEATURES = ["Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI",
            "DiabetesPedigreeFunction", "Age"]
ZERO_IS_MISSING = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]


def load_clean() -> pd.DataFrame:
    df = pd.read_csv(DATA)
    cols = df[ZERO_IS_MISSING].replace(0, np.nan)
    df[ZERO_IS_MISSING] = cols.fillna(cols.median())
    return df


def standardise(x: np.ndarray) -> np.ndarray:
    std = x.std(axis=0)
    keep = std > 0
    return (x[:, keep] - x[:, keep].mean(axis=0)) / std[keep]


def pca(z: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return (eigenvalues desc, eigenvectors as columns) of the covariance of z."""
    c = z.T @ z / z.shape[0]
    vals, vecs = np.linalg.eigh(c)
    order = np.argsort(vals)[::-1]
    vals, vecs = vals[order], vecs[:, order]
    signs = np.sign(vecs[np.abs(vecs).argmax(axis=0), np.arange(vecs.shape[1])])
    return vals, vecs * signs


def n_components_for(vals: np.ndarray, threshold: float = 0.8) -> int:
    return int(np.searchsorted(np.cumsum(vals) / vals.sum(), threshold) + 1)


def check() -> None:
    vals, vecs = pca(np.array([[1.0, 1.0], [-1.0, -1.0]]))
    assert np.allclose(vals, [2, 0]) and np.allclose(vecs[:, 0], [2 ** -0.5, 2 ** -0.5])
    raw = pd.read_csv(DATA)
    df = load_clean()
    assert (raw[ZERO_IS_MISSING] == 0).sum().sum() > 0
    assert (df[ZERO_IS_MISSING] == 0).sum().sum() == 0
    z = standardise(df[FEATURES].to_numpy(float))
    c = z.T @ z / len(z)
    assert np.allclose(c, c.T) and np.allclose(np.diag(c), 1)
    vals, vecs = pca(z)
    assert np.isclose(vals.sum(), len(FEATURES))
    assert np.all(np.diff(vals) <= 1e-12)
    assert np.allclose(vecs.T @ vecs, np.eye(len(FEATURES)))
    assert np.allclose(c @ vecs[:, 0], vals[0] * vecs[:, 0])
    s = np.linalg.svd(z, compute_uv=False)
    assert np.allclose(s ** 2 / len(z), vals)
    scores = z @ vecs[:, :2]
    pc1 = pd.Series(scores[:, 0]).groupby(df["Outcome"]).mean()
    assert abs(pc1[1] - pc1[0]) > 0.5  # PC1 separates the groups on average


if __name__ == "__main__":
    check()
    df = load_clean()
    z = standardise(df[FEATURES].to_numpy(float))
    vals, vecs = pca(z)
    print("explained variance ratio:", np.round(vals / vals.sum(), 3))
    print("components for ≥ 80 %:", n_components_for(vals))
    print(pd.DataFrame(vecs[:, :2], index=FEATURES, columns=["PC1", "PC2"]).round(2))
    print("mean PC1 by Outcome:", pd.Series((z @ vecs[:, 0])).groupby(df["Outcome"]).mean().round(2).to_dict())
    print("M09: all checks passed")
