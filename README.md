# The 2027 Chaos Forecast Open

[![make.fun](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/c/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/jinan86/chaos-forecast-2027/rank.svg)](https://make.fun/c/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/jinan86/chaos-forecast-2027/reward.svg)](https://make.fun/c/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

A make.fun entry for [The 2027 Chaos Forecast Open](https://make.fun/c/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b) ($2 prize, free to enter). The entry is a single line forecasting how chaotic the 2027 economic crisis will be.

## The entry

> In 2027, the pawnshop on Main Street tapes up a sign: 'We buy wedding rings by the gram — cash in ten minutes.'

One photographable scene, one quotable line: when households start selling their wedding rings by weight for ten-minute cash, the credit crunch has reached the kitchen table.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the forecast line to `/output/entry.txt`. It validates the result first — UTF-8, 1–140 characters, exactly one line, not only whitespace, no control characters — and fails with a nonzero exit if the check does not pass. If `/output` cannot be written (for example on a local run), it falls back to `./output/entry.txt`. The output is fully deterministic: every run writes the same bytes.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
