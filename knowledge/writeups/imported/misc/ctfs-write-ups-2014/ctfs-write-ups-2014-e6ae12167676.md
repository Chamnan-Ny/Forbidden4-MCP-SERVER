# Stripe CTF3: level4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-724571E66D894A58`
> Repository: ctfs/write-ups-2014
> Original path: stripe-ctf3/level4/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/stripe-ctf3/level4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Stripe CTF 3
**Difficulty:** 

## Description

Last night, your master MySQL database fell over in the middle of the night, causing you to wake up and perform an emergency failover. In the meanwhile, your entire site was down, relying on your sleepy self to remember and run the correct sequence of commands. This has you thinking: there's got to be a better way. You know that there are lots of systems out there which provide automatic failover and high-availability. Why can’t you have that for your MySQL database too? Starting today, you can. In this level, your goal is to build a multi-node highly-available SQL database that behaves identically to a single node, even in the presence of network or node failures. We’ve given you starter code for such a database, written in Go. The database uses a home-grown failover scheme, which it turns out doesn’t work very well in practice. You’ll likely find README.md to be helpful in getting your

## Concept

Last night, your master MySQL database fell over in the middle of the night, causing you to wake up and perform an emergency failover. In the meanwhile, your entire site was down, relying on your sleepy self to remember and run the correct sequence of commands. This has you thinking: there's got to be a better way. You know that there are lots of systems out there which provide automatic failover and high-availability. Why can’t you have that for your MySQL database too? Starting today, you can. In this level, your goal is to build a multi-node highly-available SQL database that behaves identically to a single node, even in the presence of network or node failures. We’ve given you starter code for such a database, written in Go. The database uses a home-grown failover scheme, which it turns out doesn’t work very well in practice. You’ll likely find README.md to be helpful in getting your

## Objective

Reproduce the documented solution for Stripe CTF3: level4 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Other write-ups or solutions

## Phases

### exploitation: Other write-ups or solutions

Top-scoring solution for this challenge (see “level5”) Gibybo’s write-up Jon Eisen’s write-up Evan Priestley’s write-up Samuel Walker’s write-up Original problems including a modified test harness that works locally

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `stripe-ctf3/level4/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/stripe-ctf3/level4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
