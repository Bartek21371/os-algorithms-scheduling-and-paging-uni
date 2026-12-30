# Test SJF algorithm

import unittest
from src.models import Process
from src.cpu.sjf import run_sjf

class TestSJF(unittest.TestCase):

    # Test calculate completion_time, turnaround_time, waiting_time and pid order for check preemeption
    def test_basic_sjf_order_and_metrics(self):
        processes = [Process(pid=0, arrival_time=0.0, burst_time=8.0), Process(pid=1, arrival_time=1.0, burst_time=6.0), Process(pid=2, arrival_time=2.0, burst_time=2.0)]
        sjf_result = run_sjf(processes)
        result_exp = {"pid" : [0, 2, 1],
                   "completion_time" : [8.0, 10.0, 16.0],
                   "turnaround_time" : [8.0, 8.0, 15.0],
                   "waiting_time" : [0.0, 6.0, 9.0]}

        self.assertEqual(len(sjf_result), 3)
        for n, p in enumerate(sjf_result):
            self.assertEqual(p.pid, result_exp["pid"][n])
            self.assertEqual(p.completion_time, result_exp["completion_time"][n])
            self.assertEqual(p.turnaround_time, result_exp["turnaround_time"][n])
            self.assertEqual(p.waiting_time, result_exp["waiting_time"][n])

    # Test CPU idle state skipping gaps
    def test_cpu_idle_gaps(self):
        # test waiting between 8.0 - 12.0
        processes = [Process(pid=0, arrival_time=5.0, burst_time=3.0), Process(pid=1, arrival_time=12.0, burst_time=4.0)]
        sjf_result = run_sjf(processes)
        result_exp = {"pid" : [0, 1],
                   "completion_time" : [8.0, 16.0],
                   "turnaround_time" : [3.0, 4.0],
                   "waiting_time" : [0.0, 0.0]}

        self.assertEqual(len(sjf_result), 2)
        for n, p in enumerate(sjf_result):
            self.assertEqual(p.pid, result_exp["pid"][n])
            self.assertEqual(p.completion_time, result_exp["completion_time"][n])
            self.assertEqual(p.turnaround_time, result_exp["turnaround_time"][n])
            self.assertEqual(p.waiting_time, result_exp["waiting_time"][n])

    # Test tie breaking if burst_time is same checking arrival_time if it's also same checking pid
    def test_tie_breaking_by_arrival_and_pid(self):
        processes = [Process(pid=0, arrival_time=0.0, burst_time=5.0), Process(pid=1, arrival_time=2.0, burst_time=4.0),
                     Process(pid=2, arrival_time=1.0, burst_time=4.0), Process(pid=3, arrival_time=2.0, burst_time=4.0)]
        sjf_result = run_sjf(processes)
        result_exp = [0, 2, 1, 3]

        self.assertEqual(len(sjf_result), 4)
        for n, p in enumerate(sjf_result):
             self.assertEqual(p.pid, result_exp[n])

    # Test protection of original data
    def test_does_not_mutate_input(self):
        original = [Process(pid=0, arrival_time=0.0, burst_time=5.0)]
        sjf_result = run_sjf(original)
        self.assertIsNone(original[0].completion_time)
        self.assertEqual(sjf_result[0].completion_time, 5.0)
        self.assertEqual(original[0].remaining_time, 5.0)
        self.assertEqual(sjf_result[0].remaining_time, 0.0)

    # Test empty input
    def test_empty_input(self):
        empty_input = run_sjf([])
        self.assertEqual(empty_input, [])

