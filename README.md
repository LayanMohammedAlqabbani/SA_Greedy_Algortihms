# 0/1 Knapsack Problem: Comparative Study (Simulated Annealing vs. Greedy)

## Overview
A comparative experimental study between two approaches for solving the 0/1 Knapsack Problem in modular Python (without OOP):
- **Algorithm A (Simulated Annealing - SA):** A stochastic trajectory-based metaheuristic using neighborhood moves and probabilistic acceptance to escape local optima.
- **Algorithm B (Greedy Algorithm):** A deterministic constructive heuristic sorting items by Value-to-Weight Ratio ($v_i / w_i$), breaking ties by value ($v_i$).

## Project Structure
- `data_loader.py`: Parses benchmark files and extracts item count (n), capacity (C), and item attributes (`id`, `value`, `weight`, `ratio`).
- `sa_algorithm.py`: Core Simulated Annealing implementation (neighbor generation, cooling schedule, evaluation, and constraint handling).
- `greedy_algorithm.py`: Core Greedy solver (`run_greedy_knapsack`) and independent constraint verification (`check_solution`).
- `main_sa.py`: Entry point for Algorithm A across multiple independent runs.
- `main_greedy.py`: Entry point for Algorithm B (single deterministic run).

## Requirements
- Python 3.8 or higher.
- Standard libraries only (`os`, `time`, `random`, `math`).

## Dataset Setup
Place the benchmark files from the [whuph/KP](https://github.com/whuph/KP) repository in the root directory:
- `kp_uc_300.txt` (Medium: $n = 300$, $C = 1557$)
- `kp_uc_1000.txt` (Large: $n = 1000$, $C = 5121$)

## How to Run
Run each algorithm from the root directory:

```bash
# Run Algorithm A (Simulated Annealing)
python main_sa.py

# Run Algorithm B (Greedy)
python main_greedy.py
