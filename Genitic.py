import numpy as np
import random

# Distance of a full route
def route_distance(route, matrix):
    return sum(matrix[route[i]][route[(i+1) % len(route)]] for i in range(len(route)))

# Create initial random population
def create_population(pop_size, n_cities):
    population = []
    for _ in range(pop_size):
        route = list(range(n_cities))
        random.shuffle(route)
        population.append(route)
    return population

# Ordered Crossover (OX) - Good for TSP
def ordered_crossover(parent1, parent2):
    start, end = sorted(random.sample(range(len(parent1)), 2))
    child = [None] * len(parent1)

    child[start:end] = parent1[start:end]

    ptr = end
    for city in parent2:
        if city not in child:
            if ptr >= len(child):
                ptr = 0
            child[ptr] = city
            ptr += 1

    return child

# Mutation: swap 2 cities
def mutate(route, mutation_rate=0.05):
    if random.random() < mutation_rate:
        i, j = random.sample(range(len(route)), 2)
        route[i], route[j] = route[j], route[i]
    return route

# Tournament selection
def tournament_selection(population, matrix, k=3):
    competitors = random.sample(population, k)
    competitors.sort(key=lambda r: route_distance(r, matrix))
    return competitors[0]

# ------------------------------
# Genetic Algorithm main logic
# ------------------------------
def genetic_algorithm(matrix, pop_size=100, generations=300, mutation_rate=0.05):
    n_cities = matrix.shape[0]
    population = create_population(pop_size, n_cities)

    best_route = None
    best_distance = float("inf")
    history = []

    for _ in range(generations):
        new_population = []

        # Create offspring
        for _ in range(pop_size):
            parent1 = tournament_selection(population, matrix)
            parent2 = tournament_selection(population, matrix)
            child = ordered_crossover(parent1, parent2)
            child = mutate(child, mutation_rate)
            new_population.append(child)

        population = new_population

        # Track best of generation
        for route in population:
            distance = route_distance(route, matrix)
            if distance < best_distance:
                best_route = route[:]
                best_distance = distance

        history.append(best_distance)

    return best_route, best_distance, history

from RandomReserch import load_cities, create_distance_matrix, display_route, visualize_route, visualize_evolution

if __name__ == "__main__":

    print("="*60)
    print("ALGORITHM 6: GENETIC ALGORITHM")
    print("Traveling Salesman Problem - Algeria")
    print("="*60)

    df = load_cities("algeria_20_cities_xy.csv")
    matrix = create_distance_matrix(df)

    best_route, best_distance, history = genetic_algorithm(matrix)

    display_route(best_route, df, best_distance,
                  "Genetic Algorithm - Best Route")

    visualize_route(best_route, df, best_distance,
                    "Genetic Algorithm - Route")

    visualize_evolution(history,
                        "Genetic Algorithm - Evolution")

    print("\nBest Distance:", round(best_distance, 2), "km")
    print("Improvement:", round(history[0] - best_distance, 2), "km")