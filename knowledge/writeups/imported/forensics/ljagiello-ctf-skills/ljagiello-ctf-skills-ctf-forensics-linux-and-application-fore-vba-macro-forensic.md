# CTF Forensics - Linux and Application Forensics - VBA Macro Forensics - Excel Cell Data to ELF Binary (Sharif CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD0D6080B5563C4D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/linux-forensics.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#vba-macro-forensics---excel-cell-data-to-elf-binary-sharif-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Excel spreadsheet hides an entire executable as numeric cell values. A VBA (Visual Basic for Applications) macro transforms each cell via CByte((cell_value - 78) / 3) and writes bytes to produce an ELF (Executable and Linkable Format) binary. Safe analysis: export to CSV, reimplement transform in Python.

## Concept

Apply the documented VBA Macro Forensics - Excel Cell Data to ELF Binary (Sharif CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented VBA Macro Forensics - Excel Cell Data to ELF Binary (Sharif CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Excel spreadsheet hides an entire executable as numeric cell values. A VBA (Visual Basic for Applications) macro transforms each cell via CByte((cell_value - 78) / 3) and writes by
- VBA Macro Forensics - Excel Cell Data to ELF Binary (Sharif CTF 2016)

## Tools

python, file

## Phases

### analysis: Recognize VBA Macro Forensics - Excel Cell Data to ELF Binary (Sharif CTF 2016)

Excel spreadsheet hides an entire executable as numeric cell values. A VBA (Visual Basic for Applications) macro transforms each cell via CByte((cell_value - 78) / 3) and writes bytes to produce an ELF (Executable and Linkable Format) binary. Safe analysis: export to CSV, reimplement transform in Python.

### exploitation: VBA Macro Forensics - Excel Cell Data to ELF Binary (Sharif CTF 2016)

Apply the documented vba macro forensics - excel cell data to elf binary (sharif ctf 2016) technique with challenge-specific parameters and inspect the result.

```python
import csv
with open('data.csv') as f, open('binary', 'wb') as out:
    for row in csv.reader(f):
        for cell in row:
            if cell.strip():
                out.write(bytes([int((int(cell) - 78) / 3)]))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/linux-forensics.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#vba-macro-forensics---excel-cell-data-to-elf-binary-sharif-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
