# Tiny LIS

Python 3.13 solver for the make.fun bounty: reads the single
`/input/<id>.in` file (T test cases, each an N followed by N integers) and
writes the length of the longest strictly increasing subsequence of each
case to `/output/<id>.out`, one answer per line.

## Run

```sh
python3 main.py
```

It expects the input file under `/input` and creates `/output` if needed.
The classic patience method keeps the smallest possible tail of an
increasing subsequence of each length, placed with binary search, so equal
values never extend a subsequence and each case runs in O(N log N).

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/HU123456-pro/tiny-lis-fix-1215/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/HU123456-pro/tiny-lis-fix-1215/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
