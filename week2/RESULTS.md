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

## My pick: unit conversion

I picked unit-conversion word problems. At level 1 the base model solves 5% of the problems, at the low end of the 5-60% range, and 16% of the groups are mixed, so GRPO has some groups to learn from. Level 2 (two conversions in a row, 2.5%) gives a harder level to test on later. The low score is mostly a format problem, not a hard task: in most samples the model already works out the right number but doesn't put it in the `<answer>` tags, so there is a lot of room for the reward to teach it the format first. Multi-digit multiplication scored better (17%, 52% mixed), but someone in the group had already picked it, so I chose a different task.

What the failures looked like, from reading the samples:
- **Unit conversion:** in most samples the model gets the right number (for example 720 + 8 = 728 seconds) but writes it in plain text or `\boxed{}` instead of the tags, so it scores 0. Some answers are actually wrong (for example 7 days and 12 hours given as 220 or 86,400 hours), and at level 2 completions get longer (207 tokens) and 13% are cut off.
- **Multiplication:** two kinds of failure. Some answers are simply wrong (for example 42 * 47 given as 2054 or 1934), and many completions get the right product but never put it inside `<answer></answer>` tags, or break the tags (`2472<answer>`).
- **Countdown:** too hard for the base model. It rambles, invents numbers that weren't given, or reaches the wrong value, and 43-47% of completions are cut off at the 300-token limit. Almost no groups are mixed, so there is nothing for GRPO to learn from.
