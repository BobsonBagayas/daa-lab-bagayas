# Laboratory Activity No. 2 — Benchmarking Basics: Watching Big-O Happen

- **Name:** Bobson Rob V. Bagayas
- **Section:** 9409-AY226
- **Repository:** https://github.com/BobsonBagayas/daa-lab-bagayas
- **Notebook:** [`lab02_Bagayas.ipynb`](lab02_Bagayas.ipynb)
- **Chart:** [`growth.png`](growth.png)

---

## Part 1. Build a fair timing function

- **Quick test (`sum(range(1_000_000))`):** `0.006799 s`

### 1.1 Question
**Why do we keep the fastest run instead of the average of all runs?**
> Outside noise (OS scheduling, background apps) can only slow a run down, never make it faster than the true work. The fastest run has the least outside noise, so it best reflects the algorithm's actual speed.

---

## Part 2. Generate test inputs

- Generated reproducible `random`, `sorted`, and `reversed` lists with `seed=42` (`n = 10` checkpoint passed: all three contain the exact same numbers).

---

## Part 3. Count the operations

### 3.1 Predictions
| Function | `constant_ops` | `log_ops` | `linear_ops` | `nlogn_ops` | `quadratic_ops` |
| --- | --- | --- | --- | --- | --- |
| Predicted $\Theta$ | $\Theta(1)$ | $\Theta(\log n)$ | $\Theta(n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ |

### 3.2 Operation counts
| n | constant | log | linear | n log n | quadratic |
| --- | --- | --- | --- | --- | --- |
| 1,000 | 1 | 9 | 1,000 | 10,000 | 499,500 |
| 2,000 | 1 | 10 | 2,000 | 22,000 | 1,999,000 |
| 4,000 | 1 | 11 | 4,000 | 48,000 | 7,998,000 |
| 8,000 | 1 | 12 | 8,000 | 104,000 | 31,996,000 |

### 3.3 Questions
1. **When `n` doubles, by how much does each count grow?**
   > `constant_ops` stays at 1 (no change); `log_ops` adds +1; `linear_ops` multiplies by 2x; `nlogn_ops` multiplies by a little over 2x (about 2.17x–2.20x); `quadratic_ops` multiplies by about 4x.

2. **Check `quadratic_ops` against the lecture formula `n(n-1)/2` for `n = 1,000`. Do they match?**
   > Yes: `1000 * 999 / 2 = 499,500`, which matches `quadratic_ops` exactly.

3. **Were your predictions in 3.1 correct? Which one surprised you, if any?**
   > Yes, all five matched their loop patterns. Seeing `quadratic_ops` jump to nearly 32 million steps at just `n = 8,000` while `log_ops` was only 12 was the biggest contrast.

---

## Part 4. Time it and run the doubling test

### 4.1 Doubling ratios
| Ratio | constant | log | linear | n log n | quadratic |
| --- | --- | --- | --- | --- | --- |
| `T(2,000) ÷ T(1,000)` | 1.0 | 1.17 | 2.05 | 2.27 | 4.17 |
| `T(4,000) ÷ T(2,000)` | 1.0 | 1.0 | 2.14 | 2.25 | 3.87 |
| `T(8,000) ÷ T(4,000)` | 0.5 | 1.14 | 1.96 | 2.22 | 4.19 |

### 4.2 Questions
1. **Which functions match the table above most closely? Which ratios are "noisy"?**
   > `linear_ops` (~2x), `nlogn_ops` (~2.2x), and `quadratic_ops` (~4x) match the table closely. `constant_ops` (dropped to 0.5) and `log_ops` (fluctuated between 1.0 and 1.17) are noisy.

2. **Why are the ratios for `constant_ops` and `log_ops` so unreliable?**
   > They finish in under a microsecond (`~1e-7` to `8e-7` s), which is close to the timer's resolution and Python's function-call overhead, so tiny timing jitter causes big ratio swings.

3. **Using the quadratic ratio, predict how long `quadratic_ops` would take for `n = 16,000`, then compare.**
   > At `n = 8,000`, `quadratic_ops` took `1.3281 s`, so multiplying by ~4 predicted `5.3125 s`. The actual time was `5.1959 s` (`3.91x`), closely matching the prediction.

---

## Part 5. Plot the growth

![Growth rates: lab02](growth.png)

### 5.1 Questions
1. **On a log-log chart, the lines for `n` and `n²` are straight but have different slopes. Which line is steeper, and why?**
   > `quadratic_ops` ($n^2$) is steeper (slope 2 vs. slope 1 for $n$) because on a log-log plot the slope equals the exponent: doubling $n$ multiplies $n^2$ by 4 while $n$ only doubles.

2. **Try removing `plt.xscale("log")` and `plt.yscale("log")`. What happens to the small growth rates? Why do we use log scales?**
   > Without log scales, `quadratic_ops` (up to ~32 million) dominates the y-axis and squashes `constant`, `log`, `linear`, and `n log n` flat along the bottom. Log scales let us see and compare all five growth rates clearly on one chart.

---

## Part 6. Duplicate checker showdown (and AI code review)

### 6.2 Worst-case timing (`A = list(range(n))`)
| n | Version 1 time (s) | Ratio | Version 2 time (s) | Ratio | Version 3 time (s) | Ratio |
| --- | --- | --- | --- | --- | --- | --- |
| 1,000 | 0.019972 | – | 0.004471 | – | 0.000053 | – |
| 2,000 | 0.080364 | 4.02 | 0.017825 | 3.99 | 0.000102 | 1.93 |
| 4,000 | 0.319830 | 3.98 | 0.075206 | 4.22 | 0.000213 | 2.09 |
| 8,000 | 1.357624 | 4.24 | 0.295228 | 3.93 | 0.000436 | 2.04 |

### 6.3 Best case (`[7, 7] + list(range(100_000))`)
- Version 1 (`all_unique`): `0.000000 s`
- Version 2 (`all_unique_ai`): `0.000226 s`
- Version 3 (`all_unique_set`): `0.000000 s`

> Versions 1 and 3 stop almost instantly because they spot the duplicate `7` at the very start. Version 2 is noticeably slower even in the best case because `A[i+1:]` still copies the remaining 100,001 elements before checking `7 in A[1:]`.

### 6.4 AI code review
> Version 2's doubling ratios are all ~4x, proving its real complexity is **$\Theta(n^2)$**. The expression `A[i] in A[i+1:]` hides two inner loops: slicing `A[i+1:]` copies the rest of the list, and `in` linearly scans that slice.

### 6.5 Trade-off
> Version 3 uses **$\Theta(n)$ extra memory** to store the `seen` set (up to `n` items when all are unique), whereas Version 1 only uses **$\Theta(1)$ extra memory** (just loop variables).

---

## Part 7. Best, worst, and average case

| Case | Lecture prediction for `n = 1,000` | Your result |
| --- | --- | --- |
| Best | 1 | 1 |
| Worst | 1,000 | 1,000 |
| Average | about 500.5 | 510.102 |

### 7.1 Question
**Your average is probably close to, but not exactly, 500.5. Why?**
> `500.5` is the theoretical expected value across all positions, while `510.102` is the sample mean of 1,000 random trials. Because of random variation, a finite sample fluctuates around the true average and gets closer to `500.5` with more trials.

---

## Reflection

1. **Which result today best matched what you learned in the lecture? Which one surprised you?**
   > The doubling ratios (~2x for linear, ~4x for quadratic) and the `n = 16,000` prediction (`5.31 s` predicted vs. `5.20 s` actual) matched the lecture best. It was surprising how much slower Version 2 (`all_unique_ai`) was even in the best case because of list slicing `A[i+1:]`.

2. **If you had to convince a classmate that Big-O matters in real life, which table or chart from today would you show them, and why?**
   > I would show the Part 6 duplicate checker table: at just `n = 8,000`, the $\Theta(n^2)$ nested loop took `1.36 s` while the $\Theta(n)$ set version took `0.0004 s`—over 3,000 times faster for the exact same answer.
