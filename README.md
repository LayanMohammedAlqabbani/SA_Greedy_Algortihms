# 0/1 Knapsack Problem: Simulated Annealing vs. Greedy

## Overview

This project compares two algorithms for solving the 0/1 Knapsack Problem using Python. The objective is to maximize the total profit of selected items without exceeding the knapsack capacity.

- **Simulated Annealing (SA):** A stochastic metaheuristic that uses Flip and Swap neighborhood operators and probabilistic acceptance of worse solutions to help escape local optima.
- **Greedy Algorithm:** A deterministic heuristic that sorts items in descending order by their profit-to-weight ratio. If two items have the same ratio, the item with the higher profit is considered first. Items are selected without exceeding the knapsack capacity.

## Project Structure

| File | Description |
| --- | --- |
| `dataset_loader.py` | Loads and validates datasets for Simulated Annealing. |
| `neighborhood.py` | Implements the Flip and Swap neighborhood operators. |
| `simulated_annealing.py` | Implements the Simulated Annealing algorithm. |
| `main.py` | Runs the SA experiments, saves results, and generates convergence plots. |
| `data_loader2.py` | Loads datasets and calculates item ratios for the Greedy Algorithm. |
| `greedy_algorithm.py` | Implements the Greedy Algorithm and verifies its solutions. |
| `main2.py` | Runs the Greedy Algorithm and displays its results. |
| `kp_uc_300.txt` | Medium dataset with 300 items. |
| `kp_uc_1000.txt` | Large dataset with 1000 items. |
| `README.md` | Provides project information and execution instructions. |

## Requirements

- Python 3 (3.10 or newer recommended, with compatible package versions)
- NumPy
- Pandas
- Matplotlib

Open a terminal in the project directory and install the required libraries:

```bash
python -m pip install numpy pandas matplotlib
```

The Greedy Algorithm uses only Python standard libraries and does not require additional packages.

## Dataset Setup

The benchmark datasets are available from:
https://github.com/whuph/KP_data

Place `kp_uc_300.txt` and `kp_uc_1000.txt` in the same directory as `main.py` and `main2.py`.

Each dataset contains the number of items, followed by item IDs, profits and weights, and finally the knapsack capacity.

## Simulated Annealing Settings

| Parameter | Value |
| --- | --- |
| Initial temperature | 500 |
| Final temperature | 0.01 |
| Cooling rate | 0.90 |
| Iterations per temperature | 50 |
| Independent runs per dataset and operator | 20 |
| Base seed | 2028 |
| Neighborhood operators | Flip and Swap |

The same settings are used for both neighborhood operators. The seed for each run is calculated by adding the run number to the base seed.

## How to Run

No manual compilation is required because the programs are written in Python.

Before running the Greedy Algorithm, make sure the first import in `main2.py` matches the loader filename:

```python
from data_loader2 import read_knapsack_file
```

Open a terminal in the project directory.

### Algorithm A: Simulated Annealing

```bash
python main.py
```

The program performs 20 independent runs for each dataset and neighborhood operator, for a total of 80 runs. Close each displayed convergence plot to allow execution to continue.

### Algorithm B: Greedy Algorithm

```bash
python main2.py
```

The program runs once for each dataset and displays the results in the terminal.

## Output Results

### Simulated Annealing

The program automatically creates a `results` directory containing:

- `SA_all_runs.csv`: Individual run results, including best profit, total weight, capacity, runtime in seconds, seed, and binary solution.
- `SA_summary.csv`: Best profit, average profit, standard deviation of profit, average runtime, and standard deviation of runtime for each dataset and operator.
- `convergence_300uc_flip.png`
- `convergence_300uc_swap.png`
- `convergence_1000uc_flip.png`
- `convergence_1000uc_swap.png`

The convergence plots show the mean best-so-far profit at each temperature level.

### Greedy Algorithm

The program displays the following information for each dataset:

- Number of items and knapsack capacity.
- Best objective value found.
- Total weight and capacity utilization.
- Number of selected items.
- Execution runtime in milliseconds.
- Constraint verification result (PASSED or FAILED).

The current Greedy implementation does not generate CSV files or plots.
