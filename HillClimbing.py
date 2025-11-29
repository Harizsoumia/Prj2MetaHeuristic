import numpy as np
import random

# ---------------------------
# Distance of a route
# ---------------------------
def route_distance(route, matrix):
    distance = 0
    n = len(route)
    for i in range(n):
        distance += matrix[route[i]][route[(i+1) % n]]
    return distance


# ---------------------------
# 2-OPT Swap to generate neighbor
# ---------------------------
def two_opt_swap(route, i, j):
    new_route = route[:]
    new_route[i:j] = reversed(new_route[i:j])
    return new_route


# ---------------------------
# Hill Climbing Algorithm
# ---------------------------
def hill_climbing(matrix):
    n = matrix.shape[0]
    
    # Start with a random route
    current_route = list(range(n))
    random.shuffle(current_route)
    current_distance = route_distance(current_route, matrix)
    
    history = [current_distance]
    improved = True
    
    while improved:
        improved = False
        best_route = current_route
        best_distance = current_distance
        
        for i in range(1, n-2):
            for j in range(i+1, n-1):
                new_route = two_opt_swap(current_route, i, j)
                new_distance = route_distance(new_route, matrix)
                
                if new_distance < best_distance:
                    best_route = new_route
                    best_distance = new_distance
                    improved = True
        
        # Update if improvement was found
        current_route = best_route
        current_distance = best_distance
        history.append(current_distance)
    
    return current_route, current_distance, history

from RandomReserch import load_cities, create_distance_matrix, display_route, visualize_route, visualize_evolution

if __name__ == "__main__":
    
    print("="*60)
    print("ALGORITHM 3: HILL CLIMBING (2-OPT)")
    print("Traveling Salesman Problem - Algeria")
    print("="*60)

    # Load data
    df = load_cities("algeria_20_cities_xy.csv")

    # Distance matrix
    matrix = create_distance_matrix(df)

    # Run Hill Climbing
    best_route, best_distance, history = hill_climbing(matrix)

    # Display best route
    display_route(best_route, df, best_distance, 
                  "Best Route - Hill Climbing")

    # Visualize result
    visualize_route(best_route, df, best_distance, 
                    "Hill Climbing - Best Route")

    # Improvement graph
    visualize_evolution(history, 
                        "Hill Climbing - Evolution of Distance")

    print("\nFinal distance:", round(best_distance, 2), "km")
    print("Improvement:", round(history[0] - best_distance, 2), "km")