import random


def genetic_algorithm(population, fitness, generations, mutation_rate=0.1):
    # Individuals are bit strings such as "01101", fitness must be positive
    for _ in range(generations):
        weights = [fitness(individual) for individual in population]
        children = []
        for _ in range(len(population)):
            # Fitness proportionate selection of the parents
            mother, father = random.choices(population, weights, k=2)
            cut = random.randrange(1, len(mother))
            child = mother[:cut] + father[cut:]  # one-point crossover
            if random.random() < mutation_rate:
                i = random.randrange(len(child))
                flipped = "1" if child[i] == "0" else "0"
                child = child[:i] + flipped + child[i + 1:]  # flip a bit
            children.append(child)
        population = children
    return max(population, key=fitness)
