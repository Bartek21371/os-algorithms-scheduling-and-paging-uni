# Run all modules (algorithms -> statistics)

import csv
from pathlib import Path
from src.cpu.sjf import run_sjf
from src.cpu.round_robin import run_round_robin
from src.paging.fifo_second_chance_v1 import run_fifo_second_chance_v1
from src.paging.mfu import run_mfu
from src.metrics import calculate_cpu_metrics, summarize_values

# Universal save for list of dicts to csv
def save_rows_to_csv(rows, filepath):
    if len(rows) == 0:
        return
    # Create parent directory
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    # Open file and save rows
    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

# Run experiment on CPU algorithms
def run_cpu_experiment(sequences, scenario_name, quantums=(0.5, 3, 5)):
    configs = [("SJF", "", lambda seq: run_sjf(seq))]  # (name_of_alg, parameter, run_funct)
    for q in quantums:
        configs.append(("RR", q, lambda seq, q=q: run_round_robin(seq, q)))

    raw_rows = []
    summary_rows = []

    for algorithm, param, algo_func in configs:
        waiting_times = []
        turnaround_times = []

        for seq_id, seq in enumerate(sequences):
            completed = algo_func(seq)
            metrics = calculate_cpu_metrics(completed)
            waiting_times.append(metrics["avg_waiting_time"])
            turnaround_times.append(metrics["avg_turnaround_time"])
            raw_rows.append({"scenario": scenario_name, "algorithm": algorithm, "param": param,
                            "sequence_id": seq_id, "avg_waiting_time": metrics["avg_waiting_time"], "avg_turnaround_time": metrics["avg_turnaround_time"]})

        w_stats = summarize_values(waiting_times)
        t_stats = summarize_values(turnaround_times)
        summary_rows.append({"scenario": scenario_name, "algorithm": algorithm, "param": param,
                            "waiting_mean": w_stats["mean"], "waiting_std": w_stats["std"], "waiting_min": w_stats["min"],
                            "waiting_max": w_stats["max"], "turnaround_mean": t_stats["mean"], "turnaround_std": t_stats["std"],
                            "turnaround_min": t_stats["min"], "turnaround_max": t_stats["max"]})
    return raw_rows, summary_rows

# Run experiment on paging replacement
def run_paging_experiment(sequences, scenario_name, frame_counts=(3, 5, 7)):
    algorithms = [("FIFO_SC_V1", run_fifo_second_chance_v1), ("MFU", run_mfu)]

    raw_rows = []
    summary_rows = []

    for algorithm, algo_func in algorithms:
        for num_frames in frame_counts:
            faults_list = []
            for seq_id, seq in enumerate(sequences):
                page_faults = algo_func(seq, num_frames)
                faults_list.append(page_faults)
                raw_rows.append({"scenario": scenario_name, "algorithm": algorithm,
                                "num_frames": num_frames, "sequence_id": seq_id, "page_faults": page_faults})
            stats = summarize_values(faults_list)
            summary_rows.append({"scenario": scenario_name, "algorithm": algorithm, "num_frames": num_frames,
                                "faults_mean": stats["mean"], "faults_std": stats["std"],
                                "faults_min": stats["min"], "faults_max": stats["max"]})
    return raw_rows, summary_rows
