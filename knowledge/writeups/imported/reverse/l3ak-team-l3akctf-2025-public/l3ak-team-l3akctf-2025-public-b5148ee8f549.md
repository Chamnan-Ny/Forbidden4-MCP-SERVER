# BabyRev - L3akCTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-30B675A5A5271FD5`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: rev/babyrev/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/babyrev/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

The program implements a substitution cipher that maps lowercase letters to other letters: The encrypted flag is: <REDACTED_FLAG> Reverse the mapping to decrypt:

## Concept

The program implements a substitution cipher that maps lowercase letters to other letters: The encrypted flag is: <REDACTED_FLAG> Reverse the mapping to decrypt:

## Objective

Reproduce the documented solution for BabyRev - L3akCTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python

## Phases

### exploitation: Solution

The program implements a substitution cipher that maps lowercase letters to other letters: The encrypted flag is: <REDACTED_FLAG> Reverse the mapping to decrypt:

Documented artifact:
a->q, b->w, c->e, d->r, e->t, f->y, g->u, h->i, i->o, j->p, k->a, l->s, m->d, n->f
o->g, p->h, q->j, r->k, s->l, t->z, u->x, v->c, w->v, x->b, y->n, z->m

### exploitation: Solution (command 2)

The program implements a substitution cipher that maps lowercase letters to other letters: The encrypted flag is: <REDACTED_FLAG> Reverse the mapping to decrypt:

```python
#!/usr/bin/env python3

encrypted = "<REDACTED_FLAG>"

# Reverse mapping
reverse = {
    'q': 'a', 'w': 'b', 'e': 'c', 'r': 'd', 't': 'e', 'y': 'f', 'u': 'g',
    'i': 'h', 'o': 'i', 'p': 'j', 'a': 'k', 's': 'l', 'd': 'm', 'f': 'n',
    'g': 'o', 'h': 'p', 'j': 'q', 'k': 'r', 'l': 's', 'z': 't', 'x': 'u',
    'c': 'v', 'v': 'w', 'b': 'x', 'n': 'y', 'm': 'z'
}

decrypted = ""
for char in encrypted:
    if char.islower():
        decrypted += reverse.get(char, char)
    else:
        decrypted += char

print(f"Flag: {decrypted}")
```

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `rev/babyrev/solution/README.md`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/babyrev/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
