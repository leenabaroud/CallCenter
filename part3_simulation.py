from part1_random import get_digits, arrival_table, get_time
from part2_agents import make_agents, serve_call

def run_simulation(num_calls=1000, agents=None):
    if agents is None: \\ إذا فاضية، اعملي الموظفين زي قبل
        agents = make_agents()
    simulation_records = []
    current_arrival_time = 0

    for call_id in range(1, num_calls + 1):
        if call_id == 1:
            interarrival_time = 0
        else:
            arrival_digit = get_digits()
            interarrival_time = get_time(arrival_digit, arrival_table)
        
        current_arrival_time += interarrival_time

        service_digit = get_digits()
        call_data = serve_call(current_arrival_time, service_digit, agents)
        call_data["call_id"] = call_id
        
        simulation_records.append(call_data)

    return simulation_records

def calculate_performance_metrics(results):
    total_calls = len(results)
    total_simulation_time = results[-1]["end"]
    
    waiting_calls = [call for call in results if call["wait"] > 0]
    total_wait_time = sum(call["wait"] for call in results)
    
    able_service_time = sum(call["service"] for call in results if call["agent"] == "Able")
    baker_service_time = sum(call["service"] for call in results if call["agent"] == "Baker")

    avg_wait_time = total_wait_time / total_calls
    prob_wait = (len(waiting_calls) / total_calls) * 100
    able_utilization = (able_service_time / total_simulation_time) * 100
    baker_utilization = (baker_service_time / total_simulation_time) * 100

    print("\n" + "=" * 55)
    print("      CALL CENTER SIMULATION RESULTS SUMMARY      ")
    print("=" * 55)
    print(f"Total Calls Processed:           {total_calls}")
    print(f"Total Simulation Duration:       {total_simulation_time} minutes")
    print(f"Average Customer Wait Time:      {avg_wait_time:.2f} minutes")
    print(f"Probability of Delay (Wait %):   {prob_wait:.2f}%")
    print("-" * 55)
    print(f"Able (Expert Agent) Utilization: {able_utilization:.2f}%")
    print(f"Baker (Novice Agent) Utilization:{baker_utilization:.2f}%")
    print("=" * 55 + "\n")

if __name__ == "__main__":
    results_data = run_simulation(1000)
    calculate_performance_metrics(results_data)
