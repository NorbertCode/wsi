import simulation as sim
import solver as slv
import utility as util

GENES_IN_CHROMOSOME = 400

POPULATION_SIZE = 100
CROSSOVER_PROBABILITY = 0.8
MUTATION_PROBABILITY = 1 / 400
MAX_ITERATIONS = 100

if __name__ == "__main__":
    individuals = util.generate_random_individuals(POPULATION_SIZE, GENES_IN_CHROMOSOME)
    starting_population = slv.Population(individuals)
    solver = slv.Solver(starting_population,
                        CROSSOVER_PROBABILITY,
                        MUTATION_PROBABILITY,
                        MAX_ITERATIONS,
                        sim.calc_target)

    best_individual = solver.solve()
    best_path = sim.calc_path(best_individual.chromosome)

    util.save_results(0, POPULATION_SIZE, MAX_ITERATIONS,
                      CROSSOVER_PROBABILITY, MUTATION_PROBABILITY,
                      best_individual, best_path)
