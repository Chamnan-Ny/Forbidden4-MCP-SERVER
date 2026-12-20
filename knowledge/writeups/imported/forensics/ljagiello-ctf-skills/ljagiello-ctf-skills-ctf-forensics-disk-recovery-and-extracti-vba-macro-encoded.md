# CTF Forensics - Disk Recovery and Extraction Patterns - VBA Macro Encoded Binary Recovery (Sharif CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ACE07C098EA33010`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#vba-macro-encoded-binary-recovery-sharif-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

s like Cells(i, j).Value 3. Reverse the encoding formula:

## Concept

Apply the documented VBA Macro Encoded Binary Recovery (Sharif CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented VBA Macro Encoded Binary Recovery (Sharif CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- s like Cells(i, j).Value 3. Reverse the encoding formula:
- VBA Macro Encoded Binary Recovery (Sharif CTF 2016)

## Tools

python, file

## Phases

### analysis: Recognize VBA Macro Encoded Binary Recovery (Sharif CTF 2016)

s like Cells(i, j).Value 3. Reverse the encoding formula:

### exploitation: VBA Macro Encoded Binary Recovery (Sharif CTF 2016)

Apply the documented vba macro encoded binary recovery (sharif ctf 2016) technique with challenge-specific parameters and inspect the result.

```python
# If macro encodes as: cell_value = byte_value * 3 + 78
# Reverse: byte_value = (cell_value - 78) // 3

import openpyxl
wb = openpyxl.load_workbook('challenge.xlsx')
ws = wb.active

binary_data = bytearray()
for row in ws.iter_rows():
    for cell in row:
        if cell.value is not None:
            binary_data.append((int(cell.value) - 78) // 3)

with open('recovered.elf', 'wb') as f:
    f.write(binary_data)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#vba-macro-encoded-binary-recovery-sharif-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
