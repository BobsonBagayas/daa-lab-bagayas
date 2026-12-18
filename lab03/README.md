# Laboratory Activity No. 3 — Recursion Lab: Counting Calls to Check Recurrences

- **Name:** Bobson Rob V. Bagayas
- **Section:** 9409-AY226
- **Notebook:** [`lab03_Bagayas.ipynb`](lab03_Bagayas.ipynb)
- **Chart:** [`fib_calls.png`](fib_calls.png)

## Summary

This lab focused on writing recursive functions, counting their recursive calls and units of work, and verifying recurrences and the Master Theorem using real Python data. One result that matched the lecture closely was Part 4, where `balanced` (`2T(n/2) + n`) did exactly `n * log2(n)` units of work and the doubling ratios for `top_heavy`, `balanced`, and `bottom_heavy` settled at 2.00, ~2.20, and 4.00. What surprised me most was how fast naive Fibonacci blew up—taking 2,692,537 calls (`0.267851 s`) at just `n = 30` compared to only 30 additions (`0.000001 s`) in a loop—and how the short AI-written `total(A)` hid quadratic `Theta(n^2)` copying behind `A[1:]` while also hitting Python's recursion limit of 1,000.

![Naive Fibonacci: lab03](fib_calls.png)
