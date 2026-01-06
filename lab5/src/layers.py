from typing import Callable, Union
import numpy as np


class InputLayer:
    def __init__(self, size: int):
        self._values = np.zeros((size, 1))

    @property
    def values(self) -> np.ndarray | None:
        return self._values

    def set_values(self, values: np.ndarray):
        self._values = values.reshape(-1, 1)


class Layer:
    def __init__(self, size: int, previous_layer: Union['Layer', InputLayer],
                 activation_function: Callable[[np.ndarray], np.ndarray]):
        self._size = size
        self._preactivation_values = np.zeros((size, 1))
        self._postactivation_values = np.zeros((size, 1))
        self._biases = np.random.randn(size, 1)
        self._weights = np.random.randn(size, len(previous_layer.values))

        self._previous_layer = previous_layer

        self._activation_function = activation_function

        if previous_layer is not None:
            self.recalculate_values()

    @property
    def preactivation_values(self) -> np.ndarray:
        return self._preactivation_values

    @property
    def values(self) -> np.ndarray:
        return self._postactivation_values

    @property
    def biases(self) -> np.ndarray:
        return self._biases

    @property
    def weights(self) -> np.ndarray:
        return self._weights

    @property
    def previous_layer(self) -> Union['Layer', InputLayer]:
        return self._previous_layer

    def recalculate_values(self):
        self._preactivation_values = (self._weights @ self._previous_layer.values) + self._biases
        self._postactivation_values = self._activation_function(self._preactivation_values)

    def set_biases(self, biases: np.ndarray):
        self._biases = biases

    def set_weights(self, weights: np.ndarray):
        self._weights = weights

    def set_previous_layer(self, previous_layer: Union['Layer', InputLayer]):
        self._previous_layer = previous_layer

    def __repr__(self):
        return f'{self._size}\n{repr(self._previous_layer)}'


class DropoutLayer:
    def __init__(self, probability):
        self.p = probability
        self.mask = None
        self.values = None
        self.previous_layer = None

    def forward(self, x, training=True):
        if training and self.p > 0:
            self.mask = (np.random.rand(*x.shape) > self.p) / (1.0 - self.p)
            self.values = x * self.mask
        else:
            self.mask = np.ones_like(x)
            self.values = x
        return self.values

    def backward(self, grad_output):
        return grad_output * self.mask
