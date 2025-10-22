from matplotlib import pyplot as plt
from dataclasses import dataclass
import numpy as np


@dataclass
class IterationData:
    scores: list[float]  # One score for each experiment


class Plotter:
    def __init__(self):
        self._iterations: list[IterationData] = []

    def add_iteration_data(self, iteration_number: int, score: float):
        if iteration_number >= len(self._iterations):
            self._iterations.append(IterationData([]))

        self._iterations[iteration_number].scores.append(score)

        self.log_iteration(iteration_number, score)

    def clear_experiments(self):
        self._iterations.clear()

    def plot_score_fill(self):
        x_values = list(range(len(self._iterations)))

        min_y_values = [min(i.scores) for i in self._iterations]
        max_y_values = [max(i.scores) for i in self._iterations]

        index_of_best = np.argmax(self._iterations[-1].scores)
        best_y_values = [i.scores[index_of_best] for i in self._iterations]

        plt.plot(x_values, best_y_values)
        plt.fill_between(x_values, min_y_values, max_y_values, alpha=0.3)
        plt.show()

    @staticmethod
    def log_iteration(iteration_number, score):
        print(f"{iteration_number}, {score}")
