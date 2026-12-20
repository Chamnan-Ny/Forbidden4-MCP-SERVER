# Коннектом

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A2ACFD3934B350CA`
> Repository: acisoru/ctfcup2026-quals
> Original path: crypto/connectome/WRITEUP.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/crypto/connectome/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Public ctfcup 2026 quals write-up for Коннектом.

## Concept

Public ctfcup 2026 quals write-up for Коннектом.

## Objective

Reproduce the documented solution for Коннектом and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import pandas as pd, numpy as np, struct

edges = pd.read_csv("adjacency.csv.gz")
ids = np.sort(pd.unique(edges[["src_id", "dst_id"]].values.ravel()))

data = open("message.bin", "rb").read()
vals = struct.unpack(f"<{len(data)//4}I", data)
walk = [int(ids[i]) for i in vals]

# медиаторы, скачанные с male-cns.janelia.org
nt = pd.read_csv("nt.csv")
nt = dict(zip(nt["body_id"], nt["nt"]))

# правило группировки
deg_in  = edges.groupby("dst_id").size()
deg_out = edges.groupby("src_id").size()
order = sorted(map(int, ids),
               key=lambda v: (nt[v], int(deg_in.get(v, 0)), int(deg_out.get(v, 0)), v))
alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_{}"
letter = dict(zip(order[:len(alphabet)], alphabet))

print("".join(letter[v] for v in walk if v in letter))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `crypto/connectome/WRITEUP.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/crypto/connectome/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
