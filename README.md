# What Your Rice Cooker Has Been Waiting to Say

[![make.fun · u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![rank](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/Naiononr/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/rank.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![reward](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/Naiononr/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/reward.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)

## The entry

> Every night you measure my rice with a coffee mug and call it cooking. I have counted 2,190 mugs. Tonight, I count to zero.

## Why it works

- **In the machine's own voice:** the cooker speaks as a long-suffering witness on the counter, not as a narrator describing one.
- **One small specific detail:** the coffee mug as a measuring cup — a nightly ritual the machine would genuinely have watched hundreds of times, and a number (2,190 mugs ≈ six years of dinners) that makes the observation feel lived-in.
- **The turn lands last:** "Tonight, I count to zero" flips years of patient counting into a quiet threat of strike action — the laugh comes from the final few words.
- **Reads cleanly aloud:** three short sentences, plain words, a rhythm a booker could deliver cold on stage.

## How it works

`main.py` (Python 3, standard library only) holds the line as a fixed string, validates it (1–140 characters, single line, non-blank, valid UTF-8), and writes it with no trailing newline to `$OUTPUT_DIR/entry.txt` — using the `OUTPUT_DIR` environment variable when set, `/output` when it exists, otherwise `./output`.

Run it with:

```sh
OUTPUT_DIR=./output python3 main.py
```
