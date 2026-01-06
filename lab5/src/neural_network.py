import numpy as np
from util import softmax
from typing import Callable
from errors import IncorrectInputLayerSizeError
from layers import InputLayer, Layer, DropoutLayer


class NeuralNetwork:
    def __init__(self, layers_sizes: list[int], optimizer: float,
                 cost_function: Callable[[np.ndarray, np.ndarray], np.ndarray],
                 cost_derivative: Callable[[np.ndarray, np.ndarray], np.ndarray],
                 activation_function: Callable[[np.ndarray], np.ndarray],
                 activation_derivative: Callable[[np.ndarray], np.ndarray],
                 dropout_rate: float = 0):
        """
        Layers are created based on layers_sizes. layers_sizes = [6, 5, 4, 3]
        will results in input layer of size 6, 2 hidden layers (with sizes
        5 and 4 respectively) and 1 output layer of size 3
        """
        self._input_layer = InputLayer(layers_sizes[0])
        self._layers = []

        self._optimizer = optimizer
        self._cost_function = cost_function
        self._cost_derivative = cost_derivative
        self._activation_derivative = activation_derivative

        current_source = self._input_layer

        for i in range(1, len(layers_sizes)):
            is_last = (i == len(layers_sizes) - 1)
            act_func = softmax if is_last else activation_function

            layer = Layer(
                layers_sizes[i],
                current_source,
                act_func
            )
            self._layers.append(layer)
            current_source = layer

            if not is_last and dropout_rate > 0:
                dropout = DropoutLayer(dropout_rate)
                dropout.previous_layer = layer
                dropout.values = np.zeros_like(layer.values)
                self._layers.append(dropout)
                current_source = dropout


    def predict(self, input_layer_values: np.ndarray, training: bool = False) -> np.ndarray:
        if len(input_layer_values) != len(self._input_layer.values):
            raise IncorrectInputLayerSizeError(len(input_layer_values), len(self._input_layer.values))

        self._input_layer.set_values(input_layer_values)

        for layer in self._layers:
            if hasattr(layer, 'forward'):
                layer.forward(layer.previous_layer.values, training=training)
            else:
                layer.recalculate_values()

        return self._layers[-1].values

    def train(self, input_layer_values: np.ndarray, correct_values: np.ndarray):
        self.predict(input_layer_values, training=True)
        prediction = self._layers[-1]

        # Back propagation
        delta = self._cost_derivative(prediction.values, correct_values)
        if self._cost_derivative.__name__ != 'cross_entropy_derivative':
            delta *= self._activation_derivative(prediction.preactivation_values)

        delta_weights = [None] * len(self._layers)
        delta_biases = [None] * len(self._layers)
        delta_vector = [None] * len(self._layers)
        delta_vector[len(self._layers) - 1] = delta

        for i in reversed(range(len(self._layers))):
            curr_layer = self._layers[i]

            if hasattr(curr_layer, 'backward') and not hasattr(curr_layer, 'weights'):
                delta_vector[i - 1] = curr_layer.backward(delta_vector[i])
                continue

            delta_weights[i] = delta_vector[i] @ curr_layer.previous_layer.values.T
            delta_biases[i] = delta_vector[i]

            if i > 0:
                delta_vector[i - 1] = (curr_layer.weights.T @ delta_vector[i])
                if hasattr(curr_layer.previous_layer, 'preactivation_values'):
                    delta_vector[i - 1] *= self._activation_derivative(curr_layer.previous_layer.preactivation_values)

        for i in range(len(self._layers)):
            if delta_weights[i] is not None:
                new_w, new_b = self._optimizer.update(
                    i,
                    self._layers[i].weights,
                    self._layers[i].biases,
                    delta_weights[i],
                    delta_biases[i]
                )
                self._layers[i].set_weights(new_w)
                self._layers[i].set_biases(new_b)