import random
import math
from pathlib import Path
from matplotlib import pyplot as plt
from data_types import Parameters, Function
from gradient_descent import GradientDescent


CONVERGENCE_THRESHOLD = 10e-8

RAND_PARAM_MIN = -1
RAND_PARAM_MAX = 1

START_STEP = 0.001
END_STEP = 0.02
STEP_STEP = 0.001

TRIES = 1000


def ackley(parameters: Parameters) -> float:
    x = parameters.values[0]

    return -20 * math.exp(-0.2 * math.sqrt(x ** 2)) \
           - math.exp(math.cos(2 * math.pi * x)) \
           + 20 + math.e


def ackley_gradient(parameters: Parameters) -> Parameters:
    x = parameters.values[0]

    if math.isclose(x, 0):
        return Parameters([0.0])

    grad_x = 4 * math.exp(-0.2 * math.sqrt(x ** 2)) * (x / abs(x)) + \
             2 * math.pi * math.sin(2 * math.pi * x) * math.exp(math.cos(2 * math.pi * x))

    return Parameters([grad_x])


def ackley_2d(parameters: Parameters) -> float:
    x = parameters.values[0]
    y = parameters.values[1]

    return -20 * math.exp(-0.2 * math.sqrt(((x ** 2) + (y ** 2)) / 2)) \
           - math.exp((math.cos(2 * math.pi * x) + math.cos(2 * math.pi * y)) / 2) \
           + 20 + math.e


def ackley_gradient_2d(parameters: Parameters) -> Parameters:
    x = parameters.values[0]
    y = parameters.values[1]

    if math.isclose(x, 0) and math.isclose(y, 0):
        return Parameters([0.0, 0.0])

    r = math.sqrt(0.5 * ((x ** 2) + (y ** 2)))
    c = 0.5 * (math.cos(2 * math.pi * x) + math.cos(2 * math.pi * y))

    grad_x = 2 * math.exp(-0.2 * r) * (x / r) + \
             math.pi * math.exp(c) * math.sin(2 * math.pi * x)

    grad_y = 2 * math.exp(-0.2 * r) * (y / r) + \
             math.pi * math.exp(c) * math.sin(2 * math.pi * y)

    return Parameters([grad_x, grad_y])


def get_random_parameters(amount: int, min_val: float, max_val: float) -> Parameters:
    return Parameters([random.uniform(min_val, max_val) for _ in range(amount)])


def test_function(function: Function):
    gradient_descent = GradientDescent(function)

    values_per_step = []
    iterations_per_step = []
    steps = []

    step = START_STEP
    while step <= END_STEP:
        steps.append(step)

        params = []
        values = []
        iterations = []

        for _ in range(TRIES):
            start_parameters = get_random_parameters(function.parameter_amount, RAND_PARAM_MIN, RAND_PARAM_MAX)

            min_params, min_iterations = gradient_descent.find_min(step, start_parameters, CONVERGENCE_THRESHOLD)
            min_value = round(function.get_value(min_params), 2)

            params.append(min_params)
            values.append(min_value)
            iterations.append(min_iterations)

        values_per_step.append(values)
        iterations_per_step.append(iterations)
        step = round(step + STEP_STEP, 6)

    results_path = Path('./results/')
    results_path.mkdir(parents=True, exist_ok=True)

    plt.figure()
    plt.boxplot(values_per_step, labels=steps)
    plt.title(f'{function.function_name}')
    plt.xlabel('Step')
    plt.ylabel(f'Found minimum ({TRIES} tries)')
    plt.xticks(rotation=45, ha='right')
    plt.savefig(results_path / f'{function.function_name}_mins.png')

    plt.figure()
    plt.boxplot(iterations_per_step, labels=steps)
    plt.title(f'{function.function_name}')
    plt.xlabel('Step')
    plt.ylabel(f'Iterations ({TRIES} tries)')
    plt.xticks(rotation=45, ha='right')
    plt.savefig(results_path / f'{function.function_name}_iterations.png')


if __name__ == '__main__':
    ackley_function = Function('Ackley', ackley, ackley_gradient, 1)
    ackley_2d_function = Function('Ackley2D', ackley_2d, ackley_gradient_2d, 2)

    test_function(ackley_function)
    test_function(ackley_2d_function)
