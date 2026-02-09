import numpy as np


def sigmoid(array: np.ndarray) -> np.ndarray:
    """Activation function, clampes values between (0, 1)"""
    return 1 / (1 + np.exp(-array))


def sigmoid_derivative(array: np.ndarray) -> np.ndarray:
    return sigmoid(array) * (1 - sigmoid(array))


def square_error(predicted: np.ndarray, correct: np.ndarray) -> np.ndarray:
    """Example cost function"""
    return np.square(predicted - correct)


def square_error_derivative(predicted: np.ndarray, correct: np.ndarray) -> np.ndarray:
    return 2 * (predicted - correct)


def softmax(z: np.ndarray) -> np.ndarray:
    """Softmax activation for the output layer."""
    shift_z = z - np.max(z)
    exps = np.exp(shift_z)
    return exps / np.sum(exps)


def cross_entropy(predicted: np.ndarray, correct: np.ndarray) -> float:
    """Calculates the loss between predicted probabilities and one-hot labels."""
    predicted = np.clip(predicted, 1e-15, 1.0)
    return -np.sum(correct * np.log(predicted))


def cross_entropy_derivative(predicted: np.ndarray, correct: np.ndarray) -> np.ndarray:
    """
    Derivative of Softmax + Cross-Entropy.
    Mathematicallly, it simplifies to (P - Y).
    """
    return predicted - correct
