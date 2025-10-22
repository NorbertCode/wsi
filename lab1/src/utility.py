from matplotlib import pyplot as plt
from pathlib import Path
import numpy as np
import solver as slv


def generate_random_individuals(amount: int, genes: int) -> list[slv.Individual]:
    individuals = []
    for _i in range(amount):
        chromosome = []
        for _j in range(genes):
            chromosome.append(np.random.randint(2))
        individuals.append(slv.Individual(np.array(chromosome)))
    return individuals


def save_results(index: int, population_size: int, max_iterations: int,
                 crossover_probability: float, mutation_probability: float,
                 best_individual: slv.Individual, best_path: tuple[list[float], list[float]]):
    results_text = "\n".join([
        f"Population: {population_size}",
        f"Iterations: {max_iterations}",
        f"Crossover probability: {crossover_probability}",
        f"Mutation probability: {mutation_probability}",
        f"Chromosome: {"".join(str(gene) for gene in best_individual.chromosome)}",
        f"Fitness score: {best_individual.score}",
    ])

    path = Path(f"results/{population_size}_{max_iterations}_{crossover_probability}_{mutation_probability}_{index}/")
    path.mkdir(exist_ok=True, parents=True)

    with Path.open(path / "results.txt", "w") as file:
        file.write(results_text)

    plt.plot(best_path[0], best_path[1])
    plt.savefig(path / "plot.png")
