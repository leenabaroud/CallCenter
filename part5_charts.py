import csv
import random

import matplotlib.pyplot as plt

from part3_simulation import run_simulation
from part4_experiments import (FIRST_SEED, NUM_CALLS, REPLICATIONS, average,
                               run_scenario, scenarios)

BLUE = "#2a78d6"


def save_results(all_results):
    """Save one row for each replication of each scenario."""
    with open("results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["scenario", "seed", "avg_wait", "wait_percent",
                         "able_busy_percent", "baker_busy_percent", "third_busy_percent"])
        for name, results in all_results.items():
            for number, result in enumerate(results):
                writer.writerow([name, FIRST_SEED + number] +
                                [round(value, 4) for value in result.values()])


def save_simulation_table():
    """Save every call of one run (Able first, first seed)."""
    random.seed(FIRST_SEED)
    calls = run_simulation(NUM_CALLS)
    columns = ["call_id", "arrival", "agent", "start", "service", "end", "wait"]
    with open("simulation_table.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(calls)


def clean_axes(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e5e5e5")
    ax.set_axisbelow(True)


def draw_comparison(all_results):
    """Bar = average wait. Black line = lowest to highest replication."""
    names = list(all_results)
    means = [average(results, "avg_wait") for results in all_results.values()]
    lows = [min(r["avg_wait"] for r in results) for results in all_results.values()]
    highs = [max(r["avg_wait"] for r in results) for results in all_results.values()]
    below = [mean - low for mean, low in zip(means, lows)]
    above = [high - mean for mean, high in zip(means, highs)]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.bar(names, means, width=0.5, color=BLUE)
    ax.errorbar(names, means, yerr=[below, above], fmt="none", ecolor="black", capsize=5)
    for x, (mean, high) in enumerate(zip(means, highs)):
        ax.text(x, high + 0.03, f"{mean:.2f}", ha="center")
    ax.set_ylim(0, max(highs) * 1.15)
    ax.set_title(f"Average waiting time by scenario ({REPLICATIONS} replications)")
    ax.set_ylabel("Average wait (minutes)")
    ax.set_xlabel("Black line: lowest to highest replication average")
    clean_axes(ax)
    fig.tight_layout()
    fig.savefig("scenario_comparison.png", dpi=200)


def draw_histogram():
    """Show how long callers waited, using the calls of all replications."""
    fig, axes = plt.subplots(2, 2, figsize=(9, 6.5), sharex=True, sharey=True)
    for ax, (name, build_agents) in zip(axes.flat, scenarios):
        waits = []
        for seed in range(FIRST_SEED, FIRST_SEED + REPLICATIONS):
            random.seed(seed)
            waits += [call["wait"] for call in run_simulation(NUM_CALLS, build_agents())]
        minutes = range(max(waits) + 1)
        percents = [100 * waits.count(minute) / len(waits) for minute in minutes]
        ax.bar(minutes, percents, width=0.85, color=BLUE)
        ax.set_title(name)
        ax.tick_params(labelbottom=True)
        clean_axes(ax)
    for ax in axes[1]:
        ax.set_xlabel("Wait (minutes)")
    for ax in axes[:, 0]:
        ax.set_ylabel("Callers (%)")
    fig.suptitle("Distribution of waiting time")
    fig.tight_layout()
    fig.savefig("wait_histogram.png", dpi=200)


if __name__ == "__main__":
    all_results = {name: run_scenario(build_agents) for name, build_agents in scenarios}
    save_results(all_results)
    save_simulation_table()
    draw_comparison(all_results)
    draw_histogram()
    print("Saved: results.csv, simulation_table.csv, scenario_comparison.png, wait_histogram.png")
