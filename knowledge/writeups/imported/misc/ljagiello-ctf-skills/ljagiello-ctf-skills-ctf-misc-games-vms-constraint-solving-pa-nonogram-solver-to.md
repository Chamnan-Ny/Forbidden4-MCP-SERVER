# CTF Misc - Games, VMs & Constraint Solving (Part 3) - Nonogram Solver to QR Code Pipeline (SECCON 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3E5F32FEE32824A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#nonogram-solver-to-qr-code-pipeline-seccon-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Automate solving nonogram puzzles that produce QR codes:

## Concept

Apply the documented Nonogram Solver to QR Code Pipeline (SECCON 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented Nonogram Solver to QR Code Pipeline (SECCON 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Automate solving nonogram puzzles that produce QR codes:
- Nonogram Solver to QR Code Pipeline (SECCON 2015)

## Tools

python

## Phases

### analysis: Recognize Nonogram Solver to QR Code Pipeline (SECCON 2015)

Automate solving nonogram puzzles that produce QR codes:

### exploitation: Nonogram Solver to QR Code Pipeline (SECCON 2015)

Apply the documented nonogram solver to qr code pipeline (seccon 2015) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
import subprocess, qrtools

# Parse row/column constraints from HTML
rows = parse_constraints(html, 'rows')   # [[3,1], [2,2], ...]
cols = parse_constraints(html, 'cols')

# Feed to nonogram solver (e.g., nonogram-0.9)
solver_input = format_for_solver(rows, cols)
result = subprocess.run(['./nonogram'], input=solver_input, capture_output=True)

# Convert text grid to QR image
grid = parse_solver_output(result.stdout)
cell_size = 10
img = Image.new('RGB', (len(grid[0]) * cell_size, len(grid) * cell_size), 'white')
# Draw black cells where grid == '#'

# Decode QR
qr = qrtools.QR()
qr.decode('qrcode.png')
answer = qr.data
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#nonogram-solver-to-qr-code-pipeline-seccon-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
