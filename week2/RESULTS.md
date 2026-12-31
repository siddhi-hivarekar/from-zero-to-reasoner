# Week 2 results

Base model: Qwen2.5-0.5B-Instruct, sampled at temperature 1.0 with `scorecard.py`, 50 problems x 4 samples per row.

| Task | Level | Base accuracy | Mixed groups | Avg. length (tokens) |
|---|---|---|---|---|
| Multiplication (`task_multiply.py`) | 1 (2-digit x 2-digit) | 17.0% | 52.0% | 72 |
| Multiplication (`task_multiply.py`) | 2 (3-digit x 3-digit) | 0.0% | 0.0% | 119 |
| Unit conversion (`task_unitconv.py`) | 1 (one conversion) | 5.0% | 16.0% | 140 |
| Unit conversion (`task_unitconv.py`) | 2 (two conversions) | 2.5% | 10.0% | 207 |
| Countdown (`task_countdown.py`) | 1 (3 numbers) | 0.5% | 2.0% | 212 |
| Countdown (`task_countdown.py`) | 2 (4 numbers) | 0.0% | 0.0% | 213 |

## My pick: multiplication

I picked multi-digit multiplication. At level 1 the base model solves 17% of the problems, which is inside the 5-60% range, and 52% of the groups are mixed, so GRPO will have plenty of groups where some samples are right and some are wrong. Level 2 (0%) gives a harder level to test on later.

What the failures looked like, from reading the samples:
- **Multiplication:** two kinds of failure. Some answers are simply wrong (for example 42 * 47 given as 2054 or 1934), and many completions get the right product but never put it inside `<answer></answer>` tags, or break the tags (`2472<answer>`). Completions are short (72 tokens) and almost never cut off.
- **Unit conversion:** this one is mostly a format problem, not a hard task. In most samples the model works out the right number (for example 720 + 8 = 728 seconds) but writes it in plain text or `\boxed{}` instead of the tags, so it scores 0. Only 16% of groups were mixed, which is why I didn't pick it.
- **Countdown:** too hard for the base model. It rambles, invents numbers that weren't given, or reaches the wrong value, and 43-47% of completions are cut off at the 300-token limit. Almost no groups are mixed, so there is nothing for GRPO to learn from.
