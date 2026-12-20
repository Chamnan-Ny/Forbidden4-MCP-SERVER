# Cadence

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3DCC26C210BCC02D`
> Repository: hax1ng/Watchlist-ctf-2026
> Original path: osint/cadence/README.md
> Source: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/osint/cadence/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** Watchlist CTF 2026
**Difficulty:** 

## Description

[ FILE REF: "CADENCE" // DECIMA CLOUD -- INTERNAL COMPLIANCE MEMO ] Decima put out a memo. It is signed by their compliance officer... The person whose name is on it did not write it. I do not read what a document says. I read what the software wrote down while someone typed... The name on the memo is a costume. Take it off. Tell me who was really at the keyboard, and tell me what they deleted before they hit send. Artifact: NL-COMPLIANCE-0915.docx

## Concept

Reproduce the documented solution for Cadence and recover the flag.

## Objective

Reproduce the documented solution for Cadence and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Initial analysis
- The core concept — metadata + tracked changes expose the real author
- Solving it
- Flag

## Tools

python, file

## Phases

### analysis: Initial analysis

A .docx is just a ZIP of XML. Everything the prompt asks for ("what the software wrote down", "what they deleted before send") lives in the document's metadata and tracked-changes markup: Relevant parts: docProps/core.xml — authorship metadata docProps/app.xml — template path / company word/document.xml — body text and revision markup ( / )

```bash
unzip -o NL-COMPLIANCE-0915.docx -d extracted
```

### analysis: The core concept — metadata + tracked changes expose the real author

The visible byline is a costume; the office metadata and a tracked deletion give up both the real author and the deleted text. Who was really at the keyboard (docProps/): The template path leaks the real Windows user: akessler. What they deleted before send (word/document.xml) — a tracked deletion authored by the same user:

Documented artifact:

  -- AK: leaving my name off this one. the Q3 audit numbers don't
  reconcile and Reyes won't sign the real version. <REDACTED_FLAG>

### analysis: Solving it

The deleted w:delText contains the flag directly.

```bash
grep -o 'w:author="[^"]*"' extracted/word/document.xml    # akessler authored the deletion
grep -o 'number{[^}]*}'     extracted/word/document.xml    # the deleted flag
grep -i template            extracted/docProps/app.xml     # akessler template path
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- OOXML forensics 101: a .docx/.xlsx/.pptx is a ZIP — unzip it and read the
- Tracked changes never truly vanish. /w:delText preserve "deleted" text

## Source

- Repository: `hax1ng/Watchlist-ctf-2026`
- Path: `osint/cadence/README.md`
- Commit: `37cbd696819a13a81ebac968a0a1ea2337e83f11`
- URL: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/osint/cadence/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
