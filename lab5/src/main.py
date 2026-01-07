from optimizers import Adam, SGD
from neural_network import NeuralNetwork
from data_loader import load_and_preprocess_data
from test_functions import run_experiment, plot_comparison, plot_confusion_matrix
import util


(X_train, y_train), (X_val, y_val), (X_test, y_test), n_classes = load_and_preprocess_data("../wsi5-25Z_dataset.csv")
class_names = [str(i) for i in range(n_classes)]

# --- SGD vs ADAM ---

# Base parameters (lr=0.01)
nn_sgd_def = NeuralNetwork(
    [11, 32, n_classes],
    SGD(learning_rate=0.01),
    util.cross_entropy,
    util.cross_entropy_derivative,
    util.sigmoid,
    util.sigmoid_derivative
)
hist_sgd_def = run_experiment("SGD Default (LR 0.01)", nn_sgd_def, (X_train, y_train), (X_val, y_val))

nn_adam_def = NeuralNetwork(
    [11, 32, n_classes],
    Adam(learning_rate=0.01),
    util.cross_entropy,
    util.cross_entropy_derivative,
    util.sigmoid,
    util.sigmoid_derivative
)
hist_adam_def = run_experiment("Adam Default (LR 0.01)", nn_adam_def, (X_train, y_train), (X_val, y_val))

# Optimized Adam parameters
nn_adam_opt = NeuralNetwork(
    [11, 32, n_classes],
    Adam(learning_rate=0.001),
    util.cross_entropy,
    util.cross_entropy_derivative,
    util.sigmoid,
    util.sigmoid_derivative
)
hist_adam_opt = run_experiment("Adam Optimized (LR 0.001)", nn_adam_opt, (X_train, y_train), (X_val, y_val))

results_to_compare1 = {
    "SGD Default": hist_sgd_def,
    "Adam Default": hist_adam_def,
    "Adam Optimized": hist_adam_opt
}

plot_comparison(results_to_compare1, 'sgd_adam_comparison')


# --- Regularization Analysis (L1, L2, and Dropout) ---

# Base Model - No regularization
nn_base = NeuralNetwork(
    [11, 32, n_classes],
    Adam(learning_rate=0.001, l1=0, l2=0),
    util.cross_entropy,
    util.cross_entropy_derivative,
    util.sigmoid,
    util.sigmoid_derivative
)
hist_base = run_experiment("Base Model (No Reg)", nn_base, (X_train, y_train), (X_val, y_val))

# L1 Regularization (Lasso)
nn_l1 = NeuralNetwork(
    [11, 32, n_classes],
    Adam(learning_rate=0.001, l1=0.01),
    util.cross_entropy,
    util.cross_entropy_derivative,
    util.sigmoid,
    util.sigmoid_derivative
)
hist_l1 = run_experiment("Model with L1", nn_l1, (X_train, y_train), (X_val, y_val))

# L2 Regularization (Ridge)
nn_l2 = NeuralNetwork(
    [11, 32, n_classes],
    Adam(learning_rate=0.001, l2=0.01),
    util.cross_entropy,
    util.cross_entropy_derivative,
    util.sigmoid,
    util.sigmoid_derivative
)
hist_l2 = run_experiment("Model with L2", nn_l2, (X_train, y_train), (X_val, y_val))

# Dropout Regularization
nn_dropout = NeuralNetwork(
    [11, 32, n_classes],
    Adam(learning_rate=0.001),
    util.cross_entropy,
    util.cross_entropy_derivative,
    util.sigmoid,
    util.sigmoid_derivative,
    dropout_rate=0.2
)
hist_dropout = run_experiment("Model with Dropout", nn_dropout, (X_train, y_train), (X_val, y_val))

results_to_compare2 = {
    "Base Model": hist_base,
    "Model L1": hist_l1,
    "Model L2": hist_l2,
    "Model Dropout": hist_dropout
}

plot_comparison(results_to_compare2, 'regularization_comparison')


# --- Combining everything ---
# Using Adam with a small L2 penalty and Dropout for best generalization
nn_final = NeuralNetwork(
    [11, 32, n_classes],
    Adam(learning_rate=0.001, l2=0.001),
    util.cross_entropy,
    util.cross_entropy_derivative,
    util.sigmoid,
    util.sigmoid_derivative,
    dropout_rate=0.2
)

hist_final = run_experiment("Final Optimized Model", nn_final, (X_train, y_train), (X_val, y_val))

plot_confusion_matrix(nn_final, X_test, y_test, class_names, 'optimized_model')
