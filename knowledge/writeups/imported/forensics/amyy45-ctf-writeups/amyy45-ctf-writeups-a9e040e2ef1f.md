# commitment issues

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B151A63ECAE4983A`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/General/commitment_issues.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/General/commitment_issues.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** picoCTF 2024
**Difficulty:** 

## Description

Challenge Name: Commitment Issues Category: General Skills Difficulty: Easy Platform: picoCTF 2024 Author: JEFFERY JOHN Date: *04-03-26*

## Concept

Reproduce the documented solution for commitment issues and recover the flag.

## Objective

Reproduce the documented solution for commitment issues and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- 3.1 Download and Extract
- 3.2 View Commit History
- 3.2 View Commit History (command 2)
- 3.3 View the Flag Commit

## Tools

wget, file, john, git

## Phases

### exfiltration: 3.1 Download and Extract

Perform the documented 3.1 Download and Extract step.

```bash
wget https://artifacts.picoctf.net/c_titan/136/challenge.zip
unzip challenge.zip  # type A if prompted to replace files
cd drop-in
```

### analysis: 3.2 View Commit History

Output: Two commits — the flag was added in 87b85d7 and removed in 8dc5180.

```bash
git log --oneline
```

**Expected:** Output: Two commits — the flag was added in 87b85d7 and removed in 8dc5180.

### analysis: 3.2 View Commit History (command 2)

Output: Two commits — the flag was added in 87b85d7 and removed in 8dc5180.

Documented artifact:
8dc5180 (HEAD -> master) remove sensitive info
87b85d7 create flag

**Expected:** Output: Two commits — the flag was added in 87b85d7 and removed in 8dc5180.

### flag_recovery: 3.3 View the Flag Commit

Output: The + line shows what was added in that commit — the flag! Press q to exit.

```bash
git show 87b85d7
```

**Expected:** Output: The + line shows what was added in that commit — the flag! Press q to exit.

### flag_recovery: 3.3 View the Flag Commit (command 2)

Output: The + line shows what was added in that commit — the flag! Press q to exit.

Documented artifact:
commit 87b85d7dfb839b077678611280fa023d76e017b8
Author: picoCTF 
Date:   Tue Mar 12 00:06:17 2024 +0000

    create flag

diff --git a/message.txt b/message.txt
new file mode 100644
index 0000000..bae247d
--- /dev/null
+++ b/message.txt
@@ -0,0 +1 @@
+<REDACTED_FLAG>

**Expected:** Output: The + line shows what was added in that commit — the flag! Press q to exit.

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/General/commitment_issues.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/General/commitment_issues.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
