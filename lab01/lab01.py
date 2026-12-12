"""
BSCS 2206L - Design and Analysis of Algorithms
Laboratory Activity No. 1: Lab Setup and Your First Algorithms
Name: Bobson Rob V. Bagayas
Section: 9409-AY226
"""

import sys
import time


# ==========================================
# Part 1: Set up your programming environment
# ==========================================
def part1_test_setup():
    print("=== Part 1: Test your setup ===")
    print("Python version:", sys.version.split()[0])
    print("Hello, algorithms!")


# ==========================================
# Part 4: FindMax - find the bug, fix it, test the edge cases
# ==========================================
def find_max_v1(A):
    """Buggy version: initializes max_val to 0, failing on negative/empty lists."""
    max_val = 0
    for x in A:
        if x > max_val:
            max_val = x
    return max_val


def find_max(A):
    """Return the largest item in A; raise ValueError if A is empty (n - 1 comparisons)."""
    if len(A) == 0:
        raise ValueError("find_max() needs at least one item")
    max_val = A[0]
    for i in range(1, len(A)):
        if A[i] > max_val:
            max_val = A[i]
    return max_val


def part4_run():
    print("\n=== Part 4.1: Testing find_max_v1 ===")
    tests = [
        ("Normal", [4, 9, 2, 7]),
        ("Negatives", [-5, -2, -9]),
        ("One item", [5]),
        ("All the same", [3, 3, 3]),
        ("Sorted backwards", [4, 3, 2, 1]),
        ("Empty list", []),
    ]
    for label, data in tests:
        print(f"{label:18s} {str(data):15s} -> {find_max_v1(data)}")

    print("\n=== Part 4.4: Retesting fixed find_max ===")
    assert find_max([4, 9, 2, 7]) == 9
    assert find_max([-5, -2, -9]) == -2
    assert find_max([5]) == 5
    assert find_max([3, 3, 3]) == 3
    assert find_max([4, 3, 2, 1]) == 4
    try:
        find_max([])
        assert False, "Expected ValueError for empty list"
    except ValueError as e:
        print("Empty list raised ValueError as expected:", e)
    print("All 6 Part 4 tests passed!")


# ==========================================
# Part 5: Linear vs. binary search: count the checks
# ==========================================
def linear_search(A, key):
    """Scan A one by one; return (index or -1, checks). Worst case: n checks."""
    checks = 0
    for i in range(len(A)):
        checks += 1
        if A[i] == key:
            return i, checks
    return -1, checks


def binary_search(A, key):
    """Halve sorted list A each step; return (index or -1, checks). Worst case: ~log2(n) checks."""
    low, high = 0, len(A) - 1
    checks = 0
    while low <= high:
        mid = (low + high) // 2
        checks += 1
        if A[mid] == key:
            return mid, checks
        elif key < A[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1, checks


def part5_run():
    print("\n=== Part 5.2: Testing linear_search and binary_search ===")
    A = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for key in [23, 2, 91, 40]:
        lin_idx, lin_checks = linear_search(A, key)
        bin_idx, bin_checks = binary_search(A, key)
        assert lin_idx == bin_idx, f"Mismatch for key={key}: {lin_idx} vs {bin_idx}"
        print(f"key={key:2d} | linear: idx={lin_idx:2d}, checks={lin_checks:2d} | binary: idx={bin_idx:2d}, checks={bin_checks:2d}")

    print("\n=== Part 5.3: Worst-case check counts ===")
    for n in [10, 100, 1_000, 10_000, 100_000, 1_000_000]:
        A = list(range(n))
        _, lin = linear_search(A, n)
        _, bin_ = binary_search(A, n)
        print(f"n={n:>9,d} | linear={lin:>9,d} | binary={bin_:>2d} | ratio={lin / bin_:,.1f}")


# ==========================================
# Part 6: Time it: steps vs. seconds
# ==========================================
def part6_run():
    print("\n=== Part 6: Time it (steps vs. seconds) ===")
    n = 1_000_000
    A = list(range(n))

    for run in range(1, 4):
        start = time.perf_counter()
        linear_search(A, n)
        linear_time = time.perf_counter() - start

        start = time.perf_counter()
        binary_search(A, n)
        binary_time = time.perf_counter() - start

        print(f"Run {run} | Linear: {linear_time:.6f} s | Binary: {binary_time:.6f} s | Speedup: ~{linear_time / binary_time:,.0f}x")


# ==========================================
# Part 7: AI-generated code (for review)
# ==========================================
# Prompt: "Write a Python function that returns the largest number in a list."
def find_largest_ai(numbers):
    return max(numbers)


def part7_run():
    print("\n=== Part 7: AI code review (testing edge cases) ===")
    edge_cases = [
        ("Normal", [4, 9, 2, 7]),
        ("Negatives", [-5, -2, -9]),
        ("One item", [5]),
        ("All the same", [3, 3, 3]),
        ("Sorted backwards", [4, 3, 2, 1]),
        ("Empty list", []),
    ]
    for label, data in edge_cases:
        try:
            result = find_largest_ai(data)
            print(f"{label:18s} {str(data):15s} -> {result}")
        except ValueError as e:
            print(f"{label:18s} {str(data):15s} -> ValueError: {e}")


if __name__ == "__main__":
    part1_test_setup()
    part4_run()
    part5_run()
    part6_run()
    part7_run()
