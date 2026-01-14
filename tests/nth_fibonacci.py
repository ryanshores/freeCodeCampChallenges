import time
import tracemalloc
import unittest

from src.nth_fibonacci import fibonacci, nth_fibonacci


def _get_peak_memory(func, n):
    tracemalloc.start()
    func(n)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


class TestFibonacci(unittest.TestCase):

    test_expected_values = [
        (0, 0),
        (1, 1),
        (4, 2),
        (10, 34),
        (15, 377),
        (40, 63245986),
        (75, 1304969544928657),
    ]

    def test_fibonacci_values(self):
        for n, expected in self.test_expected_values:
            value = fibonacci(n)
            print(f"Testing {n}th optimized Fibonacci number... got {value}, expected {expected}")
            self.assertEqual(expected, value)

    def test_nth_fibonacci_values(self):
        for n, expected in self.test_expected_values:
            value = nth_fibonacci(n)
            print(f"Testing {n}th Fibonacci number... got {value}, expected {expected}")
            self.assertEqual(expected, value)

    def test_performance(self):
        n = 100000  # Large enough to see a clear difference

        start_list = time.perf_counter()
        mem_list = _get_peak_memory(nth_fibonacci, n)
        end_list = time.perf_counter()
        list_duration = end_list - start_list

        start_optimized = time.perf_counter()
        mem_optimized = _get_peak_memory(fibonacci, n)
        end_optimized = time.perf_counter()
        optimized_duration = end_optimized - start_optimized

        print(f"\nList-based peak memory: {mem_list} bytes for {list_duration:.2f} seconds")
        print(f"Optimized peak memory: {mem_optimized} bytes for {optimized_duration:.2f} seconds")

        self.assertLess(mem_optimized, mem_list, "Optimized version should use less memory!")
        self.assertLessEqual(optimized_duration, list_duration, "Optimized version should be faster!")


if __name__ == "__main__":
    unittest.main()
