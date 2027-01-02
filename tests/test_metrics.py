# Test calculating statistics

import unittest
from src.models import Process
from src.metrics import calculate_cpu_metrics, summarize_values

class TestMetrics(unittest.TestCase):
    # Test calculate cpu metrics of avg_waiting_time and avg_turnaround_time
    def test_calculate_cpu_metrics(self):
        p1 = Process(0, 0.0, 4.0)
        p1.finish(4.0)
        p2 = Process(1, 0.0, 6.0)
        p2.finish(10.0)
        completed_processes = [p1, p2]
        exp_avg_waiting_time = 2.0
        exp_avg_turnaround_time = 7.0

        self.assertEqual(calculate_cpu_metrics(completed_processes)["avg_waiting_time"], exp_avg_waiting_time)
        self.assertEqual(calculate_cpu_metrics(completed_processes)["avg_turnaround_time"], exp_avg_turnaround_time)

    # Test calculate cpu metrics for empty list
    def test_calculate_cpu_metrics_empty(self):
        exp_avg_waiting_time = 0.0
        exp_avg_turnaround_time = 0.0
        self.assertEqual(calculate_cpu_metrics([])["avg_waiting_time"], exp_avg_waiting_time)
        self.assertEqual(calculate_cpu_metrics([])["avg_turnaround_time"], exp_avg_turnaround_time)

    # Test averaging values
    def test_summarize_values(self):
        values = [10.0, 10.0, 20.0, 20.0]
        values_result = summarize_values(values)
        self.assertEqual(values_result["mean"], 15.0)
        self.assertEqual(values_result["std"], 5.0)
        self.assertEqual(values_result["min"], 10.0)
        self.assertEqual(values_result["max"], 20.0)

    # Test averaging values list is empty and raises error
    def test_summarize_values_empty_raises_value_error(self):
        with self.assertRaises(ValueError):
            summarize_values([])
