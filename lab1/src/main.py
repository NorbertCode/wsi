import simulation as sim
import solver as slv
import utility as util
import plotter as plot

GENES_IN_CHROMOSOME = 400

POPULATION_SIZE = 100
CROSSOVER_PROBABILITY = 0.8
MUTATION_PROBABILITY = 1 / 400
MAX_ITERATIONS = 50

EXPERIMENTS = 5

if __name__ == "__main__":
    plotter = plot.Plotter()

    for _ in range(EXPERIMENTS):
        individuals = util.generate_random_individuals(POPULATION_SIZE, GENES_IN_CHROMOSOME)
        starting_population = slv.Population(individuals)

        solver = slv.Solver(starting_population,
                            CROSSOVER_PROBABILITY,
                            MUTATION_PROBABILITY,
                            MAX_ITERATIONS,
                            sim.calc_target,
                            plotter.add_iteration_data)

        best_individual = solver.solve()
        best_path = sim.calc_path(best_individual.chromosome)

    plotter.plot_score_fill()
