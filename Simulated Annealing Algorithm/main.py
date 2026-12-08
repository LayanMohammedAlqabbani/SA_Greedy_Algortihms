from pathlib import Path  # Used to work with file and folder paths.
import numpy as np  # Used for arrays and mathematical calculations.
import pandas as pd  # Used to organize and analyze results in tables.
import matplotlib.pyplot as plt  # Used to create and display graphs.

from dataset_loader import load_knapsack  # Imports the function that loads the datasets.
from neighborhood import flip_neighbor, swap_neighbor  # Imports the Flip and Swap operators.
from simulated_annealing import simulated_annealing  # Imports the simulated annealing algorithm.

BASE_DIR = Path(__file__).resolve().parent  # Gets the folder where this Python file is located.
DATA_DIR = BASE_DIR  # Uses the same folder to read the datasets.
RESULTS_DIR = BASE_DIR / "results"  # Sets the folder where results will be saved.
RESULTS_DIR.mkdir(exist_ok=True)  # Creates the results folder if it does not already exist.

DATASETS = {  # Stores the names and paths of the datasets.
    "300uc": DATA_DIR / "kp_uc_300.txt",  # Sets the path for the dataset with 300 items.
    "1000uc": DATA_DIR / "kp_uc_1000.txt",  # Sets the path for the dataset with 1000 items.
}

OPERATORS = {  # Stores the neighborhood operators used in the experiment.
    "Flip": flip_neighbor,  # Connects the Flip name to its function.
    "Swap": swap_neighbor,  # Connects the Swap name to its function.
}

NUM_RUNS = 20  # Sets the number of runs for each dataset and operator.
BASE_SEED = 2028  # Sets the starting value used to create random seeds.

SA_SETTINGS = {  # Stores the settings used by the simulated annealing algorithm.
    "initial_temperature": 500,  # Sets the starting temperature.
    "final_temperature": 0.01,  # Sets the temperature at which the algorithm stops.
    "cooling_rate": 0.90,  # Keeps 90% of the current temperature after each cooling step.
    "iterations_per_temperature": 50,  # Sets the number of attempts at each temperature level.
}


