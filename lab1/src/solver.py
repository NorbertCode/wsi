import numpy as np
from copy import copy
from collections.abc import Callable


class Individual:
    def __init__(self, chromosome: np.ndarray):
        self._chromosome = chromosome
        self._score = None

    @property
    def chromosome(self) -> np.ndarray:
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

    def get_scores(self) -> np.ndarray:
        return np.array([individual.score for individual in self._individuals])

    def calculate_scores(self, fitness_function: Callable):
        for individual in self.individuals:
            individual.calculate_score(fitness_function)


class Solver:
    def __init__(self, starting_population: Population,
                 crossover_probability: float, mutation_probability: float,
                 max_iterations: int, fitness_function: Callable,
                 iteration_data_function: Callable):
        self._population = starting_population
        self._crossover_probability = crossover_probability
        self._mutation_probability = mutation_probability
        self._max_iterations = max_iterations
        self._fitness_function = fitness_function
        self._iteration_data_function = iteration_data_function

    def solve(self) -> Individual:
        self._population.calculate_scores(self._fitness_function)
        best_individual = self._find_best_individual(self._population)

        for iteration in range(self._max_iterations):
            reproduced_population = self._reproduce(self._population)
            crossover_population = self._crossover(reproduced_population)
            mutated_population = self._mutate(crossover_population)

            mutated_population.calculate_scores(self._fitness_function)
            new_best_individual = self._find_best_individual(mutated_population)

            if new_best_individual.score > best_individual.score:
                best_individual = copy(new_best_individual)

            self._population = mutated_population

            self._iteration_data_function(iteration, best_individual.score)

        return best_individual

    def _find_best_individual(self, population: Population) -> Individual:
        return max(population.individuals, key=lambda individual: individual.score)

    def _reproduce(self, population: Population) -> Population:
        scores = population.get_scores()
        min_score = np.min(scores)
        shifted = scores - min_score
        total = np.sum(shifted)
        probabilities = shifted / total

        reproduced_individuals = np.random.choice(population.individuals,
                                                  population.size, p=probabilities)

        return Population(reproduced_individuals)

    def _crossover(self, population: Population) -> Population:
        crossover_individuals = []
        np.random.shuffle(population.individuals)

        # If size of population is odd just add the last individual
        if population.size % 2 != 0:
            crossover_individuals.append(population.individuals[-1])

        for i in range(0, population.size - 1, 2):  # -1 to avoid errors when odd
            # Don't crossover if the random number >= crossover probability
            if np.random.random() >= self._crossover_probability:
                crossover_individuals.append(population.individuals[i])
                crossover_individuals.append(population.individuals[i + 1])
                continue

            parent_chromosomes = (
                population.individuals[i].chromosome,
                population.individuals[i + 1].chromosome
            )

            slice_idx = np.random.randint(0, len(parent_chromosomes[0]))
            child_chromosomes = (
                np.concatenate((parent_chromosomes[0][:slice_idx],
                                parent_chromosomes[1][slice_idx:])),
                np.concatenate((parent_chromosomes[1][:slice_idx],
                                parent_chromosomes[0][slice_idx:]))
            )

            crossover_individuals.append(Individual(child_chromosomes[0]))
            crossover_individuals.append(Individual(child_chromosomes[1]))

        return Population(crossover_individuals)

    def _mutate(self, population: Population) -> Population:
        individuals = population.individuals

        for individual in individuals:
            for index in range(len(individual.chromosome)):
                if np.random.random() < self._mutation_probability:
                    individual.chromosome[index] = 1 if individual.chromosome[index] == 0 else 0

        return Population(individuals)

    def get_parameters(self):
        return {
            "population_size": len(self._population.individuals),
            "max_iterations": self._max_iterations,
            "crossover_probability": self._crossover_probability,
            "mutation_probability": self._mutation_probability
        }
