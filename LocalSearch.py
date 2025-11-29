import numpy as np
import random
from math import inf
from RandomReserch import load_cities, create_distance_matrix, display_route, visualize_route, visualize_evolution
# ---------------------------
# Distance of a route
# ---------------------------
def route_distance(route, matrix):
    distance = 0
    for i in range(len(route)):
        distance += matrix[route[i]][route[(i + 1) % len(route)]]
    return distance


# ---------------------------
# 2-OPT Swap: reverse segment
# ---------------------------
def two_opt_swap(route, i, j):
    new_route = route.copy()
    new_route[i:j] = reversed(new_route[i:j])
    return new_route


# ---------------------------
# Local Search 2-opt
# ---------------------------
def local_search(matrix, max_no_improve=2000):
    n = matrix.shape[0]
    
    # Start with a random route
    current_route = list(range(n))
    random.shuffle(current_route)
    current_distance = route_distance(current_route, matrix)
    
    history = [current_distance]
    no_improve_count = 0
    
    while no_improve_count < max_no_improve:
        best_found = False
        
        for i in range(1, n - 2):
            for j in range(i + 1, n - 1):
                new_route = two_opt_swap(current_route, i, j)
                new_distance = route_distance(new_route, matrix)
                
                if new_distance < current_distance:
                    current_route = new_route
                    current_distance = new_distance
                    history.append(current_distance)
                    best_found = True
                    no_improve_count = 0  # reset improvement counter
                    break
            
            if best_found:
                break
        
        if not best_found:
            no_improve_count += 1

    return current_route, current_distance, history
if __name__ == "__main__":
    
    print("="*60)
    print("  ALGORITHM 2: LOCAL SEARCH (2-OPT)")
    print("  Traveling Salesman Problem - Algeria")
    print("="*60)
    
    # 1. Load data
    print("\nLoading data...")
    df = load_cities('algeria_20_cities_xy.csv')
    
    # 2. Create distance matrix
    print("\nCalculating distance matrix...")
    matrix = create_distance_matrix(df)
    
    # 3. Run Local Search
    best_route, best_distance, history = local_search(
        matrix, 
        max_no_improve=2000
    )
    
    # 4. Display route in text
    display_route(best_route, df, best_distance, 
                  "Best Route Found - Local Search 2-OPT")
    
    # 5. Visualize route
    visualize_route(best_route, df, best_distance, 
                    "Local Search 2-OPT - Best Route")
    
    # 6. Visualize improvement
    visualize_evolution(history, 
                        "Local Search 2-OPT - Evolution of Best Distance")
    
    print("\n" + "="*60)
    print("LOCAL SEARCH COMPLETED")
    print("="*60)
    print(f"\nFinal result: {best_distance:.2f} km")
    print(f"Best improvements: {(1 - best_distance/history[0])*100:.1f}%")