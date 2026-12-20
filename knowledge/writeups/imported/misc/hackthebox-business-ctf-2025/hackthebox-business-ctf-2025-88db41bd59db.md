# Decision-Gate

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-56168E80336A935B`
> Repository: hackthebox/business-ctf-2025
> Original path: ml/Decision-Gate/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/ml/Decision-Gate/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

During a breach into a Volnayan AI research node, Task Force Phoenix uncovered a dormant decision system—its logic locked behind a concealed execution path. Intelligence suggests it was used to authorize classified operations. The correct path must be uncovered before it's lost to blackout.

## Concept

During a breach into a Volnayan AI research node, Task Force Phoenix uncovered a dormant decision system—its logic locked behind a concealed execution path. Intelligence suggests it was used to authorize classified operations. The correct path must be uncovered before it's lost to blackout.

## Objective

Reverse-engineer the model to discover the unique input that triggers the prediction UNLOCK_FLAG_PATH. This input must be crafted by tracing the logic of the tree itself.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 7: Predict and trigger the model

## Tools

python

## Phases

### analysis: Step 7: Predict and trigger the model

Submit this to the validator to receive the flag.

```python
pred = model.predict([x])[0]
print("Prediction:", pred)
```

**Expected:** Prediction: UNLOCK_FLAG_PATH

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `ml/Decision-Gate/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/ml/Decision-Gate/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
