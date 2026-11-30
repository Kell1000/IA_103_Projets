"""S05 — Bayes' Theorem and the Base-Rate Fallacy (solution).

Mathematical reasoning
----------------------
P(D | +) = P(+ | D) P(D) / [P(+ | D) P(D) + (1 - spec) (1 - P(D))].

Prevalence 1 %, sens 99 %, spec 95 %. Out of 10 000 people:
  100 sick → 99 test positive;  9 900 healthy → 495 false positives.
  P(D | +) = 99 / (99 + 495) ≈ 16.7 %. Most positives are healthy!
Second positive test: prior 0.1667 → posterior ≈ 79.8 %.
In odds form: prior odds 1/99, likelihood ratio 0.99/0.05 = 19.8,
after one test 0.2, after two 3.96 → 3.96/4.96 ≈ 0.798. Sequential updating
is just multiplying by the likelihood ratio each time (for independent tests).

Clinic with prevalence 35 %: P(D | +) ≈ 91.4 %. The same test has very
different predictive value depending on the population (base rate).

Spam: P(spam | free) = 0.25·0.4 / (0.25·0.4 + 0.02·0.6) = 0.1/0.112 ≈ 89.3 %.

ML link: recall = TP/(TP+FN) depends only on positives; precision =
TP/(TP+FP) also depends on how many negatives there are → it falls when the
positive class becomes rare, recall stays the same.

Complexity
----------
O(1) per update, O(k) for k tests.

Edge cases
----------
prior 0 → 0, prior 1 → 1 whatever the evidence; spec = 1 → P(D|+) = 1
(if prior > 0 and sens > 0); P(+) = 0 → undefined (ValueError).
"""

from __future__ import annotations


def posterior(prior: float, sensitivity: float, specificity: float) -> float:
    p_pos = sensitivity * prior + (1 - specificity) * (1 - prior)
    if p_pos == 0:
        raise ValueError("P(+) = 0: a positive result is impossible")
    return sensitivity * prior / p_pos


def natural_frequencies(prior: float, sens: float, spec: float,
                        population: int = 10_000) -> dict[str, float]:
    sick = prior * population
    healthy = population - sick
    return {"sick": sick, "true_pos": sens * sick,
            "healthy": healthy, "false_pos": (1 - spec) * healthy}


def precision_recall(tp: int, fp: int, fn: int) -> tuple[float, float]:
    return tp / (tp + fp), tp / (tp + fn)


def check() -> None:
    assert abs(posterior(0.5, 0.9, 0.9) - 0.9) < 1e-12
    p1 = posterior(0.01, 0.99, 0.95)
    assert abs(p1 - 1 / 6) < 1e-3
    nf = natural_frequencies(0.01, 0.99, 0.95)
    assert round(nf["true_pos"]) == 99 and round(nf["false_pos"]) == 495
    p2 = posterior(p1, 0.99, 0.95)
    assert abs(p2 - 0.798) < 1e-3
    odds = (0.01 / 0.99) * (0.99 / 0.05) ** 2
    assert abs(odds / (1 + odds) - p2) < 1e-12
    assert abs(posterior(0.35, 0.99, 0.95) - 0.9141) < 1e-3
    assert abs(posterior(0.4, 0.25, 0.98) - 0.8929) < 1e-3
    assert posterior(0.0, 0.99, 0.95) == 0 and posterior(1.0, 0.99, 0.95) == 1
    assert posterior(0.01, 0.99, 1.0) == 1
    # recall fixed at 90 %, false-positive rate 5 %, vary class balance
    for n_pos, n_neg in [(500, 500), (50, 950)]:
        tp, fn = int(0.9 * n_pos), n_pos - int(0.9 * n_pos)
        fp = int(0.05 * n_neg)
        prec, rec = precision_recall(tp, fp, fn)
        assert rec == 0.9
    assert precision_recall(45, 47, 5)[0] < precision_recall(450, 25, 50)[0]


if __name__ == "__main__":
    check()
    print("S05: all checks passed")
