# IA_103_Projets

Ce repository est dédié au dépôt, à l’organisation et au suivi des livrables réalisés dans le cadre des modules M104 et M108, liés aux domaines de la Data Analyse, de l’Intelligence Artificielle et du Traitement des Données.

It is also a **learning and practice environment** for the mathematics and Python behind
those modules: lessons, progressive exercises, separate runnable solutions, and progress
tracking.

---

## 🗺 Navigation

| I want to… | Go to |
|---|---|
| see the course projects (M104 statistics, M108 deep learning) | [Projets_M104](Projets_M104/README.md) · [Projets_M108](Projets_M108/README.md) |
| learn **vectors** | [Mathematics/Linear_Algebra/Vectors](Mathematics/Linear_Algebra/Vectors/README.md) |
| learn **matrices**, systems of equations, eigenvalues | [Mathematics/Linear_Algebra/Matrices](Mathematics/Linear_Algebra/Matrices/README.md) |
| learn **statistics & probability** | [Mathematics/Statistics_Probability](Mathematics/Statistics_Probability/README.md) |
| practise **Python & algorithms** | [Python](Python/README.md) |
| follow a study plan | [ROADMAP.md](ROADMAP.md) |
| track my progress | [PROGRESS.md](PROGRESS.md) · [PROBLEM_TRACKER.md](PROBLEM_TRACKER.md) |
| understand how the repo was organised | [AUDIT.md](AUDIT.md) |

## 📁 Structure

```
IA_103_Projets/
├── README.md  ROADMAP.md  PROGRESS.md  PROBLEM_TRACKER.md  AUDIT.md
├── requirements.txt
├── Projets_M104/            course projects: hypothesis testing (9 teams) + lecture decks
├── Projets_M108/            course material: deep learning (TP booklet, notebook)
├── Mathematics/
│   ├── Linear_Algebra/
│   │   ├── Vectors/         CONCEPTS.md · Exercises/ V01–V08 · Solutions/
│   │   └── Matrices/        CONCEPTS.md · Exercises/ M01–M09 · Solutions/
│   └── Statistics_Probability/  CONCEPTS.md · Exercises/ S01–S12 · Solutions/
├── Python/
│   └── Problem_Solving/     Exercises/ P01–P06 · Solutions/
└── tests/                   automatic checks of all solutions and Markdown links
```

## 🧭 How to use the learning sections

1. Pick a topic and read its **`CONCEPTS.md`**.
2. Open an exercise in **`Exercises/`**. Exercises are levelled:
   **L1** fundamentals · **L2** multi-step · **L3** combined reasoning · **L4** real-world data
   (the L4 exercises use the datasets of the M104 projects).
3. Use the hints one at a time (they are folded).
4. Write your own solution (e.g. in a `My_Solutions/` folder or a notebook).
5. Compare with the reference in **`Solutions/`** — each file explains the reasoning,
   complexity and edge cases, and runs its own checks:
   ```bash
   python Mathematics/Linear_Algebra/Vectors/Solutions/V01_L1_vector_arithmetic.py
   ```
6. Tick the exercise in [PROBLEM_TRACKER.md](PROBLEM_TRACKER.md).

## ⚙️ Setup

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest tests/ -q          # runs every reference solution + link check
```

The solutions need only **NumPy** and **Pandas** (SciPy is used for optional cross-checks).
