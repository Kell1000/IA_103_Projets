# Progress

[← Home](README.md) · [Roadmap](ROADMAP.md) · [Problem tracker](PROBLEM_TRACKER.md)

## My learning progress

Last updated: 2026-11-30 — *starting point, nothing solved yet.*

| Roadmap stage | Exercises | Solved | Status |
|---|---|---|---|
| 1 — Python foundations | P01, P02, P04 | 0 / 3 | ⬜ not started |
| 2 — Vectors | V01–V05, P06 | 0 / 6 | ⬜ |
| 3 — Descriptive statistics | S01–S03, P03 | 0 / 4 | ⬜ |
| 4 — Matrices & systems | M01–M06, V06 | 0 / 7 | ⬜ |
| 5 — Probability | S04–S06, P05 | 0 / 4 | ⬜ |
| 6 — Inferential statistics | S07–S09 | 0 / 3 | ⬜ |
| 7 — Eigenvalues & bases | V07, M07 | 0 / 2 | ⬜ |
| 8 — Real-world data science | S10–S12, M08, M09, V08 | 0 / 6 | ⬜ |
| **Total** | | **0 / 35** | |

### Weekly log
Copy this block each week.

```
### Week of YYYY-MM-DD
- Solved:
- Hardest idea:
- To redo (🔁):
- Next week:
```

---

## Repository status

| Area | State |
|---|---|
| Audit | ✅ [AUDIT.md](AUDIT.md) |
| Vectors | ✅ lesson + 8 exercises + 8 solutions |
| Matrices (incl. systems, eigenvalues) | ✅ lesson + 9 exercises + 9 solutions |
| Statistics & Probability | ✅ lesson + 12 exercises + 12 solutions + `special_functions.py` |
| Python & Algorithms | ✅ guide + 6 exercises + 6 solutions |
| Automated checks | ✅ `python -m pytest tests/ -q` (solutions, Markdown links, tracker sync) |
| M104 / M108 indexes | ✅ [Projets_M104/README.md](Projets_M104/README.md), [Projets_M108/README.md](Projets_M108/README.md) |
| Clean-up of existing files | ⏸ awaiting approval — see [AUDIT.md §5](AUDIT.md#5-recommendations) |

### Next steps
- Exercises worth adding later (not created to avoid low-value volume): gradient descent,
  logistic regression from scratch, one-way ANOVA from scratch, k-means, normality tests
  (Shapiro–Wilk / Q–Q plot), SVD and image compression.
- `Data_Science/` and `Machine_Learning/` folders were **not** created empty: today the M104
  and M108 folders play that role. Create them when the first content exists.

---

## Change log

### 2026-11-30 — Reorganisation into a learning environment
**No existing file was moved, renamed, modified or deleted.** The only exception is
`README.md`, whose original French paragraph is kept verbatim at the top, followed by the new
navigation.

Added:
- `AUDIT.md`, `ROADMAP.md`, `PROGRESS.md`, `PROBLEM_TRACKER.md`, `requirements.txt`, `.gitignore`
- `Mathematics/` — `README.md`, `Linear_Algebra/README.md`,
  `Vectors/` (CONCEPTS, README, V01–V08 exercises + solutions),
  `Matrices/` (CONCEPTS, README, M01–M09 exercises + solutions),
  `Statistics_Probability/` (CONCEPTS, README, S01–S12 exercises + solutions, `special_functions.py`)
- `Python/` — `README.md`, `Problem_Solving/` P01–P06 exercises + solutions
- `Projets_M104/README.md`, `Projets_M108/README.md` — indexes linking projects ↔ exercises
- `tests/` — `test_solutions.py`, `test_links.py`, `test_tracker.py`

Findings recorded during the work: duplicated rows in `Healthcare-Diabetes.csv`, AirQuality
file format (see [Projets_M104/README.md](Projets_M104/README.md#known-data-quality-points-found-while-building-the-exercises)).
