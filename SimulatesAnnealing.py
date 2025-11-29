import numpy as np
import random
import math


# ---------------------------
# Route distance
# ---------------------------
def route_distance(route, matrix):
    distance = 0
    n = len(route)
    for i in range(n):
        distance += matrix[route[i]][route[(i+1) % n]]
    return distance


# ---------------------------
# 2-opt neighbor generation
# ---------------------------
def two_opt_swap(route, i, j):
    new_route = route[:]
    new_route[i:j] = reversed(new_route[i:j])
    return new_route


# ---------------------------
# Simulated Annealing Algorithm
# ---------------------------
def simulated_annealing(matrix, initial_temp=1000, cooling_rate=0.995, iterations=5000):
    n = matrix.shape[0]
    
    # Initial random solution
    current_route = list(range(n))
    random.shuffle(current_route)
    current_distance = route_distance(current_route, matrix)

    best_route = current_route[:]
    best_distance = current_distance

    history = [current_distance]

    T = initial_temp  # Temperature

    for _ in range(iterations):
        # Generate neighbor
        i, j = sorted(random.sample(range(n), 2))
        new_route = two_opt_swap(current_route, i, j)
        new_distance = route_distance(new_route, matrix)

        # Accept if improvement
        if new_distance < current_distance:
            current_route = new_route
            current_distance = new_distance
        else:
            # Maybe accept worse solution
            prob = math.exp((current_distance - new_distance) / T)
            if random.random() < prob:
                current_route = new_route
                current_distance = new_distance

        # Update global best
        if current_distance < best_distance:
            best_route = current_route[:]
            best_distance = current_distance

        history.append(best_distance)

        # Cooling
        T *= cooling_rate
        if T < 1e-6:  # Stop when almost zero
            break

    return best_route, best_distance, history
from RandomReserch import load_cities, create_distance_matrix, display_route, visualize_route, visualize_evolution

if __name__ == "__main__":

    print("="*60)
    print("ALGORITHM 4: SIMULATED ANNEALING")
    print("Traveling Salesman Problem - Algeria")
    print("="*60)

    # Load cities
    df = load_cities("algeria_20_cities_xy.csv")

    # Distance matrix
    matrix = create_distance_matrix(df)

    # Run SA
    best_route, best_distance, history = simulated_annealing(matrix)

    # Display results
    display_route(best_route, df, best_distance,
                  "Simulated Annealing - Best Route")

    visualize_route(best_route, df, best_distance,
                    "Simulated Annealing - Route")

    visualize_evolution(history,
                        "Simulated Annealing - Evolution")

    print("\nFinal distance:", round(best_distance, 2), "km")
    print("Improvement vs first:", round(history[0] - best_distance, 2), "km")