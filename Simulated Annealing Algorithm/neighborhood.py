import numpy as np  # Used to work with arrays.


def flip_neighbor(solution, rng):  # Creates a new solution by changing one randomly chosen bit.
    candidate = solution.copy()  # Copies the solution so the original stays unchanged.

    index = int(rng.integers(0, len(candidate)))  # Randomly chooses an index from the solution.

    candidate[index] = 1 - candidate[index]  # Changes the chosen bit from 0 to 1 or from 1 to 0.

    return candidate  # Returns the new solution.


def swap_neighbor(solution, rng):  # Creates a new solution by swapping a selected item with an unselected item.
    selected = np.flatnonzero(solution == 1)  # Gets the indices of items that are currently selected.
    unselected = np.flatnonzero(solution == 0)  # Gets the indices of items that are not selected.

    if len(selected) == 0 or len(unselected) == 0:  # Checks if there are no selected or no unselected items.
        return solution.copy()  # Returns an unchanged copy because a swap is not possible.

    candidate = solution.copy()  # Copies the solution so the original stays unchanged.

    remove_index = int(rng.choice(selected))  # Randomly chooses a selected item to remove.
    add_index = int(rng.choice(unselected))  # Randomly chooses an unselected item to add.

    candidate[remove_index] = 0  # Removes the chosen selected item from the solution.
    candidate[add_index] = 1  # Adds the chosen unselected item to the solution.

    return candidate  # Returns the new solution after the swap.