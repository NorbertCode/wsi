import math
from data_types import Parameters, Function


class GradientDescent:
    def __init__(self, function: Function):
        self._function = function

    def find_min(self, step: float, start_parameters: Parameters,
                 convergence_threshold: float) -> tuple[Parameters, int]:
        parameters = start_parameters
        iterations = 0

        prev_value = math.inf
        curr_value = self._function.get_value(start_parameters)

        while abs(curr_value - prev_value) >= convergence_threshold:
            gradient_step = self._function.get_gradient_value(parameters).multiply(step)
            parameters = parameters.subtract(gradient_step)

            prev_value = curr_value
            curr_value = self._function.get_value(parameters)

            iterations += 1

        return (parameters, iterations)
