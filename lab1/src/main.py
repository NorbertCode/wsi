import numpy as np
import simulation as sim
import solver as slv
import plotter as plot

GENES_IN_CHROMOSOME = 400

POPULATION_SIZE = 100
MAX_ITERATIONS = 100

DEFAULT_CROSSOVER_PROBABILITY = 0.8
START_CROSSOVER_PROBABILITY = 0.5
END_CROSSOVER_PROBABILITY = 0.9
CROSSOVER_STEP = 0.1

DEFAULT_MUTATION_PROBABILITY = 0.002
START_MUTATION_PROBABILITY = 0.002
END_MUTATION_PROBABILITY = 0.005
MUTATION_STEP = 0.001

EXPERIMENT_TRIES = 10


def generate_random_individuals(amount: int, genes: int) -> list[slv.Individual]:
    individuals = []
    for _i in range(amount):
        chromosome = []
        for _j in range(genes):
            chromosome.append(np.random.randint(2))
        individuals.append(slv.Individual(np.array(chromosome)))
    return individuals


def run_experiment(plotter: plot.Plotter, experiment_name: str,
                   crossover_probability: float, mutation_probability: float):
    """
    Run a single experiment multiple (defined by EXPERIMENT_TRIES) times

    Needs a reference to the plotter, the name of the experiment (for the plot)
    and hiperparameters
    """
    plotter.start_new_experiment(experiment_name)

    for _ in range(EXPERIMENT_TRIES):
        # Generate a new random population and run a solve
        individuals = generate_random_individuals(POPULATION_SIZE, GENES_IN_CHROMOSOME)
        starting_population = slv.Population(individuals)

        solver = slv.Solver(starting_population,
                            crossover_probability,
                            mutation_probability,
                            MAX_ITERATIONS,
                            sim.calc_target,
                            plotter.add_iteration_data)

        solver.solve()


if __name__ == "__main__":
    plotter = plot.Plotter()

    crossover_probability = START_CROSSOVER_PROBABILITY
    mutation_probability = DEFAULT_MUTATION_PROBABILITY

    additional_info = f"Mut.: 0.{round(mutation_probability * 10000)}%"

    # Crossover experiments
    while crossover_probability <= END_CROSSOVER_PROBABILITY:
        name = f"Cross.: {round(crossover_probability * 100)}%"
        run_experiment(plotter, name, crossover_probability, mutation_probability)
        plotter.plot_score_fill(additional_info)

        crossover_probability += CROSSOVER_STEP

    plotter.plot_experiment_boxplot("Crossover", additional_info)
    plotter.clear_experiments()

    crossover_probability = DEFAULT_CROSSOVER_PROBABILITY
    mutation_probability = START_MUTATION_PROBABILITY

    additional_info = f"Cross.: {round(crossover_probability * 100)}%"

    # Mutation experiments
    while mutation_probability <= END_MUTATION_PROBABILITY:
        name = f"Mut.: 0.{round(mutation_probability * 10000)}%"
        run_experiment(plotter, name, crossover_probability, mutation_probability)
        plotter.plot_score_fill(additional_info)

        mutation_probability += MUTATION_STEP

    plotter.plot_experiment_boxplot("Mutation", additional_info)
