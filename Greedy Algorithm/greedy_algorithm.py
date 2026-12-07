import time


def run_greedy_knapsack(num_items, capacity, items):
  """
    Solves the 0/1 Knapsack problem using the Value-to-Weight Ratio Greedy approach.
    Each item in 'items' is a tuple: (item_id, value, weight, ratio).
    """
  # Start measuring algorithm execution time
  start_time = time.perf_counter()

  # Step 1: Sort items in descending order by ratio (index 3), then by value (index 1)
  sorted_items = sorted(items, key=lambda x: (x[3], x[1]), reverse=True)

  # Step 2: Initialize variables
  total_value = 0
  total_weight = 0
  selected_count = 0

  # Binary encoding list: 1 if item is selected, 0 otherwise
  binary_solution = [0] * num_items

  # Step 3: Pick items greedily while respecting the weight limit
  for item in sorted_items:
    item_id = item[0]
    value = item[1]
    weight = item[2]

    if total_weight + weight <= capacity:
      total_weight += weight
      total_value += value
      selected_count += 1
      binary_solution[item_id - 1] = 1

  # Stop measuring time and convert to milliseconds
  end_time = time.perf_counter()
  runtime_ms = (end_time - start_time) * 1000.0

  return total_value, total_weight, selected_count, binary_solution, runtime_ms


def check_solution(capacity, items, binary_solution, expected_value):
  """
    Verifies that the total weight does not exceed capacity
    and the calculated value matches the reported best value.
    """
  actual_weight = 0
  actual_value = 0

  for item in items:
    item_id = item[0]
    value = item[1]
    weight = item[2]

    if binary_solution[item_id - 1] == 1:
      actual_weight += weight
      actual_value += value

  return (actual_weight <= capacity) and (actual_value == expected_value)