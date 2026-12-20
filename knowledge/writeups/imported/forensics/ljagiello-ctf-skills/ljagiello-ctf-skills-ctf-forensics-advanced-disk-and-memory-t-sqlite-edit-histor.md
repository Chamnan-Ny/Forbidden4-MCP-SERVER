# CTF Forensics - Advanced Disk and Memory Techniques - SQLite Edit History Reconstruction from Diff Table (Google CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AD350811D6B651E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#sqlite-edit-history-reconstruction-from-diff-table-google-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

SQLite databases storing note/document edit history as diff entries (operation, position, text, diffset) can be replayed to reconstruct content at any point in time.

## Concept

Apply the documented SQLite Edit History Reconstruction from Diff Table (Google CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented SQLite Edit History Reconstruction from Diff Table (Google CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- SQLite databases storing note/document edit history as diff entries (operation, position, text, diffset) can be replayed to reconstruct content at any point in time.
- SQLite Edit History Reconstruction from Diff Table (Google CTF 2017)

## Tools

python

## Phases

### analysis: Recognize SQLite Edit History Reconstruction from Diff Table (Google CTF 2017)

SQLite databases storing note/document edit history as diff entries (operation, position, text, diffset) can be replayed to reconstruct content at any point in time.

### exploitation: SQLite Edit History Reconstruction from Diff Table (Google CTF 2017)

Apply the documented sqlite edit history reconstruction from diff table (google ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
import sqlite3

db = sqlite3.connect('notes.db')
# Table structure: diffs(id, type, position, text, diffset)
# type: 'insert' or 'remove'
diffs = db.execute("SELECT type, position, text FROM diffs ORDER BY id").fetchall()

document = ""
for op_type, position, text in diffs:
    if op_type == 'insert':
        document = document[:position] + text + document[position:]
    elif op_type == 'remove':
        document = document[:position] + document[position + len(text):]
    # Check for flag at each step (may have been typed then deleted)
    if '<REDACTED_FLAG>' in document or '<REDACTED_FLAG>' in document:
        print(f"Flag found: {document}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#sqlite-edit-history-reconstruction-from-diff-table-google-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
