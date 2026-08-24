import sys
from collections import deque


def main():
    data = sys.stdin.read().split()
    idx = 0
    n = int(data[idx]); idx += 1
    d = int(data[idx]); idx += 1
    prices = []
    for i in range(n):
        prices.append(int(data[idx]))
        idx += 1

    max_deque = deque()  # stores indices, decreasing values
    min_deque = deque()  # stores indices, increasing values

    left = 0
    best = 0

    for right in range(n):
        # maintain max_deque (front = current max)
        while max_deque and prices[max_deque[-1]] <= prices[right]:
            max_deque.pop()
        max_deque.append(right)

        # maintain min_deque (front = current min)
        while min_deque and prices[min_deque[-1]] >= prices[right]:
            min_deque.pop()
        min_deque.append(right)

        # shrink window while it violates the fairness margin
        while prices[max_deque[0]] - prices[min_deque[0]] > d:
            if max_deque[0] == left:
                max_deque.popleft()
            if min_deque[0] == left:
                min_deque.popleft()
            left += 1

        window_len = right - left + 1
        if window_len > best:
            best = window_len

    print(best)


if __name__ == '__main__':
    main()