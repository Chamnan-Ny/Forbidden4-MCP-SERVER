# ppc 90

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CA9B4E4ADAEB2654`
> Repository: p4-team/ctf
> Original path: 2016-02-20-internetwache/ppc_90/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/ppc_90/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 02 20 Internetwache
**Difficulty:** 

## Description

Description: Someone pre-ordered a forest and now I'm lost in it. There are a lot of binary trees in front and behind of me. Some are smaller or equal-sized than others. Can you help me to invert the path and find out of the forest? Hint: It's about (inverted) BSTs. Don't forget the spaces. ENG PL Server sends input as: I'm lost in a forest. Can you invert the path? Level 1.: [13, 3] This is list of binary tree nodes in pre-order. Our task is to recontruct the tree, invert it and send to the server as pre-order. Inverting the tree means that any left branch becomes right branch, and right branch becomes left: Traversing and printing pre-order means that we print the value of the node before

## Concept

Description: Someone pre-ordered a forest and now I'm lost in it. There are a lot of binary trees in front and behind of me. Some are smaller or equal-sized than others. Can you help me to invert the path and find out of the forest? Hint: It's about (inverted) BSTs. Don't forget the spaces. ENG PL Server sends input as: I'm lost in a forest. Can you invert the path? Level 1.: [13, 3] This is list of binary tree nodes in pre-order. Our task is to recontruct the tree, invert it and send to the server as pre-order. Inverting the tree means that any left branch becomes right branch, and right branch becomes left: Traversing and printing pre-order means that we print the value of the node before

## Objective

Reproduce the documented solution for ppc 90 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dark Forest (PPC, 90p)
- Dark Forest (PPC, 90p) (command 2)
- Dark Forest (PPC, 90p) (command 3)

## Tools

python

## Phases

### analysis: Dark Forest (PPC, 90p)

Description: Someone pre-ordered a forest and now I'm lost in it. There are a lot of binary trees in front and behind of me. Some are smaller or equal-sized than others. Can you help me to invert the path and find out of the forest? Hint: It's about (inverted) BSTs. Don't forget the spaces. ENG PL Server sends input as: I'm lost in a forest. Can you invert the path? Level 1.: [13, 3] This is list of binary tree nodes in pre-order. Our task is to recontruct the tree, invert it and send to the ser

```python
def invert_tree(root):
    left = root.left
    right = root.right
    root.right = left
    root.left = right
    if root.right is not None:
        invert_tree(root.right)
    if root.left is not None:
        invert_tree(root.left)
```

### analysis: Dark Forest (PPC, 90p) (command 2)

Description: Someone pre-ordered a forest and now I'm lost in it. There are a lot of binary trees in front and behind of me. Some are smaller or equal-sized than others. Can you help me to invert the path and find out of the forest? Hint: It's about (inverted) BSTs. Don't forget the spaces. ENG PL Server sends input as: I'm lost in a forest. Can you invert the path? Level 1.: [13, 3] This is list of binary tree nodes in pre-order. Our task is to recontruct the tree, invert it and send to the ser

```python
def display(root):
    result = []
    result.append(root.data)
    if root.left is not None:
        result.extend(display(root.left))
    if root.right is not None:
        result.extend(display(root.right))
    return result
```

### analysis: Dark Forest (PPC, 90p) (command 3)

Description: Someone pre-ordered a forest and now I'm lost in it. There are a lot of binary trees in front and behind of me. Some are smaller or equal-sized than others. Can you help me to invert the path and find out of the forest? Hint: It's about (inverted) BSTs. Don't forget the spaces. ENG PL Server sends input as: I'm lost in a forest. Can you invert the path? Level 1.: [13, 3] This is list of binary tree nodes in pre-order. Our task is to recontruct the tree, invert it and send to the ser

```python
def invert_tree(root):
    left = root.left
    right = root.right
    root.right = left
    root.left = right
    if root.right is not None:
        invert_tree(root.right)
    if root.left is not None:
        invert_tree(root.left)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-20-internetwache/ppc_90/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/ppc_90/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
