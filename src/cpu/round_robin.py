# Round Robin algorithm for planning time of CPU

from copy import deepcopy
from collections import deque

def run_round_robin(processes, time_quantum):
    # Avoid infinity loop
    if time_quantum <= 0:
        raise ValueError("time_quantum must be greater than zero")

    pending = deepcopy(processes)
    pending.sort(key=lambda p: (p.arrival_time, p.pid))

    current_time = 0.0
    ready_queue = deque()
    completed = []


    while pending or ready_queue:
        # Take processes on state
        while pending and pending[0].arrival_time <= current_time:
            ready_queue.append(pending.pop(0))

        # Handle CPU idle state
        if not ready_queue:
            current_time = pending[0].arrival_time
            continue

        # Execution of one quant
        current_process = ready_queue.popleft()
        # Real time of work
        execution_time = min(current_process.remaining_time, time_quantum)
        current_time += execution_time
        current_process.remaining_time -= execution_time

        # Add new processes to deque first and later decide about actual working process
        while pending and pending[0].arrival_time <= current_time:
            ready_queue.append(pending.pop(0))

        # Decide what do with actual process
        if current_process.remaining_time <= 1e-9:
            current_process.finish(current_time)
            completed.append(current_process)
        else:
            ready_queue.append(current_process)
    return completed
