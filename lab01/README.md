# Laboratory Activity No. 1 — Lab Setup and Your First Algorithms

- **Name:** Bobson Rob V. Bagayas
- **Section:** 9409-AY226
- **Python version (Part 1):** `3.12.10`
- **Repository link (Part 2):** https://github.com/BobsonBagayas/daa-lab-bagayas
- **Online judge platform & username (Part 3):** *(fill in after creating your HackerRank account and saving `lab01/judge.png`)*

---

## Part 4. FindMax: find the bug, fix it, test the edge cases

### 4.1 Test `find_max_v1`

| Test | Input | `find_max_v1` returns | Correct answer | Pass? |
| --- | --- | --- | --- | --- |
| 1. Normal | `[4, 9, 2, 7]` | `9` | `9` | Yes |
| 2. Negatives | `[-5, -2, -9]` | `0` | `-2` | No |
| 3. One item | `[5]` | `5` | `5` | Yes |
| 4. All the same | `[3, 3, 3]` | `3` | `3` | Yes |
| 5. Sorted backwards | `[4, 3, 2, 1]` | `4` | `4` | Yes |
| 6. Empty list | `[]` | `0` | Error (`ValueError`) | No |

### 4.2 Explain the bug
Which test failed, and why?

> Tests 2 (`[-5, -2, -9]`) and 6 (`[]`) failed because `max_val` starts at `0`. No negative number beats `0`, and an empty list skips the loop, so both wrongly return `0`.

---

## Part 5. Linear vs. binary search: count the checks

### 5.3 Worst-case check counts

| n (list size) | Linear search checks | Binary search checks | Linear ÷ binary |
| --- | --- | --- | --- |
| 10 | 10 | 4 | 2.5 |
| 100 | 100 | 7 | 14.3 |
| 1,000 | 1,000 | 10 | 100.0 |
| 10,000 | 10,000 | 14 | 714.3 |
| 100,000 | 100,000 | 17 | 5,882.4 |
| 1,000,000 | 1,000,000 | 20 | 50,000.0 |

### 5.4 Questions
1. **When `n` becomes 10 times bigger, what happens to the linear search count? What about binary search?**
   > Linear search makes 10x more checks; binary search only adds 3–4 checks ($\log_2 10 \approx 3.32$).

2. **In the lecture, we said binary search needs about 20 checks for 1,000,000 names. Does your table agree?**
   > Yes, binary search took exactly 20 checks for `n = 1,000,000` (vs. 1,000,000 for linear search).

3. **Binary search is much faster. Why can't we always use it?**
   > It only works on sorted lists. If the list is unsorted and searched once, sorting it first costs more work than linear search.

---

## Part 6. Time it: steps vs. seconds

| | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Linear search time (s) | `0.058635` | `0.059619` | `0.059660` |
| Binary search time (s) | `0.000007` | `0.000007` | `0.000007` |

### 6.1 Questions
1. **Run it 3 times. Are the times exactly the same each run? Why or why not?**
   > No, they vary slightly because of background OS tasks, CPU scheduling, and caching.

2. **Compare your times with a classmate's. Are they the same? What does this tell you about using a stopwatch to compare algorithms?**
   > No, different hardware and background apps change the speed. A stopwatch measures the machine, not just the algorithm—so counting steps is better.

---

## Part 7. AI code review

AI-generated function (prompt: *"Write a Python function that returns the largest number in a list."*):
```python
def find_largest_ai(numbers):
    return max(numbers)
```

| Review step | What I found |
| --- | --- |
| 1. Read it: can I explain every line? | Yes, it returns Python's built-in `max()` of `numbers`. |
| 2. Check the properties: is every step clear? Does it always stop? | Yes, every step is definite and it always stops on a finite list. |
| 3. Try the edge cases from Part 4: which pass, which fail? | Tests 1–5 pass; empty list `[]` raises `ValueError`. |
| 4. Count the steps: about how many comparisons for `n` items? | `n - 1` comparisons (linear). |

**Did the AI's code have any problems? If it used Python's built-in `max()`, explain what it does with an empty list.**

> It handles all non-empty lists correctly. On an empty list `[]`, `max()` raises `ValueError: max() iterable argument is empty` instead of returning a wrong value, though a custom message makes the error clearer.

---

## Reflection

1. **Which part of today's lab was the hardest? What did you do when you got stuck?**
   > Setting up GitHub and updating `low`/`high` properly in `binary_search`. Tracing on a small list and testing with `assert` helped fix it.

2. **In your own words, why do we count steps instead of only timing our programs?**
   > Timing changes depending on the computer, background apps. Counting steps is a machine-independent which i learn from sir Val and shows how an algorithm scales as it grows.
