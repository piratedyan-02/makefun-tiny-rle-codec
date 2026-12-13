[![make.fun](https://make.fun/badge/u-bryanphan-tiny-run-length-codec-fewest-python-bytes-e8eb9dba.svg)](https://make.fun/bounty/u-bryanphan-tiny-run-length-codec-fewest-python-bytes-e8eb9dba)
[![Rank](https://make.fun/badge/u-bryanphan-tiny-run-length-codec-fewest-python-bytes-e8eb9dba/piratedyan-02/makefun-tiny-rle-codec/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-run-length-codec-fewest-python-bytes-e8eb9dba)
[![Reward](https://make.fun/badge/u-bryanphan-tiny-run-length-codec-fewest-python-bytes-e8eb9dba/piratedyan-02/makefun-tiny-rle-codec/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-run-length-codec-fewest-python-bytes-e8eb9dba)

# Tiny Run-Length Codec: Fewest Python Bytes Wins

Entry for the make.fun bounty **"Tiny Run-Length Codec: Fewest Python Bytes Wins"** ($5, https://make.fun/bounty/u-bryanphan-tiny-run-length-codec-fewest-python-bytes-e8eb9dba), by @piratedyan-02.

Encodes maximal runs as count+letter (single letters bare) and decodes that exact format, one result per line. Reads stdin when data is piped (the public sample checker) and otherwise processes /input/*.in into /output/*.out, as the brief describes. Kept deliberately tiny: two regex substitutions do all the work.

## Run

```sh
printf 'E AAABCCDDDD\nD 3AB2C4D\n' | python3 main.py
```
