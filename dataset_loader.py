from pathlib import Path  # Used to work with file paths.
import numpy as np  # Used to work with arrays.


def load_knapsack(path):  # Loads the dataset from a file.
    path = Path(path)  # Converts the given path into a Path object.

    if not path.exists():  # Checks if the file is missing.
        raise FileNotFoundError(f"Dataset not found: {path}")  # Stops if the file cannot be found.

    tokens = path.read_text(encoding="utf-8").split()  # Reads the file and splits its contents into separate values.

    try:  # Tries to convert the values into numbers.
        values = [int(float(token)) for token in tokens]  # Converts each value to a float first, then to an integer.
    except ValueError as exc:  # Handles values that cannot be converted into numbers.
        raise ValueError(f"Non-numeric value found in {path.name}") from exc  # Shows an error with the file name.

    if not values:  # Checks if the file has no values.
        raise ValueError(f"{path.name} is empty.")  # Stops if the file is empty.

    n = values[0]  # Gets the number of items from the first value.
    expected = 1 + (3 * n) + 1  # Calculates how many numbers the file should contain.

    if len(values) != expected:  # Checks if the number of values is correct.
        raise ValueError(  # Shows an error if the file format is incorrect.
            f"Unexpected format in {path.name}: expected {expected} numbers "  # Shows the expected number of values.
            f"for N={n}, found {len(values)}."  # Shows the number of items and the actual number of values.
        )

    rows = np.asarray(values[1:1 + 3*n], dtype=int).reshape(n, 3)  # Arranges the item data into rows with three columns.
    profits = rows[:, 1]  # Gets the profits from the second column.
    weights = rows[:, 2]  # Gets the weights from the third column.
    capacity = values[-1]  # Gets the knapsack capacity from the last value.

    if np.any(profits < 0) or np.any(weights <= 0) or capacity <= 0:  # Checks for negative profits or non-positive weights and capacity.
        raise ValueError("Profits must be non-negative; weights and capacity must be positive.")  # Stops if any of these values are invalid.

    return profits, weights, capacity  # Returns the profits, weights, and capacity.