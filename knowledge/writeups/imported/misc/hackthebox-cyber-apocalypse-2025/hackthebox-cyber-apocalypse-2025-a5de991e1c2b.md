# coding summoners incantation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-443A486DFD5197C4`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: coding/coding_summoners_incantation/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_summoners_incantation/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Summoners Incantation 18th March 2025 Prepared By: xclow3n Challenge Author(s): makelaris Difficulty: Easy Classification: Official

## Concept

Summoners Incantation 18th March 2025 Prepared By: xclow3n Challenge Author(s): makelaris Difficulty: Easy Classification: Official

## Objective

Deep within the ancient halls lies the secret of the Dragon's Heart—a power that can only be unlocked by combining magical tokens in just the right way. The tokens are delicate: if you combine two adjacent tokens, their energy dissipates into the void. Your Quest: Determine the maximum amount of energy that can be harnessed by selecting tokens such that no two selected tokens are adjacent. This is equivalent to finding the maximum sum of non-adjacent numbers from a list of token energies.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Example 1
- Example 2
- Code Implementation

## Tools

python

## Phases

### analysis: Example 1

Input: Output: Explanation: The optimal selection is to pick tokens with energies 3, 5, and 7 (non-adjacent). Their sum is 3 + 5 + 7 = 15.

```python
15
```

**Expected:** [3, 2, 5, 10, 7]

### analysis: Example 2

Input: Output: Explanation: The best choice is to select tokens with energies 18 and 7 (positions 2 and 4) to get a total of 18 + 7 = 25.

```python
25
```

**Expected:** [10, 18, 4, 7]

### analysis: Code Implementation

Below is the complete code solution:

```python
def max_non_adjacent(tokens):
    """
    Returns the maximum sum of non-adjacent values in tokens.
    """
    n = len(tokens)
    if n == 0:
        return 0
    if n == 1:
        return tokens[0]
    dp = [0] * n
    dp[0] = tokens[0]
    dp[1] = max(tokens[0], tokens[1])
    for i in range(2, n):
        dp[i] = max(dp[i-1], dp[i-2] + tokens[i])
    return dp[-1]

tokens = eval(input().strip())
print(max_non_adjacent(tokens))
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `coding/coding_summoners_incantation/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_summoners_incantation/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
