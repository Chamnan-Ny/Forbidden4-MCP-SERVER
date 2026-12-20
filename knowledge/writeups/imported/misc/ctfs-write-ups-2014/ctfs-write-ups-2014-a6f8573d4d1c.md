# Stripe CTF3: level3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F24E5B026854037`
> Repository: ctfs/write-ups-2014
> Original path: stripe-ctf3/level3/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/stripe-ctf3/level3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Stripe CTF 3
**Difficulty:** 

## Description

git grep is nice and convenient for finding code in a single repository on your current disk. Google Code Search, and now GitHub Code Search, have shown how great it is to be able to search across all of your code at once. But what if you want to search across all of your on-disk code? Ideally, there’d be a tool which indexes all of it for you, allowing you to perform instant search. For very low latency (which would allow cool things like typeahead search), you might distribute that work across multiple machines. Any guesses where this is going? :) For this level, you’ll be building a distributed instant code search. We’ve provided a skeleton of a code search system written in Scala for you; it’s too slow for anyone to be happy calling it instant code search though. Your job is to get queries to complete with much lower latency.

## Concept

git grep is nice and convenient for finding code in a single repository on your current disk. Google Code Search, and now GitHub Code Search, have shown how great it is to be able to search across all of your code at once. But what if you want to search across all of your on-disk code? Ideally, there’d be a tool which indexes all of it for you, allowing you to perform instant search. For very low latency (which would allow cool things like typeahead search), you might distribute that work across multiple machines. Any guesses where this is going? :) For this level, you’ll be building a distributed instant code search. We’ve provided a skeleton of a code search system written in Scala for you; it’s too slow for anyone to be happy calling it instant code search though. Your job is to get queries to complete with much lower latency.

## Objective

Reproduce the documented solution for Stripe CTF3: level3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Other write-ups or solutions

## Tools

git

## Phases

### exploitation: Other write-ups or solutions

Gibybo’s write-up Jon Eisen’s write-up Evan Priestley’s write-up Samuel Walker’s write-up Solution in Node.js Burst trie implementation in Scala, used as part of the top-scoring solution 2nd place solution Original problems including a modified test harness that works locally

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `stripe-ctf3/level3/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/stripe-ctf3/level3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
