# CTF Web - Auth & Access Control Attacks (Part 2) - ArangoDB AQL MERGE Injection for Privilege Escalation (P.W.N. CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F7AAA983CDDBF9B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-and-access-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access-2.md#arangodb-aql-merge-injection-for-privilege-escalation-pwn-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

ArangoDB's AQL query language accepts user-supplied fragments that are concatenated into FILTER clauses. Inject ' || 1 == 1 LET newitem = MERGE(u, {'role':'admin'}) RETURN newitem // to turn a login check into an in-memory role upgrade — the server returns the modified user object without touching the real record.

## Concept

Apply the documented ArangoDB AQL MERGE Injection for Privilege Escalation (P.W.N. CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented ArangoDB AQL MERGE Injection for Privilege Escalation (P.W.N. CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- ArangoDB's AQL query language accepts user-supplied fragments that are concatenated into FILTER clauses. Inject ' || 1 == 1 LET newitem = MERGE(u, {'role':'admin'}) RETURN newitem
- ArangoDB AQL MERGE Injection for Privilege Escalation (P.W.N. CTF 2018)

## Phases

### analysis: Recognize ArangoDB AQL MERGE Injection for Privilege Escalation (P.W.N. CTF 2018)

ArangoDB's AQL query language accepts user-supplied fragments that are concatenated into FILTER clauses. Inject ' || 1 == 1 LET newitem = MERGE(u, {'role':'admin'}) RETURN newitem // to turn a login check into an in-memory role upgrade — the server returns the modified user object without touching the real record.

### exploitation: ArangoDB AQL MERGE Injection for Privilege Escalation (P.W.N. CTF 2018)

Apply the documented arangodb aql merge injection for privilege escalation (p.w.n. ctf 2018) technique with challenge-specific parameters and inspect the result.

**Expected:** username: x' || 1 == 1 LET newitem = MERGE(u, {'role':'admin'}) RETURN newitem //
password:

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-and-access-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access-2.md#arangodb-aql-merge-injection-for-privilege-escalation-pwn-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
