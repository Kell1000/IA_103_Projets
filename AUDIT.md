# Repository Audit — `IA_103_Projets`

> **Phase 1 snapshot** taken on 2026-11-30 on branch `claude/quirky-hopper-zn4vle`
> (identical to `main` at commit `7a32ff2`). Nothing was modified or deleted
> while producing this audit. Section 6 records what was changed afterwards.

---

## 1. What this repository is

A **course delivery repository** for the IA (Intelligence Artificielle) track, managed by the
trainer and fed by students through **pull requests from their forks** (PRs #8 → #20).

| Module | Theme | Content in the repo |
|---|---|---|
| **M104** | Statistical hypothesis testing + data visualisation | Project brief (`M104_IA.pdf`, 10 projects), team list (`Binome Projets.xlsx`), 3 lecture decks (hypothesis tests, normality tests, ANOVA), **9 student team folders** |
| **M108** | Deep learning (Keras) | Official TP booklet (PDF), theory summary (PPTX), one regularisation notebook |

Size: **≈ 246 MB** working tree, 39 tracked files, no Git LFS.

## 2. Current structure (before reorganisation)

```
IA_103_Projets/
├── README.md                         (2 lines, French)
├── Regularisation_FR (1).ipynb       ← byte-identical copy of the M108 notebook
├── .idea/                            ← PyCharm settings committed by a contributor
├── Projets_M104/
│   ├── M104_IA.pdf                   project brief (10 projects + standard pipeline)
│   ├── Binome Projets.xlsx           team ↔ project mapping
│   ├── hypothese_test.pptx           lecture: hypothesis testing
│   ├── Tests_Normalite.pptx          lecture: normality tests
│   ├── ANOVA_test.pptx               lecture: ANOVA
│   ├── imad_hamza/                   P1 Marketing A/B test
│   ├── hafsa_khadija/                P2 Diabetes
│   ├── ismail_yasser_anass/          P3 Education  (dataset only)
│   ├── ayoub_yassine/                P4 E-commerce
│   ├── Zakaria & Ahmed/              P5 (Finance in brief) → fraud detection delivered
│   ├── hossam/                       P6 HR attrition
│   ├── Alaa_Aya/                     P7 NYC taxi
│   ├── HAMRAOUI_AJABBOUNE/           P8 Social media
│   └── Ziyad_Abdennour/              P10 Air quality
└── Projets_M108/
    ├── Travaux pratiques M108 - nouveau progr.pdf
    ├── Résumé théorique M108 - nouveau progr.pptx
    └── Regularisation_FR (1).ipynb   L1/L2/Dropout regularisation TP (Keras)
```

## 3. Inventory of the M104 projects

| # | Team folder | Topic | Statistical method (detected in code) | Notebook state | Dataset |
|---|---|---|---|---|---|
| 1 | `imad_hamza` | Marketing A/B test | two-proportion z-test, χ², power analysis | complete, documented | `marketing_AB.csv` (21 MB) |
| 2 | `hafsa_khadija` | Diabetes | Welch t-test, logistic regression | 3 code cells never executed; reads `/content/sample_data/diabetes.csv` but the file in the folder is `Healthcare-Diabetes.csv` | `Healthcare-Diabetes.csv` |
| 2 | `hafsa_khadija` | Interpretation | — (13 markdown cells, no code) | text only | — |
| 3 | `ismail_yasser_anass` | Education (ANOVA) | — | **no notebook** | `edu.csv` (World-Bank style country data, *not* the "Students Performance" dataset of the brief) |
| 4 | `ayoub_yassine` | E-commerce | χ² independence, IQR outliers | complete, no markdown | `online_retail.csv` (46 MB) |
| 5 | `Zakaria & Ahmed` | Fraud detection (brief says Finance t-test) | KMeans, decision tree | complete, well documented | `fraud_bank_sample.csv` (26 MB) |
| 6 | `hossam` | HR attrition | χ² independence | complete, minimal markdown | `WA_Fn-UseC_-HR-Employee-Attrition.csv` |
| 7 | `Alaa_Aya` | NYC taxi duration | ANOVA, Levene, random forest | no markdown; reads `/content/...` | `nyc_taxi_trip_duration.csv` (**93 MB**) |
| 8 | `HAMRAOUI_AJABBOUNE` | Social media | ANOVA, correlation | no markdown | 2 CSVs |
| 10 | `Ziyad_Abdennour` | Air quality | t-test, Levene, correlation | partly documented | `AirQuality.csv` |

Project 9 (Industry) has no folder. Team "6 ou 9" chose 6.

## 4. Weaknesses found

### 4.1 Duplication
- **`Regularisation_FR (1).ipynb` at the root is byte-identical** (same MD5) to
  `Projets_M108/Regularisation_FR (1).ipynb`. → *Proposed for deletion — needs your approval.*

### 4.2 Naming
- Browser-download suffixes: `(1)`, `(Réparé)` in 5 filenames.
- Spaces and `&` in names (`Zakaria & Ahmed/`, `projet_social media.ipynb`, `Binome Projets.xlsx`):
  they break unquoted shell commands and some tools.
- Inconsistent folder naming conventions (`hossam`, `HAMRAOUI_AJABBOUNE`, `Zakaria & Ahmed`).
- Typo: `Intérprétation_dibète.ipynb` (→ *Interprétation_diabète*).

### 4.3 Portability / reproducibility
- 4 notebooks read data from Google Colab paths (`/content/...`) → they fail when run locally,
  even though the CSV sits next to the notebook.
- No `requirements.txt`; notebooks need pandas, numpy, scipy, seaborn, matplotlib, scikit-learn,
  statsmodels, plotly, tensorflow.
- No `.gitignore` at the root (no protection against `.ipynb_checkpoints/`, `__pycache__/`, `.venv/`).
- `.idea/` IDE configuration is committed (personal settings, not project content).

### 4.4 Repository health
- Large binary data in Git history (≈ 210 MB of CSV). `nyc_taxi_trip_duration.csv` (93 MB) is close
  to GitHub's hard 100 MB file limit. A future, slightly larger upload will be **rejected**.
- No root documentation beyond two lines: no navigation, no index of projects, no conventions
  for students (where to put files, naming, how to open a PR).

### 4.5 Data quality (found while building the Level 4 exercises)
- `hafsa_khadija/Healthcare-Diabetes.csv`: **1 990 of 2 768 rows are exact duplicates** when the
  `Id` column is ignored (778 unique rows — it looks like the Pima dataset replicated).
  The team's t-test is therefore run on inflated n (t ≈ 28 instead of ≈ 15). Zeros also
  encode missing values in Glucose, BloodPressure, SkinThickness, Insulin, BMI.
- `Ziyad_Abdennour/AirQuality.csv`: `;` separator, `,` decimal, missing values coded `-200`
  (1 683 of 9 357 in `CO(GT)`), two empty trailing columns.
- `ayoub_yassine/online_retail.csv`: ≈ 2 % negative quantities (returns/cancellations).

### 4.6 Learning content
- **Statistics / probability**: strongly present in *applied* form (t-test, χ², ANOVA, z-test,
  Levene, correlation, IQR) through the projects and 3 lecture decks — but **no exercises,
  no from-scratch implementations, no solutions** to practise the underlying concepts.
- **Vectors, matrices, linear algebra**: **absent** (only implicit inside scikit-learn/Keras).
- **Python fundamentals & problem solving / algorithms**: **absent**.
- **Machine learning foundations**: only applied (random forest, logistic regression,
  decision tree, Keras regularisation); no maths behind them.

## 5. Recommendations

| Priority | Recommendation | Risk | Decision |
|---|---|---|---|
| High | Keep `Projets_M104/` and `Projets_M108/` **at their current paths** — students open PRs from forks against them; moving them would cause conflicts in every open fork. | — | ✅ applied (not moved) |
| High | Add index READMEs to `Projets_M104/` and `Projets_M108/` that map each project to its statistical method and to the matching learning section. | none | ✅ applied |
| High | Add new learning sections (`Python/`, `Mathematics/`) with lessons, progressive exercises and **separate** solutions. | none | ✅ applied |
| High | Add `README.md`, `ROADMAP.md`, `PROGRESS.md`, `PROBLEM_TRACKER.md`, `requirements.txt`, `.gitignore`. | none | ✅ applied |
| High | Add automated checks for all solution code (`tests/`). | none | ✅ applied |
| Medium | Delete the duplicate root `Regularisation_FR (1).ipynb`. | low (exact copy) | ⏸ **awaiting approval** |
| Medium | Rename files with `(1)`, `(Réparé)`, spaces, `&`, typos. | breaks students' forks / links | ⏸ **awaiting approval** |
| Medium | Replace `/content/...` paths by relative paths in the 4 notebooks. | edits students' work | ⏸ **awaiting approval** |
| Medium | Untrack `.idea/` (`git rm --cached`). | deletes from repo | ⏸ **awaiting approval** |
| Low | Move datasets > 20 MB to Git LFS or to an external link (Kaggle) + download script. | history rewrite if done fully | ⏸ discuss |
| Low | Ask team 3 for its notebook; ask team 5 to confirm its project subject. | — | for the trainer |

## 6. Architecture decision

The suggested target layout was adapted to the real content:

| Suggested | Decision | Why |
|---|---|---|
| move projects into `Data_Science/Projects`, `Machine_Learning/Projects` | **kept** `Projets_M104/`, `Projets_M108/` in place, added index READMEs | students' forks and open PRs target these paths |
| `Vectors/{Concepts,Examples,Exercises,Problem_Solving}` | `CONCEPTS.md` + `Exercises/` + `Solutions/` | one lesson file is easier to maintain than 4 near-empty folders; examples live in the lesson, problem-solving in the levelled exercises; solutions kept **separate** |
| separate `Eigenvalues_Eigenvectors/` | inside `Matrices/` (lesson §9, M07, M09) | depends directly on determinants and systems |
| `Python/{Fundamentals,Data_Structures,Functions,OOP}` | `Python/Problem_Solving/` (P01–P06 cover hash maps, stacks, deques, recursion/DP, OOP) | avoid empty folders; add sub-folders when content grows |
| `Data_Science/`, `Machine_Learning/`, `Resources/` | not created | they would be empty; the M104/M108 folders and the L4 exercises fill that role today |

## 7. Changes applied after the audit (Phase 3 → 8)

See the bottom of [`PROGRESS.md`](PROGRESS.md#change-log) for the change log.
No existing file was moved, renamed, modified or deleted.
