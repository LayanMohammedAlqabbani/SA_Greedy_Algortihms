import math  # Used for mathematical functions such as the exponential function.
import time  # Used to measure how long the algorithm takes.
import numpy as np  # Used for arrays, calculations, and random numbers.


def _make_initial_solution(profits, weights, capacity, rng):  # Creates a starting solution that does not exceed the capacity.
    n = len(profits)  # Gets the total number of items.
    solution = np.zeros(n, dtype=np.int8)  # Creates an array of zeros, meaning no items are selected.

    ratios = profits / weights  # Calculates how much profit each item gives per unit of weight.

    tie_noise = rng.uniform(0.98, 1.02, size=n)  # Generates a small random adjustment for each item.

    order = np.argsort(-(ratios * tie_noise))  # Sorts the item indices from highest to lowest adjusted ratio.

    total_weight = 0  # Sets the starting weight to zero.

    for idx in order:  # Goes through the items in the sorted order.

        if total_weight + weights[idx] <= capacity:  # Checks if the item can fit without exceeding the capacity.

            solution[idx] = 1  # Selects the item by changing its value to 1.

            total_weight += weights[idx]  # Adds the weight of the selected item to the total weight.

    return solution  # Returns the starting solution.


def simulated_annealing(  # Defines the simulated annealing algorithm.
    profits,  # Contains the profit of each item.
    weights,  # Contains the weight of each item.
    capacity,  # Represents the maximum allowed weight.
    neighbor_operator,  # Specifies which function is used to create a new solution.
    seed,  # Controls the random numbers so runs can be repeated.
    initial_temperature=1000.0,  # Sets the default starting temperature.
    final_temperature=0.01,  # Sets the default stopping temperature.
    cooling_rate=0.95,  # Sets the default cooling rate.
    iterations_per_temperature=300,  # Sets the default number of attempts at each temperature.
):
    rng = np.random.default_rng(seed)  # Creates a random number generator using the given seed.

    current = _make_initial_solution(profits, weights, capacity, rng)  # Creates the starting solution.

    current_weight = int(np.dot(current, weights))  # Calculates the total weight of the selected items.

    current_profit = int(np.dot(current, profits))  # Calculates the total profit of the selected items.

    best = current.copy()  # Saves a copy of the current solution as the best solution so far.
    best_profit = current_profit  # Stores the profit of the best solution.
    best_weight = current_weight  # Stores the weight of the best solution.

    temperature = initial_temperature  # Sets the current temperature to the starting temperature.

    convergence = [best_profit]  # Creates a list that starts with the initial best profit.

    start = time.perf_counter()  # Records the starting time before the search begins.

    while temperature > final_temperature:  # Keeps running while the temperature is above the stopping value.

        for _ in range(iterations_per_temperature):  # Repeats the search a fixed number of times at each temperature.

            candidate = neighbor_operator(current, rng)  # Creates a new solution using the chosen neighborhood operator.

            candidate_weight = int(np.dot(candidate, weights))  # Calculates the total weight of the new solution.

            if candidate_weight > capacity:  # Checks if the new solution exceeds the knapsack capacity.
                continue  # Skips this solution and moves to the next iteration.

            candidate_profit = int(np.dot(candidate, profits))  # Calculates the total profit of the new solution.

            delta = candidate_profit - current_profit  # Calculates the difference between the new and current profits.

            if delta >= 0:  # Checks if the new solution is better than or equal to the current solution.
                accept = True  # Accepts the new solution.

            else:  # Runs when the new solution has a lower profit.

                probability = math.exp(delta / temperature)  # Calculates the chance of accepting a worse solution.

                accept = rng.random() < probability  # Accepts the worse solution if a random number is below that chance.

            if accept:  # Checks if the new solution was accepted.

                current = candidate  # Replaces the current solution with the new solution.
                current_profit = candidate_profit  # Updates the current profit.
                current_weight = candidate_weight  # Updates the current weight.

            if current_profit > best_profit:  # Checks if the current solution is better than the best solution found so far.

                best = current.copy()  # Saves a copy of the new best solution.
                best_profit = current_profit  # Updates the highest profit found.
                best_weight = current_weight  # Updates the weight of the best solution.

        convergence.append(best_profit)  # Records the best profit after finishing this temperature level.

        temperature *= cooling_rate  # Reduces the temperature using the cooling rate.

    runtime = time.perf_counter() - start  # Calculates how many seconds the search took.

    return {  # Returns the final results of the algorithm.
        "best_profit": best_profit,  # Returns the highest profit found.
        "best_weight": best_weight,  # Returns the total weight of the best solution.
        "best_solution": best.copy(),  # Returns a copy of the best solution.
        "runtime": runtime,  # Returns the execution time in seconds.
        "convergence": convergence,  # Returns the best profit recorded at each temperature level, including the initial profit.
    }