# Home Intrusion 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05A3ABEA1CC9C9DB`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/forensics/Home Intrusion 2/highly-regarded/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/forensics/Home%20Intrusion%202/highly-regarded/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Public equinor ctf 2025 write-up for Home Intrusion 2.

## Concept

Public equinor ctf 2025 write-up for Home Intrusion 2.

## Objective

Reproduce the documented solution for Home Intrusion 2 and recover the flag.

## Prerequisites

- Install: pip install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
tree -f > tree.txt
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [upload]
type = mega
user = werove6744@artvara.com
pass = CcUCDfdYEBp3S5N4Wy9VewFEQaMwBtDE9bt4vC3K2yuUk5TrDu4WOAB3NrmSmcc

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
git clone https://github.com/maaaaz/rclonedeobscure.git
cd rclonedeobscure
pip install -r requirements.txt
python rclonedeobscure.py -d "CcUCDfdYEBp3S5N4Wy9VewFEQaMwBtDE9bt4vC3K2yuUk5TrDu4WOAB3NrmSmcc"
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/forensics/Home Intrusion 2/highly-regarded/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/forensics/Home%20Intrusion%202/highly-regarded/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
