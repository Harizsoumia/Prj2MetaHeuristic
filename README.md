## 📘 Project README — Metaheuristic TSP (Algeria) ✅

**Short description:**  
This repository implements several metaheuristic algorithms to solve the Traveling Salesman Problem (TSP) on a 20-city Algeria dataset (algeria_20_cities_xy.csv). Algorithms include Random Search, Local Search (2-opt), Hill Climbing (2-opt), Simulated Annealing, Tabu Search and a Genetic Algorithm.

---

## 🔧 Features
- **Algorithms implemented:**  
  - RandomReserch.py — Random search baseline  
  - LocalSearch.py — Local search with 2-opt neighbor  
  - HillClimbing.py — Hill climbing using 2-opt improvements  
  - SimulatesAnnealing.py — Simulated annealing with temperature schedule  
  - Tabu.py — Tabu search with fixed tabu size  
  - Genitic.py — Genetic algorithm with ordered crossover (note file name typo; see Notes)  
- **Utilities:** Data I/O, distance matrix creation and plotting utilities in RandomReserch.py and tsp_base.py  
- **Visualizations:** Route plots and evolution charts using Matplotlib

---

## ⚙️ Requirements & Install
- Minimum: **Python 3.8+**
- Key packages: `numpy`, `pandas`, `matplotlib`

Install quickly:
```bash
python -m venv .venv
.venv\Scripts\activate       # Windows
pip install numpy pandas matplotlib
```

(Optionally add a `requirements.txt` with `numpy pandas matplotlib`.)

---

## ▶️ Run (quick start)
Each algorithm can be executed as a script. From the project root:
```bash
python RandomReserch.py
python LocalSearch.py
python HillClimbing.py
python SimulatesAnnealing.py
python Tabu.py
python Genitic.py
```
Each script loads algeria_20_cities_xy.csv, runs the algorithm, prints results, and shows plots.

---

## 🧪 Example — Use programmatically
Short example showing how to run the genetic algorithm and visualize:
```python
from RandomReserch import load_cities, create_distance_matrix, display_route, visualize_route, visualize_evolution
from Genitic import genetic_algorithm

df = load_cities("algeria_20_cities_xy.csv")
matrix = create_distance_matrix(df)

best_route, best_distance, history = genetic_algorithm(matrix, pop_size=200, generations=500, mutation_rate=0.02)

display_route(best_route, df, best_distance, "Genetic - Best Route")
visualize_route(best_route, df, best_distance, "Genetic - Route")
visualize_evolution(history, "Genetic - Evolution")
```

Tip: Set seeds for reproducibility:
```python
import random, numpy as np
random.seed(42)
np.random.seed(42)
```

---

## 🧭 Algorithm Parameters (defaults)
- `random_search(distance_matrix, n_iterations=10000)`
- `local_search(matrix, max_no_improve=2000)`
- `hill_climbing(matrix)` — uses random initial solution
- `simulated_annealing(matrix, initial_temp=1000, cooling_rate=0.995, iterations=5000)`
- `tabu_search(matrix, iterations=5000, tabu_size=50)`
- `genetic_algorithm(matrix, pop_size=100, generations=300, mutation_rate=0.05)`

Use parameter tuning (grid search / manual) for improved results.

---

## 📊 What the outputs mean
- **Printed summary** — best distance and improvement vs initial solution  
- **`display_route`** — textual route listing  
- **`visualize_route`** — map of cities + route (requires Matplotlib GUI)  
- **`visualize_evolution`** — best-distance-over-time plot

---

## 📁 Project structure (key files)
- algeria_20_cities_xy.csv — coordinates / city names
- RandomReserch.py — base functions + Random Search + plotting utilities
- LocalSearch.py, HillClimbing.py, SimulatesAnnealing.py, Tabu.py, Genitic.py — algorithms
- tsp_base.py — alternative base utilities (French documentation)
- __pycache__ — bytecode cache

