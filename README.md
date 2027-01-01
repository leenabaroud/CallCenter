# Call Center Simulation Project

This program simulates a technical support call center.
It shows how long callers wait and how busy the agents are.

## Requirements

- Python 3
- matplotlib (only for the charts)

To install matplotlib:

```
pip install matplotlib
```

## How to run

1. Download the project and put all the files in one folder.
2. Open the terminal in this folder.
3. Run the part you need:

```
python part3_simulation.py
python part4_experiments.py
python part5_charts.py
python part6_verify.py
```

## Files

| File | What it does |
|------|--------------|
| part1_random.py | Probability tables and random numbers |
| part2_agents.py | Chooses the agent and calculates each call |
| part3_simulation.py | Runs the simulation and shows the results |
| part4_experiments.py | Compares the scenarios |
| part5_charts.py | Makes the charts and saves the CSV files |
| part6_verify.py | Checks the program with the Chapter 3 example |

## How to change the inputs

- Probability tables: at the top of part1_random.py
- Number of calls, replications and seed: at the top of part4_experiments.py

## Output files

- results.csv: results of all the runs
- simulation_table.csv: every call of one run
- scenario_comparison.png and wait_histogram.png: charts
