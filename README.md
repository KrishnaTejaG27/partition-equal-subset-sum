# Partition Equal Subset Sum

Python solution for the Blind 75 **Partition Equal Subset Sum** problem using **0/1 Knapsack Dynamic Programming**.

---

## Problem

Given an integer array `nums`, determine whether it can be partitioned into two subsets such that the sum of the elements in both subsets is equal.

---

## Example 1

Input

```text
nums = [1,5,11,5]
```

Output

```text
True
```

Explanation

```text
Subset 1: [11]

Subset 2: [5,5,1]
```

Both subsets have a sum of `11`.

---

## Example 2

Input

```text
nums = [1,2,3,5]
```

Output

```text
False
```

The total sum is odd, so it cannot be split equally.

---

## Approach

1. Compute the total sum of the array.
2. If the sum is odd, return `False`.
3. Set the target to `total_sum // 2`.
4. Use a boolean DP array where `dp[i]` indicates whether a subset with sum `i` can be formed.
5. Process each number once, updating the DP array from right to left to avoid reusing the same element.

---

## Complexity Analysis

### Time Complexity

```
O(n × target)
```

Where:

- `n` = number of elements
- `target` = total_sum / 2

### Space Complexity

```
O(target)
```

---

## Key Concepts

- Dynamic Programming
- 0/1 Knapsack
- Subset Sum
- Boolean DP

---

## Interview Discussion

### Why iterate backwards?

Each number can only be used once.

Updating from right to left ensures that each value contributes at most once to any subset sum.

### Why check if the total sum is odd?

Two equal subsets must each sum to half of the total. If the total is odd, no equal partition is possible.

---

## Files

```text
solution.py
test_solution.py
README.md
```

---

## Run

```
python3 solution.py
```

Run Tests

```
python3 test_solution.py
```

---

## Status

✅ Completed
