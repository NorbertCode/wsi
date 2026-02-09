from matplotlib import pyplot as plt
from dataclasses import dataclass
from pathlib import Path
import numpy as np


@dataclass
class IterationData:
    scores: list[float]  # One score for each try in anexperiment


@dataclass
class Experiment:
    name: str
    iterations: list[IterationData]


class Plotter:
    def __init__(self):
        self._experiments: list[Experiment] = []

    def start_new_experiment(self, experiment_name: str):
        """
        Each experiment is a list of scores for a specific set of hiperparameters
        Here you start a new one, marking the change of hiperparameters
        """
        self._experiments.append(Experiment(experiment_name, []))

    def clear_experiments(self):
        self._experiments.clear()

    def add_iteration_data(self, iteration_number: int, score: float):
        if iteration_number >= len(self._experiments[-1].iterations):
            self._experiments[-1].iterations.append(IterationData([]))

        self._experiments[-1].iterations[iteration_number].scores.append(score)

        self.log_iteration(iteration_number, score)

    def plot_score_fill(self, additional_info: str):
        x_values = list(range(len(self._experiments[-1].iterations)))

        min_y_values = [min(i.scores) for i in self._experiments[-1].iterations]
        max_y_values = [max(i.scores) for i in self._experiments[-1].iterations]

        index_of_best = np.argmax(self._experiments[-1].iterations[-1].scores)
        best_y_values = [i.scores[index_of_best] for i in self._experiments[-1].iterations]

        plt.plot(x_values, best_y_values)
        plt.fill_between(x_values, min_y_values, max_y_values, alpha=0.3)

        plt.title(f"Score progression for {self._experiments[-1].name}, {additional_info}")
        plt.xlabel("Iteration")
        plt.ylabel("Score")

        experiment_name = f"{self._experiments[-1].name} {additional_info}"

        self.save_plot(experiment_name)
        self.save_score(experiment_name, self._experiments[-1].iterations[-1].scores)
        plt.close()

    def plot_experiment_boxplot(self, name: str, additional_info: str):
        end_values = [experiment.iterations[-1].scores for experiment in self._experiments]

        plt.boxplot(end_values, showfliers=False)

        plt.xticks(list(range(1, len(self._experiments) + 1)),
                   [experiment.name for experiment in self._experiments])
        plt.title(f"Boxplot for {name}, {additional_info}")
        plt.ylabel("Score")

        self.save_plot(f"{name} {additional_info}")
        plt.close()

    def save_plot(self, name: str):
        path = Path(f"results/{name}/")
        path.mkdir(exist_ok=True, parents=True)

        plt.savefig(path / "plot.png")

    def save_score(self, name: str, scores: list[int]):
        path = Path(f"results/{name}/")
        path.mkdir(exist_ok=True, parents=True)

        with Path.open(path / "score.txt", "w") as file:
            text = "\n".join([f"{str(score)}" for score in scores])
            file.write(text)

    @staticmethod
    def log_iteration(iteration_number, score):
        print(f"{iteration_number}, {score}")
