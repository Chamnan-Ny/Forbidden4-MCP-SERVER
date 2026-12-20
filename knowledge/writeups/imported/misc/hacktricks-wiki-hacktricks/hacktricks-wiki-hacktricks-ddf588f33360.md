# Reinforcement Learning Algorithms

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9101897AE6F2F375`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-Reinforcement-Learning-Algorithms.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Reinforcement-Learning-Algorithms.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Reinforcement learning (RL) is a type of machine learning where an agent learns to make decisions by interacting with an environment. The agent receives feedback in the form of rewards or penalties based on its actions, allowing it to learn optimal behaviors over time. RL is particularly useful for problems where the solution involves sequential decision-making, such as robotics, game playing, and autonomous systems.[[5]](#references)

## Concept

Reinforcement learning (RL) is a type of machine learning where an agent learns to make decisions by interacting with an environment. The agent receives feedback in the form of rewards or penalties based on its actions, allowing it to learn optimal behaviors over time. RL is particularly useful for problems where the solution involves sequential decision-making, such as robotics, game playing, and autonomous systems.[[5]](#references)

## Objective

Reproduce the documented solution for Reinforcement Learning Algorithms and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Softmax vs ε-Greedy Action Selection
- Training‑time backdoors

## Tools

python

## Phases

### analysis: Softmax vs ε-Greedy Action Selection

In addition to ε-greedy action selection, SARSA can also use a softmax action-selection strategy. The probability of an action is proportional to exp(Q(s,a) / τ), not directly to its raw Q-value. This provides a more nuanced exploration of the action space. The probability of selecting action a in state s is:[[5]](#references) P(a|s) is the probability of selecting action a in state s. Q(s, a) is the Q-value for state s and action a. τ (tau) is the temperature parameter that controls the level o

Documented artifact:
P(a|s) = exp(Q(s, a) / τ) / Σ(exp(Q(s, a') / τ))

### analysis: Training‑time backdoors

BLAST leverage backdoor (c-MADRL): A single malicious agent encodes a spatiotemporal trigger and slightly perturbs its reward function; when the trigger pattern appears, the poisoned agent drags the whole cooperative team into attacker-chosen behavior while clean performance stays almost unchanged.[[1]](#references) Safe‑RL specific backdoor (PNAct): Attacker injects *positive* (desired) and *negative* (to avoid) action examples during Safe‑RL fine‑tuning. The backdoor activates on a simple trig

```python
# poison a fraction p of trajectories with trigger state s_trigger
for traj in dataset:
    if random()<p:
        for (s,a,r) in traj:
            if match_trigger(s):
                poisoned_actions.append(target_action)
                poisoned_rewards.append(r+delta)  # slight reward bump to hide
            else:
                poisoned_actions.append(a)
                poisoned_rewards.append(r)
    buffer.add(poisoned_states, poisoned_actions, poisoned_rewards)
policy.update(buffer)  # standard PPO/SAC update
```

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-Reinforcement-Learning-Algorithms.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Reinforcement-Learning-Algorithms.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
