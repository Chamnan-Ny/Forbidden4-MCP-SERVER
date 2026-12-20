# CTF Forensics - Linux and Application Forensics - Git Reflog and fsck for Squashed Commit Recovery (BearCatCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6BDEBD15ABE46294`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/linux-forensics.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#git-reflog-and-fsck-for-squashed-commit-recovery-bearcatctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Poem About Pirates): Git repository with clean history where data was overwritten and history rewritten via git rebase --squash. The original commits survive as orphaned objects.

## Concept

Apply the documented Git Reflog and fsck for Squashed Commit Recovery (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Git Reflog and fsck for Squashed Commit Recovery (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Poem About Pirates): Git repository with clean history where data was overwritten and history rewritten via git rebase --squash. The original commits survive as orphaned objects.
- Git Reflog and fsck for Squashed Commit Recovery (BearCatCTF 2026)

## Tools

file, git

## Phases

### analysis: Recognize Git Reflog and fsck for Squashed Commit Recovery (BearCatCTF 2026)

(Poem About Pirates): Git repository with clean history where data was overwritten and history rewritten via git rebase --squash. The original commits survive as orphaned objects.

### exploitation: Git Reflog and fsck for Squashed Commit Recovery (BearCatCTF 2026)

Apply the documented git reflog and fsck for squashed commit recovery (bearcatctf 2026) technique with challenge-specific parameters and inspect the result.

```bash
# Check reflog for rebase/squash operations
git reflog --all

# Find orphaned (unreachable) commits
git fsck --unreachable --no-reflogs

# Inspect each unreachable commit
git show 
git diff ^ 

# Extract specific file version from orphaned commit
git show :path/to/file
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/linux-forensics.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#git-reflog-and-fsck-for-squashed-commit-recovery-bearcatctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
