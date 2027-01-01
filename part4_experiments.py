import random

from part1_random import arrival_table, able_table, baker_table, check_table
from part2_agents import make_agents
from part3_simulation import run_simulation

NUM_CALLS = 1000
REPLICATIONS = 20
FIRST_SEED = 1



def able_first():
    return make_agents()


def baker_first():
    able, baker = make_agents()
    return [baker, able]


def third_expert():
    return make_agents() + [{"name": "Third", "table": able_table, "free": 0}]


def third_new():
    return make_agents() + [{"name": "Third", "table": baker_table, "free": 0}]


scenarios = [
    ("Able first", able_first),
    ("Baker first", baker_first),
    ("3rd expert", third_expert),
    ("3rd new", third_new),
]


def measure(calls):
    """Calculate the results of one run."""
    total = len(calls)
    duration = max(call["end"] for call in calls)
    result = {
        "avg_wait": sum(call["wait"] for call in calls) / total,
        "wait_percent": 100 * sum(call["wait"] > 0 for call in calls) / total,
    }
    for name in ("Able", "Baker", "Third"):
        busy = sum(call["service"] for call in calls if call["agent"] == name)
        result[name] = 100 * busy / duration
    return result


def run_scenario(build_agents):
    """Run one scenario many times, with a different seed each time."""
    results = []
    for seed in range(FIRST_SEED, FIRST_SEED + REPLICATIONS):
        random.seed(seed)
        calls = run_simulation(NUM_CALLS, build_agents())
        results.append(measure(calls))
    return results


def average(results, key):
    return sum(result[key] for result in results) / len(results)


if __name__ == "__main__":
    for table in (arrival_table, able_table, baker_table):
        check_table(table)

    last_seed = FIRST_SEED + REPLICATIONS - 1
    print(f"{NUM_CALLS} calls, {REPLICATIONS} replications, seeds {FIRST_SEED} to {last_seed}")
    print(f"{'Scenario':<13}{'Avg wait':>10}{'Min':>7}{'Max':>7}{'Wait %':>9}{'Able %':>9}{'Baker %':>9}{'Third %':>9}")
    for name, build_agents in scenarios:
        results = run_scenario(build_agents)
        waits = [result["avg_wait"] for result in results]
        print(f"{name:<13}{average(results, 'avg_wait'):>10.2f}{min(waits):>7.2f}{max(waits):>7.2f}"
              f"{average(results, 'wait_percent'):>9.1f}{average(results, 'Able'):>9.1f}"
              f"{average(results, 'Baker'):>9.1f}{average(results, 'Third'):>9.1f}")
