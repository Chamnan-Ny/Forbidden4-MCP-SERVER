# CTF Forensics - Linux and Application Forensics - Docker Image Forensics (Pragyan 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B76EFEFF60CCE04`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/linux-forensics.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#docker-image-forensics-pragyan-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Plumbing): Sensitive data leaked during Docker build but cleaned in later layers.

## Concept

Apply the documented Docker Image Forensics (Pragyan 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Docker Image Forensics (Pragyan 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Plumbing): Sensitive data leaked during Docker build but cleaned in later layers.
- Docker Image Forensics (Pragyan 2026)

## Tools

python, docker

## Phases

### analysis: Recognize Docker Image Forensics (Pragyan 2026)

(Plumbing): Sensitive data leaked during Docker build but cleaned in later layers.

### exploitation: Docker Image Forensics (Pragyan 2026)

Apply the documented docker image forensics (pragyan 2026) technique with challenge-specific parameters and inspect the result.

```bash
tar xf app.tar
# Find config blob (not layer blobs)
python3 -m json.tool blobs/sha256/ | grep -A2 "created_by"
# Look for RUN commands with flag data, passwords, secrets
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/linux-forensics.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#docker-image-forensics-pragyan-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
