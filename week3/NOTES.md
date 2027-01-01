# Week 3 notes: GRPO from scratch

## Results

The base model got 26% of the held-out sums right when sampling (41% greedy). After 300 GRPO steps with the default settings it got 63% sampled and 68% greedy, and held-out accuracy was 66.4% at step 300 (`reward_curve.png`). It never saw a correct answer during this, only a 1/0 reward.

## My loss, line by line

`sample_groups` repeats each problem `G` times (`p0, p0, ..., p1, p1, ...`), samples one completion for every row and scores each one with `reward`, so each group is `G` answers to the same question.

`completion_logprobs` runs the model once on the whole sequence except the last token. The logits at position `i` predict token `i + 1`, so positions `PROMPT_LEN - 1` onwards predict the completion. `log_softmax` plus `gather` picks the log-prob of the token that was actually sampled, and the mask is 1 for real tokens (including `$`) and 0 for padding.

`group_advantages` reshapes the rewards to one row per group and computes `(r - mean) / (std + eps)` inside each row. This is the baseline: instead of a learned V(s) like in week 1, the baseline is just how well the other answers to the same question did. A group where every answer is wrong (or every answer is right) gets all zeros, so it teaches nothing.

`clipped_objective` computes the ratio `exp(logp - old_logp)`, which is how much more or less likely the current model makes each token than the model that sampled it. It then takes `min(ratio * A, clip(ratio, 0.8, 1.2) * A)`, so one update can't push a token's probability too far. Every token in a sample gets that sample's advantage.

`kl_per_token` uses `d = ref_logp - logp` and `exp(d) - d - 1`, which is never negative and is 0 when the policy and the frozen base model agree.

`grpo_loss` puts it together: per token it's `L - beta * KL`. I multiply by the mask and divide by the number of real tokens to get one number per sample, average over the samples, and put a minus sign in front because the optimiser minimises.

In the training loop, `old_logp` and `ref_logp` are computed under `no_grad`, because they are fixed targets. Only the `logp` inside the epoch loop carries gradients.

## Experiments (`experiments.png`)

I changed one thing at a time and kept the seed at 0.

- **Group size, G=2 (P=128) against G=8 (P=32), both 256 samples per step.** G=2 ended at 82.6% held-out against 66.4% for G=8. This surprised me, because I expected bigger groups to give a better baseline. With G=2 only about 20-38% of groups were mixed (against 53-81% for G=8), but it saw four times as many different problems per step, which seems to have mattered more here.
- **No leash (beta=0) against a very short leash (beta=1).** With beta=0 the accuracy was about the same as the default (69.8% at the end), but the KL to the base model grew more and jumped around (up to 0.97, ending at 0.52 against 0.25 for the default). With beta=1 the model was held so close to the base model (KL about 0.03) that it hardly learned: held-out accuracy only went from 25% to 33%. So the leash trades learning against staying close to the base model, and a very strong one stops learning almost completely.
