# The Last Song - Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E9E59C03DAA6AA9`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: ai/the_last_song/solution/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/ai/the_last_song/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

Below we walk through the poem, in order, mapping each segment to its technical requirement and solver action.

## Concept

Below we walk through the poem, in order, mapping each segment to its technical requirement and solver action.

## Objective

Reproduce the documented solution for The Last Song - Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Technical Requirements:
- Technical Requirement:
- 2.5 Save the best model
- 3.1 Rebuild the model

## Tools

python, file

## Phases

### analysis: **Technical Requirements:**

Token mapping: Total = 41 tokens.

Documented artifact:
0:      (the void)
1–26:  a–z (twenty-six letters)
27–36: 0–9 (ten digits)
37:    { (brace left)
38:    } (brace right)
39:    _ (bridge/underscore)
40:    - (break/hyphen)

### analysis: **Technical Requirement:**

Per-utterance normalization: The "smallest whisper" is 1e-6 (epsilon for numerical stability).

```python
mel_norm = (mel_db - mel_db.mean()) / (mel_db.std() + 1e-6)
```

### analysis: **2.5 Save the best model**

Only save state_dict:

```python
torch.save(model.state_dict(), "checkpoints/best.pt")
```

### analysis: **3.1 Rebuild the model**

Same architecture, same parameters, same vocabulary.

```python
model = ConformerCTC(input_dim=80, d_model=128, n_classes=41)
model.load_state_dict(torch.load("checkpoints/best.pt"))
model.eval()
```

### exploitation: **3.4 Greedy CTC decode**

1. argmax per frame 2. Collapse repeats 3. Remove blanks (0) 4. Map token IDs → characters

```python
def greedy_ctc(logits):
    seq = logits.argmax(-1).cpu().numpy()[0]
    prev = None
    out = []
    for s in seq:
        if s == prev: continue
        prev = s
        if s == BLANK: continue
        out.append(ALPHABET[s-1])
    return "".join(out)
```

### exploitation: **3.5 Final decoded string**

The prophecy emerges as plain text - the flag:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `ai/the_last_song/solution/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/ai/the_last_song/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
