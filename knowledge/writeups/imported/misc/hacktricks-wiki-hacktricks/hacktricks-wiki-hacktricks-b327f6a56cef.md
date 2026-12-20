# AI-Assisted Source Review and Vulnerability Validation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6127F85C3D360227`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-Assisted-Source-Review-and-Vulnerability-Validation.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Assisted-Source-Review-and-Vulnerability-Validation.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

A single repository-wide prompt often mixes threat models and loses the path from an externally reachable component to a sensitive sink. A stronger workflow splits the audit into stateful taskflows: first classify applications/components, then inventory attacker-controlled entry points, enrich each entry point with reachability metadata, and finally review each one against platform-specific vulnerability classes. GitHub Security Lab's mobile taskflows implement this pattern for Android, iOS, and cross-platform repositories.[[14]](#references)[[15]](#references) For Android, record at least:[[14]](#references)[[15]](#references) exported Activities, Services, Receivers, and Providers, including permissions; intent actions, deep-link schemes/hosts/paths, MIME filters, and App Links; attacker-controlled actions, data URIs, ClipData, extras, and URI-grant flags; WebView navigation inputs and

## Concept

{{#include ../banners/hacktricks-training.md}} Use this chapter for deterministic source review, mobile entry-point taskflows, kernel pattern audits, and evidence-gated validation. For LLM-generated seeds, harnesses, fuzzing feedback, PoV generation, and crash-to-patch workflows, see AI-assisted fuzzing.

## Objective

Reproduce the documented solution for AI-Assisted Source Review and Vulnerability Validation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Mobile entry-point taskflows
- Pattern database → CodeQL/Semgrep → focused review

## Tools

file

## Phases

### analysis: Mobile entry-point taskflows

A single repository-wide prompt often mixes threat models and loses the path from an externally reachable component to a sensitive sink. A stronger workflow splits the audit into stateful taskflows: first classify applications/components, then inventory attacker-controlled entry points, enrich each entry point with reachability metadata, and finally review each one against platform-specific vulnerability classes. GitHub Security Lab's mobile taskflows implement this pattern for Android, iOS, and

```bash
./scripts/audit/run_audit.sh owner/repository
```

### analysis: Pattern database → CodeQL/Semgrep → focused review

Build a small knowledge base containing dangerous APIs, missing-validation patterns, risky source-to-sink flows, and previously fixed bug shapes. Ask the model to translate one pattern at a time into review heuristics and CodeQL/Semgrep rules, then run those deterministic rules over the complete tree. Group and deduplicate the matches before giving code back to the model; raw scanner output can contain thousands of low-value candidates. Check CodeQL's current license before using this approach o

**Expected:** entrypoint -> privilege check -> parser -> validation/normalization
           -> later rewrite -> dangerous sink
attacker controls: 
constraints:       
observable result:

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-Assisted-Source-Review-and-Vulnerability-Validation.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Assisted-Source-Review-and-Vulnerability-Validation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
