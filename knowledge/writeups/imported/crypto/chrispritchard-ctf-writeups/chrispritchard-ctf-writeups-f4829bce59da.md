# Natas 28

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE7DF952A543BC40`
> Repository: ChrisPritchard/ctf-writeups
> Original path: over-the-wire/Natas/natas28.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/over-the-wire/Natas/natas28.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

This one was very hard, and I had to get a full tutorial to figure it out. But I learnt a lot, and all the code used is my own so I am happy.

## Concept

This one was very hard, and I had to get a full tutorial to figure it out. But I learnt a lot, and all the code used is my own so I am happy.

## Objective

Reproduce the documented solution for Natas 28 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ECB attack stage
- Exploit stage

## Phases

### exploitation: ECB attack stage

EBC is vulnerable because if can control some of the plaintext (as we can here), you can derive the rest of the plain text by exploiting the block cypher: expand your text with the same characters until two blocks are identical, at which point you know both blocks contain just your characters. Then reduce your characters by one and note the resulting value (which is generated from your characters plus one character of the text you are recovering). Then submit your characters plus all 256 byte co

### exploitation: Exploit stage

Assuming the script is something like SELECT * FROM Jokes WHERE text LIKE '%string%' we need to inject something like ' UNION ALL SELECT password FROM Users #. However, as mentioned, we cannot submit a ' to break out of the LIKE through the query - it would get escaped with \'. However HOWEVER, if we can stick the injected plaintext in such a way that the \' overlap a block boundary, we can copy the block with just the ' (!), then inject this block into a simpler query to get the ' we want!!! Th

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `over-the-wire/Natas/natas28.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/over-the-wire/Natas/natas28.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
