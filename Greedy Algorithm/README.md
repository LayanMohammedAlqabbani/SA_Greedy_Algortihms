# 0/1 Knapsack Problem: Greedy Algorithm Implementation

## Overview
This module implements the deterministic Value to Weight Ratio Greedy algorithm (Algorithm B) to solve the 0/1 Knapsack problem. Items are sorted in descending order based on their profit to weight ratio ($v_i / w_i$), with item value used as a secondary tie breaker, and packed sequentially as long as the remaining knapsack capacity allows.

## Project Structure
1. `data_loader.py`: Handles reading and parsing standard benchmark dataset files, extracting the item count, item attributes (ID, value, weight, and calculated ratio), and total knapsack capacity.
2. `greedy_algorithm.py`: Contains the core `run_greedy_knapsack` solver, execution time measurement using `time.perf_counter()`, and the `check_solution` function to validate weight constraints and objective value accuracy.
3. `main.py`: Serves as the entry point that runs the algorithm across the benchmark instances and prints formatted evaluation metrics.

## Requirements
1. Python 3.8 or higher.
2. Standard Python libraries only (`os` and `time`). No external packages are required.

## Dataset Setup
Ensure that the selected benchmark dataset files from the `whuph/KP` repository are placed in the same root directory as the Python scripts:
1. `kp_uc_300.txt` (Medium instance: 300 uncorrelated items, capacity 1557)
2. `kp_uc_1000.txt` (Large instance: 1000 uncorrelated items, capacity 5121)

## How to Run
Open a terminal or command prompt in the project directory and execute the main script:

```bash
python main.py