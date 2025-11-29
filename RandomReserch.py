# -*- coding: utf-8 -*-

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import time

# ========================================
# BASE FUNCTIONS
# ========================================

def load_cities(filename='algeria_20_cities_xy.csv'):
    """Load CSV file with cities coordinates"""
    df = pd.read_csv(filename)
    return df

def euclidean_distance(x1, y1, x2, y2):
    """Calculate Euclidean distance between two points"""
    return np.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def create_distance_matrix(df):
    """Create matrix of all distances between cities"""
    n = len(df)
    matrix = np.zeros((n, n))
    
    for i in range(n):
        for j in range(n):
            if i != j:
                x1, y1 = df.iloc[i]['x_km'], df.iloc[i]['y_km']
                x2, y2 = df.iloc[j]['x_km'], df.iloc[j]['y_km']
                matrix[i][j] = euclidean_distance(x1, y1, x2, y2)
    
    return matrix

def calculate_route_distance(route, distance_matrix):
    """Calculate total distance of a route"""
    total_distance = 0
    
    for i in range(len(route) - 1):
        city_from = route[i]
        city_to = route[i + 1]
        total_distance += distance_matrix[city_from][city_to]
    
    return total_distance

def generate_random_route(n_cities):
    """Generate random route starting and ending at Algiers (index 0)"""
    intermediate_cities = list(range(1, n_cities))
    np.random.shuffle(intermediate_cities)
    route = [0] + intermediate_cities + [0]
    return route

# ========================================
# ALGORITHM 1: RANDOM SEARCH
# ========================================

def random_search(distance_matrix, n_iterations=10000):
    print("\n" + "="*60)
    print("   RANDOM SEARCH")
    print("="*60)
    print(f"Generating {n_iterations:,} random routes...")
    
    n_cities = len(distance_matrix)
    
    # Variables to store the best solution
    best_route = None
    best_distance = float('inf')  # Infinity at start
    
    # History to track evolution
    history = []
    
    # Timer for execution time
    start_time = time.time()
    
    # MAIN LOOP: Test n_iterations routes
    for iteration in range(n_iterations):
        
        # 1. Generate a random route
        current_route = generate_random_route(n_cities)
        
        # 2. Calculate its distance
        current_distance = calculate_route_distance(current_route, distance_matrix)
        
        # 3. Is it better than the best found so far?
        if current_distance < best_distance:
            best_distance = current_distance
            best_route = current_route.copy()
            print(f"  Iteration {iteration+1:,}: New best distance = {best_distance:.2f} km")
        
        # 4. Save for history
        history.append(best_distance)
        
        # Display progress every 1000 trials
        if (iteration + 1) % 1000 == 0:
            print(f"  Progress: {iteration+1:,}/{n_iterations:,} ({(iteration+1)/n_iterations*100:.1f}%)")
    
    # Execution time
    elapsed_time = time.time() - start_time
    
    print(f"\nSearch completed in {elapsed_time:.2f} seconds")
    print(f"Best distance found: {best_distance:.2f} km")
    print(f"Routes tested: {n_iterations:,}")
    
    return best_route, best_distance, history

# ========================================
# VISUALIZATION FUNCTIONS
# ========================================

def display_route(route, df, distance, title="Route"):
    """Display route in readable format"""
    print(f"\n{title.upper()}")
    print("-" * 60)
    for i in range(len(route) - 1):
        city = df.iloc[route[i]]['city']
        print(f"  {i+1:2d}. {city}")
    print(f"\nTotal distance: {distance:.2f} km")
    print("-" * 60)

