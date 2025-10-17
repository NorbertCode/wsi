import numpy as np
from collections.abc import Callable


class Individual:
    def __init__(self, chromosome: list[int]):
        self._chromosome = chromosome
        self._score = None

    @property
    def chromosome(self) -> list[int]:
        return self._chromosome

    @property
    def score(self) -> float:
        if self._score is None:
            raise TypeError
        return self._score

    def calculate_score(self, fitness_function: Callable):
        self._score = fitness_function(self._chromosome)


class Population:
    def __init__(self, individuals: list[Individual]):
        self._individuals = individuals
        self._size = len(individuals)

    @property
    def individuals(self) -> list[Individual]:
        return self._individuals

    @property
    def size(self) -> int:
        return self._size

    def get_scores(self):
        return [individual.score for individual in self._individuals]

    def calculate_scores(self, fitness_function: Callable):
        for individual in self.individuals:
            individual.calculate_score(fitness_function)


class Solver:
    def __init__(self, starting_population: Population,
                 mutation_probability: float, crossover_probability: float,
                 max_iterations: int, fitness_function: Callable):
        self._populations = [starting_population]
        self._mutation_probability = mutation_probability
        self._crossover_probability = crossover_probability
        self._max_iterations = max_iterations
        self._fitness_function = fitness_function

    def solve(self):
        self._populations[0].calculate_scores()
        best_individual = self._find_best_individual(self._populations[0])

        for iteration in range(self._max_iterations):
            reproduced_population = self._reproduce(self._populations[iteration])
            crossover_population = self._crossover(reproduced_population)
            mutated_population = self._mutate(crossover_population)

            mutated_population.calculate_scores(self._fitness_function)
            new_best_individual = self._find_best_individual(mutated_population)

            if new_best_individual.score > best_individual.score:
                best_individual = new_best_individual

            self._populations.append(mutated_population)

    def _find_best_individual(self, population: Population) -> Individual:
        return max(population.individuals, key=lambda individual: individual.score)

    def _reproduce(self, population: Population) -> Population:
        scores = np.array(population.get_scores())
        scores_sum = np.sum(scores)
        probabilities = scores / scores_sum

        reproduced_individuals = np.random.choice(population.individuals,
                                                  population.size, p=probabilities)

        return Population(reproduced_individuals.tolist())

    def _crossover(self, population: Population) -> Population:
        pass

    def _mutate(self, population: Population) -> Population:
        pass
