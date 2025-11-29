import numpy as np
import random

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
# 2-opt swap
# ---------------------------
def two_opt_swap(route, i, j):
    new_route = route[:]
    new_route[i:j] = reversed(new_route[i:j])
    return new_route

# ---------------------------
# Tabu Search Algorithm
# ---------------------------
def tabu_search(matrix, iterations=5000, tabu_size=50):
    n = matrix.shape[0]
    
    # Initial random solution
    current_route = list(range(n))
    random.shuffle(current_route)
    current_distance = route_distance(current_route, matrix)
    
    best_route = current_route[:]
    best_distance = current_distance
    
    history = [best_distance]
    tabu_list = []
    
    for _ in range(iterations):
        neighborhood = []
        # Generate neighbors (2-opt swaps)
        for i in range(1, n-2):
            for j in range(i+1, n-1):
                neighbor = two_opt_swap(current_route, i, j)
                move = (i, j)  # store the move
                distance = route_distance(neighbor, matrix)
                neighborhood.append((neighbor, distance, move))
        
        # Sort neighbors by distance
        neighborhood.sort(key=lambda x: x[1])
        
        # Pick best non-tabu neighbor (or if improves best)
        for neighbor, distance, move in neighborhood:
            if move not in tabu_list or distance < best_distance:
                current_route = neighbor
                current_distance = distance
                tabu_list.append(move)
                if len(tabu_list) > tabu_size:
                    tabu_list.pop(0)  # remove oldest
                break
        
        # Update global best
        if current_distance < best_distance:
            best_route = current_route[:]
            best_distance = current_distance
        
        history.append(best_distance)
    
    return best_route, best_distance, history
from RandomReserch import load_cities, create_distance_matrix, display_route, visualize_route, visualize_evolution

if __name__ == "__main__":

    print("="*60)
    print("ALGORITHM 5: TABU SEARCH")
    print("Traveling Salesman Problem - Algeria")
    print("="*60)

    # Load cities
    df = load_cities("algeria_20_cities_xy.csv")

    # Distance matrix
    matrix = create_distance_matrix(df)

    # Run Tabu Search
    best_route, best_distance, history = tabu_search(matrix)

    # Display result
    display_route(best_route, df, best_distance,
                  "Tabu Search - Best Route")

    visualize_route(best_route, df, best_distance,
                    "Tabu Search - Route")

    visualize_evolution(history,
                        "Tabu Search - Evolution")

    print("\nFinal distance:", round(best_distance, 2), "km")
    print("Improvement vs first:", round(history[0] - best_distance, 2), "km")