# Generator of processes

import csv
from pathlib import Path
import numpy as np
from src.models import Process

# Generating processes
def generate_cpu_sequences(num_sequences=100, num_processes=100, min_burst=1, max_burst=20, max_arrival=300, seed=42):
    rng = np.random.default_rng(seed) #const seed for similiar data

    sequences = []
    for _ in range(num_sequences):
        arrival_time_table = rng.integers(0, max_arrival, size=num_processes, endpoint=True) # 0 to 300 in purpose of building queue (if range is too higher cpu is empty)
        arrival_time_table = np.sort(arrival_time_table)
        burst_time_table = rng.integers(min_burst, max_burst, size=num_processes, endpoint=True)

        single_sequence = []
        # Assign pid to process
        for pid in range(num_processes):
            process = Process(pid, float(arrival_time_table[pid]), float(burst_time_table[pid]))
            single_sequence.append(process)
        sequences.append(single_sequence)
    return sequences

# Save processes to csv file
def save_cpu_sequences(sequences, filepath):
    Path(filepath).parent.mkdir(parents=True, exist_ok=True) # Create folder if no exist

    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["sequence_id", "pid", "arrival_time", "burst_time"])

        for sequence_id, sequence in enumerate(sequences):
            for process in sequence:
                writer.writerow([sequence_id, process.pid, process.arrival_time, process.burst_time])

# Load processes from csv file
def load_cpu_sequences(filepath):
    sequences_by_id = {}

    with open(filepath, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            sequence_id = int(row["sequence_id"])
            process = Process(int(row["pid"]), float(row["arrival_time"]), float(row["burst_time"]))

            if sequence_id not in sequences_by_id:
                sequences_by_id[sequence_id] = []
            sequences_by_id[sequence_id].append(process)

    sequences = []
    for seq_id in sorted(sequences_by_id):
        sequences.append(sequences_by_id[seq_id])

    return sequences


# Functions for memory page replacement

# Generate page references
def generate_paging_sequences(num_sequences=100, sequence_length=100, num_pages=20, seed=42):
    rng = np.random.default_rng(seed)
    sequences = []

    for _ in range(num_sequences):
        page_references_table = rng.integers(0, num_pages, size=sequence_length).tolist()
        sequences.append(page_references_table)
    return sequences

# Save pages to csv file
def save_paging_sequences(sequences, filepath):
    Path(filepath).parent.mkdir(parents=True, exist_ok=True) # Create folder if no exist

    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["sequence_id", "step", "page_id"])

        for sequence_id, sequence in enumerate(sequences):
            for step, page_id in enumerate(sequence):
                writer.writerow([sequence_id, step, page_id])

# Load pages from csv file
def load_paging_sequences(filepath):
    sequences_by_id = {}

    with open(filepath, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            sequence_id = int(row["sequence_id"])
            page_id = int(row["page_id"])

            if sequence_id not in sequences_by_id:
                sequences_by_id[sequence_id] = []
            sequences_by_id[sequence_id].append(page_id)

    sequences = []
    for seq_id in sorted(sequences_by_id):
        sequences.append(sequences_by_id[seq_id])

    return sequences

# Block of execution
if __name__ == "__main__":
    cpu_sequences = generate_cpu_sequences()
    save_cpu_sequences(cpu_sequences, "data/cpu_baseline.csv")

    paging_sequences = generate_paging_sequences()
    save_paging_sequences(paging_sequences, "data/paging_baseline.csv")

    print("Baseline datasets generated in data/")
