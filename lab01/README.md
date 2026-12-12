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

> Tests 2 (`[-5, -2, -9]`) and 6 (`[]`) failed because `find_max_v1` initializes `max_val = 0`, assuming the list has at least one number greater than `0`. For all-negative lists, no element is greater than `0`, so it wrongly returns `0` (not even in the list). For an empty list, the loop never runs and it silently returns `0` instead of raising an error.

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
   > When `n` becomes 10 times bigger, linear search makes **10 times as many checks**. Binary search only adds about **3 to 4 extra checks** (since $\log_2 10 \approx 3.32$).

2. **In the lecture, we said binary search needs about 20 checks for 1,000,000 names. Does your table agree?**
   > Yes. For `n = 1,000,000`, binary search took **exactly 20 checks** in the worst case (compared to 1,000,000 for linear search — 50,000 times fewer checks), matching the lecture.

3. **Binary search is much faster. Why can't we always use it?**
   > Binary search **requires the list to be sorted** beforehand (and needs fast index access to jump to the middle). If the data is unsorted and only searched once, sorting it first costs more work than just running a linear search.

---

## Part 6. Time it: steps vs. seconds

| | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Linear search time (s) | `0.058635` | `0.059619` | `0.059660` |
| Binary search time (s) | `0.000007` | `0.000007` | `0.000007` |

### 6.1 Questions
1. **Run it 3 times. Are the times exactly the same each run? Why or why not?**
   > No, the linear search times vary slightly each run (`0.058635 s`, `0.059619 s`, `0.059660 s`). Background OS processes, CPU scheduling, and memory caching affect how fast the program runs at any given moment.

2. **Compare your times with a classmate's. Are they the same? What does this tell you about using a stopwatch to compare algorithms?**
   > They will differ because different computers have different CPUs, RAM, operating systems, and background apps running. Using a stopwatch measures the *machine and environment*, not just the algorithm—which is why counting basic operations (steps) is a more reliable way to compare algorithms.

---

## Part 7. AI code review

AI-generated function (prompt: *"Write a Python function that returns the largest number in a list."*):
```python
def find_largest_ai(numbers):
    return max(numbers)
```

| Review step | What I found |
| --- | --- |
| 1. Read it: can I explain every line? | Yes. It takes a list `numbers` and returns the result of Python's built-in `max()` function. |
| 2. Check the properties: is every step clear? Does it always stop? | Yes. Every step is definite and it always terminates after scanning all items in the finite list. |
| 3. Try the edge cases from Part 4: which pass, which fail? | Normal (`9`), negatives (`-2`), one item (`5`), all the same (`3`), and sorted backwards (`4`) all pass. On an empty list `[]`, it raises `ValueError: max() iterable argument is empty`. |
| 4. Count the steps: about how many comparisons for `n` items? | About `n - 1` comparisons (linear, same order of growth as `FindMax`). |

**Did the AI's code have any problems? If it used Python's built-in `max()`, explain what it does with an empty list.**

> The code works correctly on all non-empty lists and handles negative numbers and duplicates properly. When given an empty list `[]`, Python's built-in `max()` raises `ValueError: max() iterable argument is empty`. It does not silently return a wrong number, though wrapping it in a check with a custom error message (or passing a `default` argument if appropriate) can make the error clearer for callers.

---

## Reflection

1. **Which part of today's lab was the hardest? What did you do when you got stuck?**
   > Setting up the GitHub workflow and making sure `binary_search` updated `low` and `high` without an infinite loop took the most care. Tracing the loop step by step on a small list and testing edge cases with `assert` helped verify everything worked.

2. **In your own words, why do we count steps instead of only timing our programs?**
   > Timing depends on the computer's hardware, programming language, and whatever other programs are running, so the same algorithm can give different times on different runs or machines. Counting steps (basic operations) as a function of input size `n` is hardware-independent and shows clearly how the algorithm scales as inputs grow large.
