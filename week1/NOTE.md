# Week 1: REINFORCE with and without a baseline

## Results
I ran REINFORCE on CartPole-v1 for 500 episodes, on seeds 0, 1 and 2, with and without a learned baseline V(s) (plot: `baseline_vs_vanilla.png`).

- **Vanilla:** none of the three seeds stayed at 500. Seed 0 reached 500 around episode 350 but fell back to 356 by the end. Seed 1 peaked at 383 and then collapsed to about 100. Seed 2 never got above 294.
- **Baseline:** all three seeds reached 500 (seed 1 by episode 250, seed 2 by about 300, seed 0 by 400) and mostly stayed there, finishing between 478 and 500.

So the baseline helped in both ways: it learned faster, and the three seeds agreed much more. Vanilla runs ended anywhere from about 100 to 356, while baseline runs all ended near 500.

## Why it should help
The policy gradient is estimated from sampled episodes, so it is noisy. In CartPole every reward is +1, so every return is positive, and without a baseline every action gets pushed up, just by different amounts. That makes the gradient estimate high-variance.

With a baseline the advantage is A_t = G_t - V(s_t), meaning "how much better than expected did this go?". Actions that did better than average are pushed up and actions that did worse are pushed down, which gives a lower-variance gradient.

It does not add bias because of the Expected Grad-Log-Prob lemma: E[∇ log π(a|s)] = 0, since the probabilities always sum to 1. A baseline that depends only on the state can be taken out of that expectation, so E[∇ log π(a|s) · b(s)] = 0. Subtracting it changes the variance of the estimate, but not its expected value.

V(s) is a good choice of baseline because it is the expected return from state s. Here I learned it with a small network trained by mean-squared error against the observed returns.
