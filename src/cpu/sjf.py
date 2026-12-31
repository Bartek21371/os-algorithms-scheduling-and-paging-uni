# SJF algorithm (Shortest Job First) for planning time of CPU

from copy import deepcopy

def run_sjf(processes):
    pending = deepcopy(processes)
    pending.sort(key=lambda p: (p.arrival_time, p.pid)) # sort by time arrival or if draw by pid

    current_time = 0.0
    ready_queue = []
    completed = []

    while pending or ready_queue:
        # Take processes on state
        while pending and pending[0].arrival_time <= current_time:
            element = pending.pop(0)
            ready_queue.append(element)

        # Handle CPU idle state
        if not ready_queue:
            current_time = pending[0].arrival_time
            continue

        # Select shortest process and calculate
        chosen_process = min(ready_queue, key=lambda p: (p.burst_time, p.arrival_time, p.pid))
        ready_queue.remove(chosen_process)
        current_time += chosen_process.burst_time
        chosen_process.finish(current_time)
        completed.append(chosen_process)
    return completed


