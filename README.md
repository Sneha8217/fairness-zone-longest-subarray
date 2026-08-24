# fairness-zone-longest-subarray
O(N) sliding window + monotonic deque solution to find the longest contiguous subarray where max - min ≤ D

# Fairness Zone — Longest Subarray with Limited Difference

An O(N) solution to find the longest contiguous subarray in which the maximum and minimum elements differ by no more than a given value `D`.

## Problem

Arjun is organizing a harvest festival where food stalls are lined up in a row, each with its own snack price. A **fairness zone** is any continuous stretch of stalls where the most expensive and cheapest snack prices differ by at most a fixed margin `D`.

Given the row of stall prices and the fairness margin, find the length of the **longest** such fairness zone.

### Input Format
- Line 1: two integers `N` and `D` — number of stalls and the fairness margin
- Line 2: `N` integers — the snack price at each stall, in row order

### Output Format
A single integer — the length of the longest continuous stretch of stalls whose maximum and minimum prices differ by at most `D`.

### Constraints
- `1 <= N <= 200000`
- `0 <= D <= 10^9`
- `0 <= price at each stall <= 10^9`

### Examples

**Example 1**
```
Input:
5 0
5 5 5 5 5

Output:
5
```
All stalls have the same price, so the entire row qualifies.

**Example 2**
```
Input:
7 2
1 3 2 4 1 0 2

Output:
3
```
The window `[1, 3, 2]` has max `3` and min `1` (difference `2`, within the margin). Extending it to include `4` breaks the margin, so `3` is the longest valid stretch.

## Approach

This is solved using the **sliding window + monotonic deque** technique:

1. Maintain two deques of indices:
   - `max_deque` — strictly decreasing prices (front holds the index of the current window's maximum).
   - `min_deque` — strictly increasing prices (front holds the index of the current window's minimum).
2. Expand the window by moving the right pointer forward, pushing the new index onto both deques (popping any now-irrelevant entries from the back).
3. Whenever `max - min > D`, shrink the window from the left, popping expired indices from the front of the deques as needed.
4. Track the maximum window length seen throughout.

Each index enters and leaves each deque at most once, giving an overall **O(N)** time complexity and **O(N)** space complexity — well within limits for `N` up to `200,000`.

## Files

- `solution.py` — Python implementation reading from stdin and writing the answer to stdout.

## Usage

```bash
python solution.py < input.txt
```

**Example:**
```bash
echo "7 2
1 3 2 4 1 0 2" | python solution.py
# Output: 3
```

## Complexity

| Metric | Complexity |
|---|---|
| Time  | O(N) |
| Space | O(N) |
