# Test creating single process

import unittest
from src.models import Process

class TestProcess(unittest.TestCase):
    # Test initial state
    def test_initial_state(self):
        process_init_test = Process(0,2,5)
        self.assertEqual(process_init_test.remaining_time,5)
        self.assertIsNone(process_init_test.completion_time)
        self.assertIsNone(process_init_test.turnaround_time)
        self.assertIsNone(process_init_test.waiting_time)

    # Test finish with waiting
    def test_finish_calculates_metrics(self):
        process_calc_test = Process(0,2,5)
        process_calc_test.finish(10)
        self.assertEqual((process_calc_test.completion_time, process_calc_test.remaining_time, process_calc_test.turnaround_time, process_calc_test.waiting_time), (10, 0.0, 8, 3))

    # Test edge case, finish with no waiting
    def test_finish_no_waiting(self):
        process_edge_case_test = Process(0,4,4)
        process_edge_case_test.finish(8)
        self.assertEqual(process_edge_case_test.waiting_time,0)

