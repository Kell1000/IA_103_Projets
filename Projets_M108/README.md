# M108 — Deep Learning (Appréhender l'apprentissage profond)

[← Home](../README.md) · Maths behind it: [Matrices](../Mathematics/Linear_Algebra/Matrices/README.md)

| File | Content |
|---|---|
| [`Travaux pratiques M108 - nouveau progr.pdf`](Travaux%20pratiques%20M108%20-%20nouveau%20progr.pdf) | Official TP booklet: neural networks (MLP), regularisation, CNN, RNN/LSTM/GRU |
| [`Résumé théorique M108 - nouveau progr.pptx`](R%C3%A9sum%C3%A9%20th%C3%A9orique%20M108%20-%20nouveau%20progr.pptx) | Theory summary |
| [`Regularisation_FR (1).ipynb`](Regularisation_FR%20%281%29.ipynb) | TP *Activité 2*: L1 / L2 / Dropout regularisation with Keras (make_moons) + "To Do" |

Requires TensorFlow (`pip install tensorflow`) — see the root [`requirements.txt`](../requirements.txt).

## Mathematical prerequisites in this repository

| Deep-learning idea | Where to practise it |
|---|---|
| a dense layer computes `W @ x + b` | [M02 — matrix multiplication](../Mathematics/Linear_Algebra/Matrices/Exercises/M02_L1_matrix_multiplication.md) |
| a neuron's pre-activation is a dot product | [V02 — dot product](../Mathematics/Linear_Algebra/Vectors/Exercises/V02_L1_dot_product_and_norms.md) |
| L2 regularisation = ridge penalty λ‖w‖² | [M08 — ridge challenge](../Mathematics/Linear_Algebra/Matrices/Exercises/M08_L4_linear_regression_normal_equations.md) |
| L1 vs L2 norms of the weights | [V02 — norms](../Mathematics/Linear_Algebra/Vectors/Exercises/V02_L1_dot_product_and_norms.md) |
| train/test split, overfitting | [S07 — sampling](../Mathematics/Statistics_Probability/Exercises/S07_L3_sampling_clt_confidence_intervals.md) |
