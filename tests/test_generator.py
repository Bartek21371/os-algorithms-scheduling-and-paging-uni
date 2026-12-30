# Testing functions from generator (generating, saving and loading from csv file)

import unittest
import tempfile
from pathlib import Path

from src.generator import generate_cpu_sequences
from src.generator import save_cpu_sequences
from src.generator import load_cpu_sequences

from src.generator import generate_paging_sequences
from src.generator import save_paging_sequences
from src.generator import load_paging_sequences

class TestGenerator(unittest.TestCase):
    # Test generating of cpu and paging

    # Test generating cpu sequences
    def test_cpu_generation_structure_and_ranges(self):
        sequences = generate_cpu_sequences(num_sequences=3, num_processes=5, min_burst=1, max_burst=20, max_arrival=300, seed=42)
        self.assertEqual(len(sequences), 3)

        for seq in sequences:
            self.assertEqual(len(seq), 5)
            arrivals_time = [p.arrival_time for p in seq]
            self.assertEqual(arrivals_time, sorted(arrivals_time))

            for expected_pid, process in enumerate(seq):
                self.assertEqual(process.pid, expected_pid)
                self.assertGreaterEqual(process.burst_time, 1)
                self.assertLessEqual(process.burst_time, 20)
                self.assertGreaterEqual(process.arrival_time, 0)
                self.assertLessEqual(process.arrival_time, 300)

    # Test generating paging sequences
    def test_paging_generation_structure_and_ranges(self):
        sequences = generate_paging_sequences(num_sequences=3, sequence_length=10, num_pages=20, seed=42)
        self.assertEqual(len(sequences), 3)

        for seq in sequences:
            self.assertEqual(len(seq), 10)
            for page in seq:
                self.assertIsInstance(page, int)
                self.assertGreaterEqual(page, 0)
                self.assertLess(page, 20)

    # Test seed reproducibility for cpu sequences
    def test_seed_reproducibility_cpu(self):
        seed1 = generate_cpu_sequences(num_sequences=3, num_processes=5, min_burst=1, max_burst=20, max_arrival=300, seed=42)
        seed2 = generate_cpu_sequences(num_sequences=3, num_processes=5, min_burst=1, max_burst=20, max_arrival=300, seed=42)
        seed3 = generate_cpu_sequences(num_sequences=3, num_processes=5, min_burst=1, max_burst=20, max_arrival=300, seed=99)

        # Check seed 1 with seed 2
        self.assertEqual(seed1, seed2)

        # Check seed 1 is not same as seed 3
        self.assertNotEqual(seed1, seed3)

    # Test seed reproducibility for paging replacement sequences
    def test_seed_reproducibility_paging(self):
        seed1 = generate_paging_sequences(num_sequences=3, sequence_length=10, num_pages=20, seed=42)
        seed2 = generate_paging_sequences(num_sequences=3, sequence_length=10, num_pages=20, seed=42)
        seed3 = generate_paging_sequences(num_sequences=3, sequence_length=10, num_pages=20, seed=99)

        # Check seed 1 with seed 2
        self.assertEqual(seed1, seed2)

        # Check seed 1 is not same as seed 3
        self.assertNotEqual(seed1, seed3)

    # Test loading and saving with roundtrip of cpu and paging

    # Test saving and loading of cpu sequences and verify roundtrip
    def test_cpu_save_and_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp_dir: # Temporary directory, deleted after left with
            filepath = Path(tmp_dir) / "test_cpu.csv"

            original = generate_cpu_sequences(num_sequences=2, num_processes=3, min_burst=1, max_burst=20, max_arrival=300, seed=42)
            save_cpu_sequences(original, filepath)
            loaded = load_cpu_sequences(filepath)

            self.assertEqual(original, loaded)

    # Test saving and loading of paging sequences and verify roundtrip
    def test_paging_save_and_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp_dir:  # Temporary directory, deleted after left with
            filepath = Path(tmp_dir) / "test_paging.csv"

            original = generate_paging_sequences(num_sequences=2, sequence_length=5, num_pages=20, seed=42)
            save_paging_sequences(original, filepath)
            loaded = load_paging_sequences(filepath)

            self.assertEqual(original, loaded)