def main():  # Defines the main function that runs the experiment.
    all_rows = []  # Creates an empty list to store the results of all runs.
    convergence_records = {}  # Creates an empty dictionary to store convergence histories.

    for dataset_name, dataset_path in DATASETS.items():  # Goes through each dataset name and its file path.
        print(f"\n{'='*60}\nDataset: {dataset_name}\n{'='*60}")  # Prints the dataset name between separator lines.
        profits, weights, capacity = load_knapsack(dataset_path)  # Loads the item profits, weights, and capacity.
        print(f"Items: {len(profits)} | Capacity: {capacity}")  # Prints the number of items and the knapsack capacity.

        for operator_name, operator in OPERATORS.items():  # Goes through each neighborhood operator.
            print(f"\nOperator: {operator_name}")  # Prints the name of the current operator.
            histories = []  # Creates an empty list for the convergence histories of this operator.

            for run_number in range(1, NUM_RUNS + 1):  # Repeats the experiment from run 1 to run 20.
                seed = BASE_SEED + run_number  # Creates a different seed for each run.

                result = simulated_annealing(  # Runs simulated annealing and stores its result.
                    profits=profits,  # Passes the item profits to the algorithm.
                    weights=weights,  # Passes the item weights to the algorithm.
                    capacity=capacity,  # Passes the knapsack capacity to the algorithm.
                    neighbor_operator=operator,  # Passes the current neighborhood operator.
                    seed=seed,  # Passes the random seed for this run.
                    **SA_SETTINGS,  # Passes all the simulated annealing settings.
                )

                assert result["best_weight"] <= capacity  # Checks that the best solution does not exceed the capacity.
                assert int(np.dot(result["best_solution"], profits)) == result["best_profit"]  # Checks that the calculated profit matches the recorded best profit.

                histories.append(result["convergence"])  # Saves the convergence history of this run.

                all_rows.append({  # Adds the results of this run to the list.
                    "Dataset": dataset_name,  # Stores the dataset name.
                    "Operator": operator_name,  # Stores the operator name.
                    "Run": run_number,  # Stores the current run number.
                    "Seed": seed,  # Stores the random seed used in this run.
                    "Best Profit": result["best_profit"],  # Stores the highest profit found.
                    "Total Weight": result["best_weight"],  # Stores the weight of the best solution.
                    "Capacity": capacity,  # Stores the maximum allowed weight.
                    "Runtime (seconds)": result["runtime"],  # Stores the execution time in seconds.
                    "Best Solution": "".join(map(str, result["best_solution"].tolist())),  # Converts the solution into a string of zeros and ones.
                })

                print(  # Prints the results of the current run.
                    f"Run {run_number:02d}/{NUM_RUNS} | "  # Shows the current run number and total number of runs.
                    f"Best profit found: {result['best_profit']} | "  # Shows the best profit found in this run.
                    f"Weight: {result['best_weight']} out of {capacity} capacity| "  # Shows the solution weight and maximum capacity.
                    f"Time: {result['runtime']:.4f}s"  # Shows the runtime with four decimal places.
                )

            convergence_records[(dataset_name, operator_name)] = histories  # Saves all histories for the current dataset and operator.

    runs_df = pd.DataFrame(all_rows)  # Converts the results of all runs into a table.

    summary_df = (  # Creates a table containing the summary of the results.
        runs_df.groupby(["Dataset", "Operator"], as_index=False)  # Groups the results by dataset and operator.
        .agg(  # Calculates statistics for each group.
            Best_Profit=("Best Profit", "max"),  # Finds the highest profit.
            Average_Profit=("Best Profit", "mean"),  # Calculates the average profit.
            Std_Profit=("Best Profit", "std"),  # Measures how much the profits vary between runs.
            Average_Runtime=("Runtime (seconds)", "mean"),  # Calculates the average execution time.
            Std_Runtime=("Runtime (seconds)", "std"),  # Measures how much the execution times vary.
        )
    )

    runs_path = RESULTS_DIR / "SA_all_runs.csv"  # Sets the file path for all run results.
    summary_path = RESULTS_DIR / "SA_summary.csv"  # Sets the file path for the summary results.
    runs_df.to_csv(runs_path, index=False)  # Saves all run results without row index numbers.
    summary_df.to_csv(summary_path, index=False)  # Saves the summary without row index numbers.

    print("\n\n                                (Summary)")  # Prints the summary heading.
    print(summary_df.to_string(index=False))  # Displays the summary table without row index numbers.
    print(f"\nSaved: {runs_path}")  # Prints where the run results were saved.
    print(f"Saved: {summary_path}")  # Prints where the summary was saved.

    for (dataset_name, operator_name), histories in convergence_records.items():  # Goes through the saved histories for each dataset and operator.
        max_len = max(len(history) for history in histories)  # Finds the length of the longest history.

        padded = np.array([  # Creates an array where all histories have the same length.
            history + [history[-1]] * (max_len - len(history))  # Extends shorter histories by repeating their last value.
            for history in histories  # Repeats this process for every history.
        ], dtype=float)  # Stores the values as decimal numbers.

        mean_curve = padded.mean(axis=0)  # Calculates the average best profit at each temperature level.

        plt.figure(figsize=(9, 5))  # Creates a graph that is 9 inches wide and 5 inches tall.
        plt.plot(mean_curve, linewidth=2, label=f"{operator_name} - {dataset_name}")  # Draws the average curve and sets its label.
        plt.title(f"SA Mean Convergence: {dataset_name} ({operator_name})")  # Adds a title to the graph.
        plt.xlabel("Temperature level")  # Sets the label of the horizontal axis.
        plt.ylabel("Best profit found")  # Sets the label of the vertical axis.
        plt.grid(True, alpha=0.3)  # Adds light grid lines to the graph.
        plt.legend()  # Displays the label of the plotted line.
        plt.tight_layout()  # Adjusts the spacing so graph elements fit properly.

        plot_path = RESULTS_DIR / f"convergence_{dataset_name}_{operator_name.lower()}.png"  # Creates the graph file name using the dataset and operator names.
        plt.savefig(plot_path, dpi=200)  # Saves the graph as an image with a resolution of 200 DPI.
        plt.show()  # Displays the graph on the screen.
        plt.close()  # Closes the graph to free up memory.
        print(f"Saved plot: {plot_path}")  # Prints where the graph was saved.


if __name__ == "__main__":  # Checks if this file is being run directly.
    try:  # Tries to run the main function.
        main()  # Starts the experiment.
    except FileNotFoundError as error:  # Handles errors caused by missing files.
        print(f"\nDATASET FILE ERROR:\n{error}")  # Displays the missing file error.
        print("Put kp_uc_300.txt and kp_uc_1000.txt inside the datasets folder.")  # Tells the user where to place the dataset files.
    except Exception as error:  # Handles any other error that occurs.
        print(f"\nERROR: {error}")  # Displays the error message.
        raise  # Raises the same error again so its details can be seen.