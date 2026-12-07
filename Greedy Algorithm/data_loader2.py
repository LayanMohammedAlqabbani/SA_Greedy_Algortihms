import os


def read_knapsack_file(filepath):
  """
    Reads a 0/1 Knapsack dataset file and returns:
    - num_items (int): total number of items
    - capacity (int): maximum weight capacity of the knapsack
    - items (list of tuples): each tuple is (item_id, value, weight, ratio)
    """
  if not os.path.exists(filepath):
    raise FileNotFoundError(f"File not found: {filepath}")

  with open(filepath, "r", encoding="utf-8") as file:
    # Read non-empty lines and remove extra spaces
    lines = [line.strip() for line in file if line.strip()]

  # First line contains the total number of items
  num_items = int(lines[0])
  items = []

  # Read each item from line 2 to line (num_items + 1)
  for i in range(1, num_items + 1):
    parts = lines[i].split()
    item_id = int(parts[0])
    value = int(parts[1])
    weight = int(parts[2])

    # Calculate value-to-weight ratio
    ratio = (value / weight) if weight > 0 else float("inf")

    # Store item data as a simple tuple
    items.append((item_id, value, weight, ratio))

  # Last line contains the knapsack capacity
  capacity = int(lines[num_items + 1])

  return num_items, capacity, items