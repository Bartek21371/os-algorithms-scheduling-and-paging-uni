# Generator of processes

import csv
from pathlib import Path
import numpy as np
from models import Process

def generate_cpu_sequences(num_sequences=100, num_processes=100, min_burst=1, max_burst=20, max_arrival=300, seed=42):
    rng = np.random.default_rng(seed) #const seed for similiar data

    sequences = []
    for _ in range(num_sequences):
        arrival_time_table = rng.integers(0, max_arrival, size=num_processes, endpoint=True) # 0 to 300 in purpose of building queue (if range is too higher cpu is empty)
        arrival_time_table = np.sort(arrival_time_table)
        burst_time_table = rng.integers(min_burst, max_burst, size=num_processes, endpoint=True)

        single_sequence = []
        for pid in range(num_processes):
            process = Process(pid, float(arrival_time_table[pid]), float(burst_time_table[pid]))
            single_sequence.append(process)
        sequences.append(single_sequence)
    return sequences

print(generate_cpu_sequences())
