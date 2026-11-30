# M104 — Hypothesis Testing & Data Visualisation Projects

[← Home](../README.md) · Learning section: [Statistics & Probability](../Mathematics/Statistics_Probability/README.md)

**Brief:** [`M104_IA.pdf`](M104_IA.pdf) (10 projects + standard pipeline) ·
**Teams:** [`Binome Projets.xlsx`](Binome%20Projets.xlsx)

**Lecture decks:** [hypothesis tests](hypothese_test.pptx) · [normality tests](Tests_Normalite.pptx) ·
[ANOVA](ANOVA_test.pptx)

## Standard pipeline (from the brief)
1. Business understanding → 2. Hypotheses (H₀, H₁) → 3. Data preparation → 4. EDA →
5. Choice of test → 6. Execution → 7. Interpretation (p-value) → 8. Dashboard → 9. Conclusion

## Projects

| # | Topic | Folder | Main test (brief) | Delivered files | Practise the method |
|---|---|---|---|---|---|
| 1 | Marketing — A/B testing | [`imad_hamza/`](imad_hamza/) | proportion test | notebook, report, slides, data | [S08](../Mathematics/Statistics_Probability/Exercises/S08_L3_hypothesis_testing.md) (challenge), [S05](../Mathematics/Statistics_Probability/Exercises/S05_L2_bayes_theorem.md) |
| 2 | Health — Diabetes | [`hafsa_khadija/`](hafsa_khadija/) | t-test | 2 notebooks, slides, data | [S11](../Mathematics/Statistics_Probability/Exercises/S11_L4_diabetes_glucose_t_test.md), [M09](../Mathematics/Linear_Algebra/Matrices/Exercises/M09_L4_pca_from_scratch.md) |
| 3 | Education | [`ismail_yasser_anass/`](ismail_yasser_anass/) | ANOVA | data only (no notebook yet) | [S08](../Mathematics/Statistics_Probability/Exercises/S08_L3_hypothesis_testing.md) |
| 4 | E-commerce | [`ayoub_yassine/`](ayoub_yassine/) | χ² | notebook, slides, data | [S12](../Mathematics/Statistics_Probability/Exercises/S12_L4_chi_square_hr_attrition.md), [S03](../Mathematics/Statistics_Probability/Exercises/S03_L2_quartiles_percentiles_outliers.md) |
| 5 | Finance (brief) → fraud detection (delivered) | [`Zakaria & Ahmed/`](Zakaria%20%26%20Ahmed/) | t-test | notebook, data | [V03](../Mathematics/Linear_Algebra/Vectors/Exercises/V03_L2_distances_nearest_neighbour.md) (distances, k-means idea) |
| 6 | HR — Attrition | [`hossam/`](hossam/) | χ² | notebook, slides, data | [S12](../Mathematics/Statistics_Probability/Exercises/S12_L4_chi_square_hr_attrition.md), [S10](../Mathematics/Statistics_Probability/Exercises/S10_L4_simple_linear_regression.md), [M08](../Mathematics/Linear_Algebra/Matrices/Exercises/M08_L4_linear_regression_normal_equations.md) |
| 7 | Transport — NYC taxi | [`Alaa_Aya/`](Alaa_Aya/) | ANOVA | notebook, data (93 MB) | [S07](../Mathematics/Statistics_Probability/Exercises/S07_L3_sampling_clt_confidence_intervals.md) |
| 8 | Social media | [`HAMRAOUI_AJABBOUNE/`](HAMRAOUI_AJABBOUNE/) | ANOVA | notebook, data | [S09](../Mathematics/Statistics_Probability/Exercises/S09_L3_covariance_correlation.md) |
| 9 | Industry — quality | — | χ² | not taken | — |
| 10 | Environment — air quality | [`Ziyad_Abdennour/`](Ziyad_Abdennour/) | t-test | notebook, data | [P03](../Python/Problem_Solving/Exercises/P03_L2_sliding_window.md), [S08](../Mathematics/Statistics_Probability/Exercises/S08_L3_hypothesis_testing.md) |

## Running the notebooks locally
Some notebooks were written in Google Colab and read their data from `/content/...`.
To run them locally, open the notebook from its own folder and replace the path by the file
name (e.g. `pd.read_csv("nyc_taxi_trip_duration.csv")`). See [AUDIT.md](../AUDIT.md) §4.3.

Install the dependencies with `pip install -r requirements.txt` (repository root).

## Known data-quality points (found while building the exercises)
- `hafsa_khadija/Healthcare-Diabetes.csv`: **1 990 of 2 768 rows are duplicates** once `Id` is
  ignored (778 unique rows), and zeros encode missing values in 5 columns — see
  [S11](../Mathematics/Statistics_Probability/Exercises/S11_L4_diabetes_glucose_t_test.md).
- `Ziyad_Abdennour/AirQuality.csv`: separator `;`, decimal `,`, missing values coded `-200`.
- `ayoub_yassine/online_retail.csv`: ≈ 2 % negative quantities (returns).

## Submitting work (students)
Put your files in **your team folder only**, use meaningful names without spaces or `(1)`
suffixes (e.g. `analyse_attrition.ipynb`), keep datasets under 50 MB, and open a pull request.
