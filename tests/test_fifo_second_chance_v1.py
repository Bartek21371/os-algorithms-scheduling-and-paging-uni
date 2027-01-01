# Test FIFO second chance v1 algorithm

import unittest
from src.paging.fifo_second_chance_v1 import run_fifo_second_chance_v1

class TestFifoSecondChanceV1(unittest.TestCase):
    # Test ref bit saves page from release (getting second chance)
    def test_second_chance_saves_referenced_page(self):
        pages = [1, 2, 3, 1, 4, 1, 5]
        num_frames = 3
        alg_result = run_fifo_second_chance_v1(pages, num_frames)
        exp_result = 5
        self.assertEqual(alg_result, exp_result)

    # Test edge case of all ref bits setted to 1 (loop doing full lap and set zero to bits with release oldest page)
    def test_all_reference_bits_set_full_cycle(self):
        pages = [1, 2, 1, 2, 3, 2, 1]
        num_frames = 2
        alg_result = run_fifo_second_chance_v1(pages, num_frames)
        exp_result = 4
        self.assertEqual(alg_result, exp_result)

    # Test case when number of frames is equal or higher than unique pages
    def test_enough_frames_no_evictions(self):
        pages = [1, 2, 3, 1, 2, 3, 4]
        exp_result = 4
        self.assertEqual(run_fifo_second_chance_v1(pages, num_frames=4), exp_result)
        self.assertEqual(run_fifo_second_chance_v1(pages, num_frames=10), exp_result)

    # Test edge case of single frame (verify that again use of the same page, raise bit R=1 and next another page should set zero to bit and replace this page without freeze loop)
    def test_single_frame(self):
        pages = [1, 1, 2, 2, 1]
        num_frames = 1
        alg_result = run_fifo_second_chance_v1(pages, num_frames)
        exp_result = 3
        self.assertEqual(alg_result, exp_result)

    # Test validation on input number of frames
    def test_invalid_number_frames_raises_error(self):
        pages = [1, 2]
        num_frames_1 = 0
        num_frames_2 = -3
        with self.assertRaises(ValueError):
            run_fifo_second_chance_v1(pages, num_frames_1)
        with self.assertRaises(ValueError):
            run_fifo_second_chance_v1(pages, num_frames_2)

    # Test empty input of pages and check does not mutate original data
    def test_empty_input_and_does_not_mutate_input(self):
        self.assertEqual(run_fifo_second_chance_v1([], num_frames=3), 0)

        original = [1, 2, 3, 1, 4]
        run_fifo_second_chance_v1(original, num_frames = 2)
        self.assertEqual(original, [1, 2, 3, 1, 4])
