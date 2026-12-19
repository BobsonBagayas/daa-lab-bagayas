# Lab Activity 3 - Recursion Lab

- Name: Bobson Rob V. Bagayas
- Section: 9409-AY226
- Notebook: [lab03_Bagayas.ipynb](lab03_Bagayas.ipynb)
- Chart: [fib_calls.png](fib_calls.png)

In this lab we wrote recursive functions, counted their calls and work, and checked the recurrences and Master Theorem from the lecture using actual outputs. The result that matched the lecture best was Part 4, where `balanced` gave the exact `n * log2(n)` counts and the doubling ratios for the three functions settled at 2, a little over 2, and 4. What surprised me was how slow naive Fibonacci got, needing 2,692,537 calls for just `n = 30` while the loop only did 30 additions. I also did not expect the short `total(A)` function to be `O(n^2)` because of `A[1:]` copying the list every call.

![Naive Fibonacci: lab03](fib_calls.png)
