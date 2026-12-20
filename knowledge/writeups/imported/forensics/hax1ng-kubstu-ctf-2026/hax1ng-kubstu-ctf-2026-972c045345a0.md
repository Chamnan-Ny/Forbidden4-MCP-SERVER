# Baby

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-168417F7558CAB49`
> Repository: hax1ng/KubSTU-CTF-2026
> Original path: forensics/baby/README.md
> Source: https://github.com/hax1ng/KubSTU-CTF-2026/blob/2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e/forensics/baby/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** snapshot) · Solves: 214 · Flag: KubSTU{InvoiceViewer.exe
**Difficulty:** 

## Description

While an employee was distracted in a meeting, the responders grabbed an image of their workstation. The task is to reconstruct the infection chain and answer three questions: what the user downloaded, the C2 server address (with port), and what software implemented the persistence mechanism. The flag format spells out the shape directly:  — three pipe-separated fields.

## Concept

Reproduce the documented solution for Baby and recover the flag.

## Objective

Reproduce the documented solution for Baby and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Walkthrough

## Tools

python, file

## Phases

### exploitation: Walkthrough

1. Browser history. workstation23.zip contains a Chrome History SQLite file. Querying it for the urls table and filtering for .exe downloads turns up exactly one match: http://{target_ip}:8080/InvoiceViewer.exe. That gives the first field — the downloaded file is InvoiceViewer.exe. 2. Execution evidence. PowerShell history and a synthetic prefetch record in the image confirm the user ran that executable, with invoice_render.log noting a fallback config written to the user profile shortly after

```python
with zipfile.ZipFile(ARCHIVE) as zf:
    history = zf.read(member_ending(zf, "/History"))
    # ... query urls table for the one .exe download ...
    state = zf.read(member_ending(zf, "/agent_state.dat")).decode()
    endpoint_match = re.search(r"(?m)^endpoint=([^\r\n]+)\r?$", state)
    # ... confirm OneDriveUpdate.vbs is the persistence artifact ...
```

## Lessons Learned

- Browser history (History SQLite DB, table urls) is often the fastest way to answer "what did the user download" in any Windows triage.
- When a scenario gives multiple IP:port pairs, read what each artifact *claims* about itself (download source vs. active C2 state) rather than assuming the first match is the right one.
- Persistence mechanism = the dropper/script that re-establishes execution (the .vbs in Startup), not the final payload it launches (RuntimeBroker.exe).

## Source

- Repository: `hax1ng/KubSTU-CTF-2026`
- Path: `forensics/baby/README.md`
- Commit: `2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e`
- URL: https://github.com/hax1ng/KubSTU-CTF-2026/blob/2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e/forensics/baby/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
