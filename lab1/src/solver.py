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

    def calculate_scores(self, fitness_function: Callable):
        for individual in self.individuals:
            individual.calculate_score(fitness_function)


class Solver:
    def __init__(self, starting_population: Population,
                 mutation_probability: float, crossover_probability: float,
                 max_iterations: int, fitness_function: Callable):
        self.populations = [starting_population]
        self.mutation_probability = mutation_probability
        self.crossover_probability = crossover_probability
        self.max_iterations = max_iterations
        self.fitness_function = fitness_function

    def solve(self):
        self.populations[0].calculate_scores()
        best_individual = self.find_best_individual(self.populations[0])

    def find_best_individual(self, population: Population) -> Individual:
        return max(population.individuals, key=lambda individual: individual.score)
