"""V03 — Distances and the Nearest Neighbour (solution).

Mathematical reasoning
----------------------
Euclidean distance = ||u - v||_2, Manhattan = ||u - v||_1. Both are metrics:
d(u,v) = 0 iff u = v, symmetric, triangle inequality.

Raw features: the raw distance treats 1 mg/dL of glucose exactly like 1 BMI
point, although glucose spreads about 5x more across patients (std ≈ 36 vs
≈ 7). Nearest to x = (140, 25.0) is D (137, 43.1), distance ≈ 18.3: its glucose
gap is tiny (3) and its BMI gap of 18.1 points "costs" only 18.1, whereas E
(116, 25.6) is at ≈ 24.0 because of a 24 mg/dL glucose gap.

After standardisation every feature is measured in standard deviations. D's
BMI gap becomes ≈ 2.6 std (huge) while E's glucose gap is only ≈ 0.7 std; the
nearest becomes E — a non-diabetic, so a 1-NN prediction flips!
Feature scaling is therefore a modelling decision, not a technicality (see sklearn.preprocessing.StandardScaler).

Cosine similarity ignores length: (85, 26.6) and (170, 53.2) have cosine 1,
although the second patient is far more at risk. Cosine is suited to
direction-only data (text, embeddings), not to magnitudes. Cosine distance
1 - cos also violates d(u,v)=0 => u=v.

Complexity
----------
nearest: O(m·n) time, O(1) extra space (O(m·n) for standardisation copy).

Edge cases
----------
ties -> first point in input order wins (documented, deterministic); cosine
with zero vector -> ValueError; zero std feature -> left unscaled (all 0).
"""

from __future__ import annotations

import math
from typing import Callable

Vector = list[float]

PATIENTS: dict[str, Vector] = {
    "A": [85, 26.6],
    "B": [183, 23.3],
    "C": [89, 28.1],
    "D": [137, 43.1],
    "E": [116, 25.6],
}
NEW_PATIENT: Vector = [140, 25.0]


def euclidean(u: Vector, v: Vector) -> float:
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(u, v, strict=True)))


def manhattan(u: Vector, v: Vector) -> float:
    return sum(abs(a - b) for a, b in zip(u, v, strict=True))


def cosine_similarity(u: Vector, v: Vector) -> float:
    nu = math.sqrt(sum(a * a for a in u))
    nv = math.sqrt(sum(b * b for b in v))
    if nu == 0 or nv == 0:
        raise ValueError("cosine similarity undefined for the zero vector")
    return sum(a * b for a, b in zip(u, v, strict=True)) / (nu * nv)


def nearest(x: Vector, points: dict[str, Vector],
            distance: Callable[[Vector, Vector], float]) -> str:
    return min(points, key=lambda k: distance(x, points[k]))  # min keeps first on ties


def standardise(points: dict[str, Vector], x: Vector) -> tuple[dict[str, Vector], Vector]:
    """Z-score each feature using mean/std of the known points (population std)."""
    cols = list(zip(*points.values()))
    means = [sum(c) / len(c) for c in cols]
    stds = [math.sqrt(sum((v - m) ** 2 for v in c) / len(c)) for c, m in zip(cols, means)]

    def z(p: Vector) -> Vector:
        return [(v - m) / s if s > 0 else 0.0 for v, m, s in zip(p, means, stds)]

    return {k: z(p) for k, p in points.items()}, z(x)


def check() -> None:
    assert euclidean([0, 0], [3, 4]) == 5.0 and manhattan([0, 0], [3, 4]) == 7
    assert cosine_similarity([1, 0], [0, 2]) == 0.0
    assert abs(cosine_similarity([85, 26.6], [170, 53.2]) - 1) < 1e-12
    assert nearest(NEW_PATIENT, PATIENTS, euclidean) == "D"
    zp, zx = standardise(PATIENTS, NEW_PATIENT)
    assert nearest(zx, zp, euclidean) == "E"
    assert nearest([0, 0], {"p": [1, 0], "q": [0, 1]}, euclidean) == "p"  # tie rule
    try:
        cosine_similarity([0, 0], [1, 1])
    except ValueError:
        pass
    else:
        raise AssertionError


if __name__ == "__main__":
    check()
    print("raw nearest:", nearest(NEW_PATIENT, PATIENTS, euclidean))
    zp, zx = standardise(PATIENTS, NEW_PATIENT)
    print("standardised nearest:", nearest(zx, zp, euclidean))
    print("V03: all checks passed")
