# Test Round-Robin algorithm

import unittest
from src.models import Process
from src.cpu.round_robin import run_round_robin

class TestRoundRobin(unittest.TestCase):

    # Test calculate completion_time, turnaround_time, waiting_time and pid order for check preemeption
    def test_basic_rr_order_and_metrics(self):
        processes = [Process(pid=0, arrival_time=0.0, burst_time=5.0), Process(pid=1, arrival_time=1.0, burst_time=3.0), Process(pid=2, arrival_time=2.0, burst_time=1.0)]
        rr_result = run_round_robin(processes, time_quantum=2.0)
        result_exp = {"pid" : [2, 1, 0],
                   "completion_time" : [5.0, 8.0, 9.0],
                   "turnaround_time" : [3.0, 7.0, 9.0],
                   "waiting_time" : [2.0, 4.0, 4.0]}

        self.assertEqual(len(rr_result), 3)
        for n, p in enumerate(rr_result):
            self.assertEqual(p.pid, result_exp["pid"][n])
            self.assertEqual(p.completion_time, result_exp["completion_time"][n])
            self.assertEqual(p.turnaround_time, result_exp["turnaround_time"][n])
            self.assertEqual(p.waiting_time, result_exp["waiting_time"][n])

    # Test CPU idle state skipping gaps
    def test_cpu_idle_gaps(self):
        # test waiting between 7.0 - 10.0
        processes = [Process(pid=0, arrival_time=4.0, burst_time=3.0), Process(pid=1, arrival_time=10.0, burst_time=2.0)]
        rr_result = run_round_robin(processes, time_quantum=2.0)
        result_exp = {"pid" : [0, 1],
                   "completion_time" : [7.0, 12.0],
                   "turnaround_time" : [3.0, 2.0],
                   "waiting_time" : [0.0, 0.0]}

        self.assertEqual(len(rr_result), 2)
        for n, p in enumerate(rr_result):
            self.assertEqual(p.pid, result_exp["pid"][n])
            self.assertEqual(p.completion_time, result_exp["completion_time"][n])
            self.assertEqual(p.turnaround_time, result_exp["turnaround_time"][n])
            self.assertEqual(p.waiting_time, result_exp["waiting_time"][n])

    # Test large quantum value behaves like fcfs
    def test_large_quantum_behaves_like_fcfs(self):
        processes = [Process(pid=0, arrival_time=0.0, burst_time=5.0), Process(pid=1, arrival_time=1.0, burst_time=2.0),
                     Process(pid=2, arrival_time=2.0, burst_time=3.0)]
        rr_result = run_round_robin(processes, time_quantum=100.0)
        result_exp = {"pid" : [0, 1, 2],
                   "completion_time" : [5.0, 7.0, 10.0]}

        self.assertEqual(len(rr_result), 3)
        for n, p in enumerate(rr_result):
            self.assertEqual(p.pid, result_exp["pid"][n])
            self.assertEqual(p.completion_time, result_exp["completion_time"][n])

    # Test invalid time quantum raising error value
    def test_invalid_time_quantum_raises_value_error(self):
        with self.assertRaises(ValueError):
            run_round_robin([], time_quantum=0)
        with self.assertRaises(ValueError):
            run_round_robin([], time_quantum=-2.0)

    # Test protection of original data
    def test_does_not_mutate_input(self):
        original = [Process(pid=0, arrival_time=0.0, burst_time=5.0)]
        rr_result = run_round_robin(original, time_quantum=2.0)
        self.assertIsNone(original[0].completion_time)
        self.assertEqual(rr_result[0].completion_time, 5.0)
        self.assertEqual(original[0].remaining_time, 5.0)
        self.assertEqual(rr_result[0].remaining_time, 0.0)

    # Test empty input
    def test_empty_input(self):
        empty_input = run_round_robin([], time_quantum=2.0)
        self.assertEqual(empty_input, [])
