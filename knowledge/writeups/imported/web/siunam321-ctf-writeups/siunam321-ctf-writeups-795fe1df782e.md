# Exploiting LLM APIs with excessive agency

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD4DBD22AF2711F3`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-LLM-Attacks/LLM-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-LLM-Attacks/LLM-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting LLM APIs with excessive agency! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting LLM APIs with excessive agency! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting LLM APIs with excessive agency and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

Since API functions.debug_sql allows us to provide malicious SQL queries, we can request the LLM to use that API to delete user carlos! Oh? It happily deleted deleted user carlos! We can check that in the "Backend AI logs": Yep! It successfully executed a raw SQL statement that deletes user carlos!

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-LLM-Attacks/LLM-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-LLM-Attacks/LLM-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
