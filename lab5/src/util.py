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
