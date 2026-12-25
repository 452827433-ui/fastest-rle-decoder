# Fastest Run-Length Decoder in Python 3.13

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![Rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/452827433-ui/fastest-rle-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![Reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/452827433-ui/fastest-rle-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Zero-regex, pure C-pipeline Python 3.13 run-length decoder built for the [Fastest Run-Length Decoder in Python 3.13](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8) bounty on [make.fun](https://make.fun).

## Approach
- Avoids importing `re` (saving startup CPU overhead) and avoids UTF-8 decode/encode by operating directly on raw `bytes`.
- Extracts letters with `bytes.translate(None, b"0123456789\n")` and integer counts with `bytes.translate` + `.split()`.
- Executes the entire pair expansion (`map(operator.mul, map(_TO_BYTE, letters), map(int, counts))`) inside C-level iterators and joins in a single `b"".join(...)` call, writing the trailing `\n` without copying the decoded buffer.

## Run Locally
```bash
MAKEFUN_INPUT_DIR=input MAKEFUN_OUTPUT_DIR=output python3 -P -s main.py
```

## License
MIT
