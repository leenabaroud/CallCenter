# Part 2: Agents and call assignment

from part1_random import get_time, able_table, baker_table

# Create the agents. "free" is the time when the agent becomes free.
# The first agent in the list has the priority.
def make_agents():
    able = {"name": "Able", "table": able_table, "free": 0}
    baker = {"name": "Baker", "table": baker_table, "free": 0}
    return [able, baker]

# Choose the agent who takes the call
def choose_agent(arrival, agents):
    # If an agent is idle, he takes the call
    for agent in agents:
        if agent["free"] <= arrival:
            return agent
    # If all agents are busy, choose the one who becomes free first
    first = agents[0]
    for agent in agents:
        if agent["free"] < first["free"]:
            first = agent
    return first

# Calculate the start, end and waiting time of one call
def serve_call(arrival, digits, agents):
    agent = choose_agent(arrival, agents)
    service = get_time(digits, agent["table"])
    start = max(arrival, agent["free"])
    end = start + service
    wait = start - arrival
    # The agent is now busy until the end of this call
    agent["free"] = end
    return {"agent": agent["name"], "arrival": arrival, "start": start,
            "service": service, "end": end, "wait": wait}

# Test: the first 6 calls of the example in Chapter 3
if __name__ == "__main__":
    agents = make_agents()
    calls = [(0, 95), (2, 21), (6, 51), (10, 92), (12, 89), (14, 38)]
    for arrival, digits in calls:
        call = serve_call(arrival, digits, agents)
        print(arrival, call["agent"], call["start"], call["service"],
              call["end"], call["wait"])
