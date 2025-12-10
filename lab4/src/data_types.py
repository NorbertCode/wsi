from collections.abc import Callable


class Parameters:
    def __init__(self, values: list[float]):
        self._values = values

    @property
    def values(self) -> list[float]:
        return self._values

    def get_amount(self) -> int:
        return len(self._values)

    def subtract(self, other: 'Parameters') -> 'Parameters':
        return Parameters([
            self._values[i] - other.values[i]
            for i in range(self.get_amount())
        ])

    def multiply(self, multiplier: float) -> 'Parameters':
        return Parameters([
            value * multiplier
            for value in self._values
        ])

    def __str__(self):
        return f'({", ".join(str(round(value, 2)) for value in self._values)})'


class Function:
    def __init__(self, name: str, function: Callable, gradient: Callable, parameter_amount: int):
        self._name = name
        self._function = function
        self._gradient = gradient
        self._parameter_amount = parameter_amount

    @property
    def function_name(self) -> str:
        return self._name

    @property
    def parameter_amount(self) -> int:
        return self._parameter_amount

    def get_value(self, parameters: Parameters) -> float:
        if parameters.get_amount() != self._parameter_amount:
            raise ValueError("Invalid parameter amount")

        return self._function(parameters)

    def get_gradient_value(self, parameters: Parameters) -> Parameters:
        if parameters.get_amount() != self._parameter_amount:
            raise ValueError("Invalid parameter amount")

        return self._gradient(parameters)
