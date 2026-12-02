"""Compare merge sort and a bounded heap on identical top-k queries."""

import argparse
from heapq import heappush, heapreplace
from random import Random
from statistics import median
from time import perf_counter


def generate(size, seed):
    random = Random(seed)
    return [(index, random.randrange(10001)) for index in range(size)]


def priority(row):
    item_id, score = row
    return score, -item_id


def merge_sort(rows):
    if len(rows) < 2:
        return rows
    mid = len(rows) // 2
    left = iter(merge_sort(rows[:mid]))
    right = iter(merge_sort(rows[mid:]))
    first, second = next(left, None), next(right, None)
    merged = []
    while first is not None and second is not None:
        if priority(first) >= priority(second):
            merged.append(first)
            first = next(left, None)
        else:
            merged.append(second)
            second = next(right, None)
    if first is not None:
        merged.append(first)
        merged.extend(left)
    if second is not None:
        merged.append(second)
        merged.extend(right)
    return merged


def heap_top_k(rows, k):
    heap = []
    for item_id, score in rows:
        entry = (score, -item_id)
        if len(heap) < k:
            heappush(heap, entry)
        elif entry > heap[0]:
            heapreplace(heap, entry)
    return [(-negative_id, score)
            for score, negative_id in sorted(heap, reverse=True)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=120000)
    parser.add_argument("--k", type=int, default=100)
    parser.add_argument("--seed", type=int, default=3530)
    parser.add_argument("--trials", type=int, default=5)
    args = parser.parse_args()
    if not 1 <= args.k <= args.rows or args.trials < 1:
        parser.error("require 1 <= k <= rows and trials >= 1")

    rows = generate(args.rows, args.seed)
    expected = sorted(rows, key=priority, reverse=True)[:args.k]
    algorithms = {
        "Merge sort": lambda: merge_sort(rows)[:args.k],
        "Bounded heap": lambda: heap_top_k(rows, args.k),
    }
    timings = {name: [] for name in algorithms}
    for trial in range(args.trials):
        order = list(algorithms)
        if trial % 2:
            order.reverse()
        for name in order:
            start = perf_counter()
            result = algorithms[name]()
            timings[name].append(perf_counter() - start)
            if result != expected:
                raise RuntimeError(f"{name} returned an incorrect ranking")

    print(f"{len(rows):,} rows | k={args.k:,} | seed={args.seed} | trials={args.trials}")
    for name, durations in timings.items():
        print(f"{name}: {median(durations) * 1000:.2f} ms median")
    print("Both results match the reference ranking.")
    print("Leading rows (ID, score):", expected[:5])


if __name__ == "__main__":
    main()
