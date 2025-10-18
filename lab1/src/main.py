from matplotlib import pyplot as plt
import numpy as np
import simulation as sim
import solver as slv


POPULATION_SIZE = 500
GENES_IN_CHROMOSOME = 400
CROSSOVER_PROBABILITY = 0.9
MUTATION_PROBABILITY = 1 / 200
MAX_ITERATIONS = 500000


def generate_random_individuals(amount: int, genes: int) -> list[slv.Individual]:
    individuals = []
    for _i in range(amount):
        chromosome = []
        for _j in range(genes):
            chromosome.append(np.random.randint(2))
        individuals.append(slv.Individual(np.array(chromosome)))
    return individuals


if __name__ == "__main__":
    individuals = generate_random_individuals(POPULATION_SIZE, GENES_IN_CHROMOSOME)
    starting_population = slv.Population(individuals)
    solver = slv.Solver(starting_population,
                        CROSSOVER_PROBABILITY,
                        MUTATION_PROBABILITY,
                        MAX_ITERATIONS,
                        sim.calc_target)

    best_individual = solver.solve()
    best_path = sim.calc_path(best_individual.chromosome)

    print(best_individual.score)
    plt.plot(best_path[0], best_path[1])
    plt.show()
