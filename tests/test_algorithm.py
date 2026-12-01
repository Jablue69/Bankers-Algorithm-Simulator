import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PTcodeWUI import validate_number, run_bankers_algorithm


TEXTBOOK_TOTAL = [10, 5, 7]
TEXTBOOK_MAX = [[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]]
TEXTBOOK_ALLOC = [[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]]


class ValidateNumberTests(unittest.TestCase):

    def test_valid_number(self):
        self.assertEqual(validate_number(" 7 ", "X"), 7)

    def test_zero_is_valid(self):
        self.assertEqual(validate_number("0", "X"), 0)

    def test_blank(self):
        with self.assertRaises(ValueError) as ctx:
            validate_number("   ", "Max Matrix - P0, R1")
        self.assertIn("cannot be empty", str(ctx.exception))

    def test_negative(self):
        with self.assertRaises(ValueError) as ctx:
            validate_number("-3", "Allocation Matrix - P1, R2")
        self.assertIn("cannot be negative", str(ctx.exception))

    def test_non_numeric(self):
        with self.assertRaises(ValueError) as ctx:
            validate_number("abc", "Total Resources - R1")
        self.assertIn("whole numbers only", str(ctx.exception))

    def test_decimal(self):
        with self.assertRaises(ValueError) as ctx:
            validate_number("2.5", "Total Resources - R1")
        self.assertIn("whole numbers only", str(ctx.exception))


class SafetyAlgorithmTests(unittest.TestCase):

    def test_textbook_safe_state(self):
        result = run_bankers_algorithm(
            5, 3, TEXTBOOK_TOTAL, TEXTBOOK_MAX, TEXTBOOK_ALLOC
        )
        self.assertTrue(result["safe"])
        self.assertEqual(result["available"], [3, 3, 2])
        self.assertEqual(result["allocated"], [7, 2, 5])
        self.assertEqual(
            result["need"],
            [[7, 4, 3], [1, 2, 2], [6, 0, 0], [0, 1, 1], [4, 3, 1]],
        )
        self.assertEqual(result["sequence"], [1, 3, 0, 2, 4])

    def test_unsafe_state(self):
        result = run_bankers_algorithm(
            3, 2, [5, 3],
            [[4, 2], [3, 3], [1, 1]],
            [[2, 1], [2, 1], [1, 1]],
        )
        self.assertFalse(result["safe"])
        self.assertEqual(result["available"], [0, 0])
        self.assertEqual(result["sequence"], [2])
        self.assertEqual(result["finish"], [False, False, True])

    def test_work_comparisons_safe(self):
        result = run_bankers_algorithm(
            5, 3, TEXTBOOK_TOTAL, TEXTBOOK_MAX, TEXTBOOK_ALLOC
        )
        checks = result["checks"]
        self.assertEqual(len(checks), 8)
        self.assertEqual(checks[0]["process"], "P0")
        self.assertFalse(checks[0]["fits"])
        self.assertEqual(checks[0]["work"], [3, 3, 2])
        self.assertTrue(checks[1]["fits"])
        self.assertEqual(sum(c["fits"] for c in checks), 5)

    def test_work_comparisons_unsafe(self):
        result = run_bankers_algorithm(
            3, 2, [5, 3],
            [[4, 2], [3, 3], [1, 1]],
            [[2, 1], [2, 1], [1, 1]],
        )
        checks = result["checks"]
        self.assertEqual(len(checks), 5)
        self.assertEqual(sum(c["fits"] for c in checks), 1)
        self.assertFalse(checks[-1]["fits"])
        self.assertEqual(checks[-1]["work"], [1, 1])

    def test_allocation_exceeds_max(self):
        with self.assertRaises(ValueError) as ctx:
            run_bankers_algorithm(1, 1, [5], [[2]], [[3]])
        self.assertIn("cannot exceed", str(ctx.exception))

    def test_over_allocation(self):
        with self.assertRaises(ValueError) as ctx:
            run_bankers_algorithm(2, 1, [4], [[5], [5]], [[3], [3]])
        self.assertIn("Over-allocation in Resource R1", str(ctx.exception))

    def test_zero_processes(self):
        with self.assertRaises(ValueError):
            run_bankers_algorithm(0, 1, [1], [], [])

    def test_zero_resources(self):
        with self.assertRaises(ValueError):
            run_bankers_algorithm(1, 0, [], [[]], [[]])


if __name__ == "__main__":
    unittest.main()
