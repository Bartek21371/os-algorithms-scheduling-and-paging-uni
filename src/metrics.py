# Calculate statistics from results of algorithms

import numpy as np

# Calculating mean time of waiting time and turnaround time (only for CPU)
def calculate_cpu_metrics(completed_processes):
    # Handle empty list
    if len(completed_processes) == 0:
        return {"avg_waiting_time": 0.0, "avg_turnaround_time": 0.0}

    # Calculate average
    return {"avg_waiting_time": float(sum(p.waiting_time for p in completed_processes) / len(completed_processes)),
            "avg_turnaround_time": float(sum(p.turnaround_time for p in completed_processes) / len(completed_processes))}

# Universal function for averaging result from 100 sequences (for CPU and page replacement)
def summarize_values(values):
    # Handling empty list of values
    if len(values) == 0:
        raise ValueError("Values cannot be empty!")

    return {"mean": float(np.mean(values)),
            "std": float(np.std(values)),
            "min": float(np.min(values)),
            "max": float(np.max(values))}