def visualize_route(route, df, distance, title="TSP Route"):
    """Draw route on map"""
    plt.figure(figsize=(14, 10))
    
    # Draw cities
    plt.scatter(df['x_km'], df['y_km'], c='lightblue', s=150, 
                alpha=0.7, edgecolors='black', linewidths=2, zorder=3)
    
    # Number cities in route order
    for idx, city_num in enumerate(route[:-1]):  # Exclude return to Algiers
        city = df.iloc[city_num]
        plt.annotate(f"{idx}", 
                    (city['x_km'], city['y_km']),
                    xytext=(0, 0),
                    textcoords='offset points',
                    fontsize=11,
                    fontweight='bold',
                    ha='center', va='center',
                    color='darkblue')
    
    # Draw route
    for i in range(len(route) - 1):
        city1 = df.iloc[route[i]]
        city2 = df.iloc[route[i + 1]]
        plt.plot([city1['x_km'], city2['x_km']], 
                [city1['y_km'], city2['y_km']], 
                'r-', alpha=0.5, linewidth=2, zorder=2)
        
        # Add arrow to show direction
        if i < len(route) - 2:  # No arrow on last segment
            mid_x = (city1['x_km'] + city2['x_km']) / 2
            mid_y = (city1['y_km'] + city2['y_km']) / 2
            dx = city2['x_km'] - city1['x_km']
            dy = city2['y_km'] - city1['y_km']
            plt.arrow(mid_x - dx*0.1, mid_y - dy*0.1, dx*0.2, dy*0.2,
                     head_width=15, head_length=10, fc='red', ec='red', 
                     alpha=0.6, zorder=2)
    
    # Highlight Algiers in red (start/end point)
    algiers = df.iloc[0]
    plt.scatter(algiers['x_km'], algiers['y_km'], c='red', s=400, 
                marker='*', edgecolors='darkred', linewidths=3, 
                label='Algiers (start/end)', zorder=5)
    
    plt.xlabel('X (km)', fontsize=14, fontweight='bold')
    plt.ylabel('Y (km)', fontsize=14, fontweight='bold')
    plt.title(f'{title}\nDistance: {distance:.2f} km', 
              fontsize=18, fontweight='bold', pad=20)
    plt.legend(fontsize=12, loc='best')
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.tight_layout()
    plt.show()

def visualize_evolution(history, title="Search Evolution"):
    """Plot evolution of best distance found"""
    plt.figure(figsize=(12, 6))
    
    plt.plot(history, linewidth=2, color='blue', alpha=0.7)
    plt.fill_between(range(len(history)), history, alpha=0.3, color='lightblue')
    
    plt.xlabel('Iteration', fontsize=12, fontweight='bold')
    plt.ylabel('Best Distance (km)', fontsize=12, fontweight='bold')
    plt.title(title, fontsize=16, fontweight='bold', pad=15)
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Add statistics
    improvement_pct = (1 - history[-1]/history[0]) * 100
    plt.text(0.02, 0.98, 
             f'Initial distance: {history[0]:.2f} km\n'
             f'Final distance: {history[-1]:.2f} km\n'
             f'Improvement: {history[0] - history[-1]:.2f} km ({improvement_pct:.1f}%)',
             transform=plt.gca().transAxes,
             fontsize=11,
             verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.tight_layout()
    plt.show()

# ========================================
# MAIN PROGRAM
# ========================================

if __name__ == "__main__":
    
    print("="*60)
    print("  ALGORITHM 1: RANDOM SEARCH")
    print("  Traveling Salesman Problem - Algeria")
    print("="*60)
    
    # 1. Load data
    print("\nLoading data...")
    df = load_cities('algeria_20_cities_xy.csv')
    print(f"{len(df)} cities loaded")
    
    # 2. Create distance matrix
    print("\nCalculating distance matrix...")
    matrix = create_distance_matrix(df)
    print(f"Matrix {matrix.shape[0]}x{matrix.shape[1]} created")
    
    # 3. RUN RANDOM SEARCH
    best_route, best_distance, history = random_search(
        matrix, 
        n_iterations=10000  # You can change this number!
    )
    
    # 4. Display result
    display_route(best_route, df, best_distance, 
                     "Best Route Found - Random Search")
    
    # 5. Visualize route
    print("\nGenerating graphics...")
    visualize_route(best_route, df, best_distance, 
                       "Random Search - Best Route")
    
    # 6. Visualize evolution
    visualize_evolution(history, 
                        "Random Search - Evolution of Best Distance")
    
    print("\n" + "="*60)
    print("RANDOM SEARCH COMPLETED")
    print("="*60)
    print(f"\nFinal result: {best_distance:.2f} km")
    print(f"Improvement: {history[0] - best_distance:.2f} km")
    print(f"Improvement rate: {(1 - best_distance/history[0])*100:.1f}%")