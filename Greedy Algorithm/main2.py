from data_loader import read_knapsack_file
from greedy_algorithm import check_solution, run_greedy_knapsack


def main():
  # List of benchmark dataset files to evaluate
  dataset_files = ["kp_uc_300.txt", "kp_uc_1000.txt"]

  print("Starting 0/1 Knapsack Greedy Algorithm Evaluation...\n")

  for filename in dataset_files:
    # 1. Load data from file
    num_items, capacity, items = read_knapsack_file(filename)

    # 2. Run the Greedy algorithm
    best_val, used_weight, count, solution, runtime_ms = run_greedy_knapsack(
        num_items, capacity, items
    )

    # 3. Verify that constraints are satisfied
    is_valid = check_solution(capacity, items, solution, best_val)

    # 4. Print formatted results
    utilization = (used_weight / capacity) * 100.0
    print("=" * 55)
    print(f"Dataset File            : {filename}")
    print(f"Number of Items (n)     : {num_items}")
    print(f"Knapsack Capacity (C)   : {capacity}")
    print("-" * 55)
    print(f"Best Objective Value    : {best_val}")
    print(
        f"Total Weight Used       : {used_weight} / {capacity}"
        f" ({utilization:.2f}%)"
    )
    print(f"Items Selected          : {count} / {num_items}")
    print(f"Execution Runtime       : {runtime_ms:.4f} ms")
    print(f"Constraint Check        : {'PASSED' if is_valid else 'FAILED'}")
    print("=" * 55)
    print()


if __name__ == "__main__":
  main()