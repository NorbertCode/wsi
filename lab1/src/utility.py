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
