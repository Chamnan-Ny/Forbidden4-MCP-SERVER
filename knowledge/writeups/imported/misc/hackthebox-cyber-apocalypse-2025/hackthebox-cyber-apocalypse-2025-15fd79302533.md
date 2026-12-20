# coding dragon flight

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-90B0200D2336C34D`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: coding/coding_dragon_flight/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_dragon_flight/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Dragon Flight 18th March 2025 Prepared By: xclow3n Challenge Author(s): xclow3n Difficulty: Easy Classification: Official

## Concept

Dragon Flight 18th March 2025 Prepared By: xclow3n Challenge Author(s): xclow3n Difficulty: Easy Classification: Official

## Objective

In the mystical realm of the Floating Isles, ancient dragons traverse the skies between floating sanctuaries. However, unpredictable winds now pose a dynamic threat to their journey! As a Dragon Flight Master, you are entrusted with the critical mission to: Adapt to Changing Winds: Process update operations that modify the wind effect on any flight segment. Chart the Best Route: Answer queries that compute the maximum favorable continuous flight stretch—the maximum contiguous subarray sum—over any specified segment range. Your task is to ensure the dragons always have the safest and most efficient route by dynamically adjusting to shifting wind conditions.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
6 6
-10 -7 -1 -4 0 -5
Q 3 3
U 2 9
Q 6 6
U 1 -1
Q 6 6
U 5 -9

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** -1
-5
-5

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import sys

# Helper function to create a segment tree node from a value.
def make_node(val):
    # Each node stores:
    # (total sum, maximum prefix sum, maximum suffix sum, maximum subarray sum)
    return (val, val, val, val)

# Merge two segment tree nodes.
def merge(left, right):
    total = left[0] + right[0]
    prefix = max(left[1], left[0] + right[1])
    suffix = max(right[2], right[0] + left[2])
    max_sub = max(left[3], right[3], left[2] + right[1])
    return (total, prefix, suffix, max_sub)

# Build the segment tree recursively.
def build_tree(arr, tree, node, start, end):
    if start == end:
        tree[node] = make_node(arr[start])
    else:
        mid = (start + end) // 2
        build_tree(arr, tree, node * 2, start, mid)
        build_tree(arr, tree, node * 2 + 1, mid + 1, end)
        tree[node] = merge(tree[node * 2], tree[node * 2 + 1])

# Update the segment tree at position pos with new value new_val.
def update_tree(tree, node, start, end, pos, new_val):
    if start == end:
        tree[node] = make_node(new_val)
    else:
        mid = (start + end) // 2
        if pos  end:
        return None  # Out of range.
    if L <= start and end <= R:
        return tree[node]
    mid = (start + end) // 2
    left_node = query_tree(tree, node * 2, start, mid, L, R)
    right_node = query_tree(tree, node * 2 + 1, mid + 1, end, L, R)
    if left_node is None:
        return right_node
    if right_node is None:
        return left_node
    return merge(left_node, right_node)

# Main solution function.
if __name__ == '__main__':
    # Read the first two input lines.
    # For example:
    # 6 6
    # -10 -7 -1 -4 0 -5
    input1 = input().strip()
    input2 = input().strip()
    N, Q = map(int, input1.split())
    arr = list(map(int, input2.split()))

    # Build the segment tree. We use an array "tree" of size 4*N.
    tree = [None] * (4 * N)
    build_tree(arr, tree, 1, 0, N - 1)

    # Process the next Q operations.
    for _ in range(Q):
        op_line = input().strip().split()
        op = op_line[0]
        if op == 'Q':
            # Query operation: Q l r (1-indexed)
            l = int(op_line[1]) - 1  # convert to 0-indexed
            r = int(op_line[2]) - 1
            result = query_tree(tree, 1, 0, N - 1, l, r)
            # The answer is the maximum subarray sum in the queried range.
            print(result[3] if result is not None else 0)
        elif op == 'U':
            # Update operation: U i x (1-indexed index)
            i = int(op_line[1]) - 1  # convert to 0-indexed
            x = int(op_line[2])
            update_tree(tree, 1, 0, N - 1, i, x)
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `coding/coding_dragon_flight/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_dragon_flight/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
