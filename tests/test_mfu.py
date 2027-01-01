# Test MFU (Most Frequently Used) algorithm

import unittest
from src.paging.mfu import run_mfu

class TestMFU(unittest.TestCase):
    # Test relase page with biggest count of use
    def test_mfu_evicts_most_frequently_used_page(self):
        pages = [1, 2, 3, 2, 2, 4, 1, 3, 2]
        num_frames = 3
        mfu_result = run_mfu(pages, num_frames)
        exp_result = 5
        self.assertEqual(mfu_result, exp_result)

    # Test tie breaking and reset of counter
    def test_mfu_tie_breaking_fifo_and_counter_reset(self):
        pages = [1, 2, 3, 1, 1, 2, 4, 1, 5, 1]
        num_frames = 3
        mfu_result = run_mfu(pages, num_frames)
        exp_result = 6
        self.assertEqual(mfu_result, exp_result)

    # Test when number of frames is equal or higher than number of unique pages
    def test_enough_frames_no_evictions(self):
        pages = [1, 2, 3, 1, 2, 3, 4]
        self.assertEqual(run_mfu(pages, num_frames=4), 4)
        self.assertEqual(run_mfu(pages, num_frames=10), 4)

    # Test edge case with single frame
    def test_single_frame(self):
        pages = [1, 1, 2, 2, 1]
        num_frames = 1
        mfu_result = run_mfu(pages, num_frames)
        exp_result = 3
        self.assertEqual(mfu_result, exp_result)

    # Test validation on input number of frames
    def test_invalid_number_frames_raises_error(self):
        pages = [1, 2]
        with self.assertRaises(ValueError):
            run_mfu(pages, num_frames=0)
        with self.assertRaises(ValueError):
            run_mfu(pages, num_frames=-4)

    # Test empty input of pages and check does not mutate original data
    def test_empty_input_and_does_not_mutate_input(self):
        self.assertEqual(run_mfu([], num_frames=3), 0)

        original = [1, 2, 3, 1, 4]
        run_mfu(original, num_frames=2)
        self.assertEqual(original, [1, 2, 3, 1, 4])
