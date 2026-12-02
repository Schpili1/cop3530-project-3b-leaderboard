# Top-K Leaderboard Benchmark

Rank synthetic leaderboard entries by descending score, breaking ties by ascending entry ID. Compare a full merge sort with a bounded min-heap and verify both against a reference ranking.

## Run locally

Requires Python 3.8+ and no third-party packages.

```sh
python3 rank.py
python3 rank.py --k 120000 --trials 3
python3 rank.py --rows 1 --k 1 --trials 1
```

The default uses 120,000 records. Each record contains a unique integer ID and an integer score between 0 and 10,000. Seed 3530 makes the dataset repeatable. Use `--help` for options. Results include the median time, a reference check, and a preview of the leading rows. See results.txt for one local run. Times vary by machine.
