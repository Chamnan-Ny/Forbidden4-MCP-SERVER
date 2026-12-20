# IIT BHU Codefest CTF - Sanity Check Writeup (Misc)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6AF8447B6449224`
> Repository: Pranav-m7/Codefest-CTF-IITBHU-Writeups
> Original path: sanity-check/README.md
> Source: https://github.com/Pranav-m7/Codefest-CTF-IITBHU-Writeups/blob/6a8da929b3db37a3708454156a5445ddf71548d4/sanity-check/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Discord
**Difficulty:** 

## Description

"Are you sane?" Provided: A Discord invitation link This is a classic Sanity Check challenge—a warm-up designed to ensure participants can access the CTF's communication platform and interact with automated systems.

## Concept

"Are you sane?" Provided: A Discord invitation link This is a classic Sanity Check challenge—a warm-up designed to ensure participants can access the CTF's communication platform and interact with automated systems.

## Objective

Reproduce the documented solution for IIT BHU Codefest CTF - Sanity Check Writeup (Misc) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Reconnaissance
- Step 2: Interaction
- Step 4: Flag Retrieval
- Step 4: Flag Retrieval (command 2)

## Phases

### recon: Step 1: Reconnaissance

Upon clicking the challenge link, I was redirected to the official Codefest CTF Discord server. Initial Observations: Entering the server, I immediately noticed: High volume of activity in the landing channel Other participants spamming various slash commands Multiple people interacting with the server's bot Chat Log Activity: Analysis: The challenge title "Are you sane?" hints at a /sane command Standard Discord verification often uses /verify CTF bots commonly respond to /flag commands The cro

Documented artifact:
User1: /sane
User2: /verify
User3: /flag
User4: /sane
User5: /verify
...

### analysis: Step 2: Interaction

Reasoning: This was clearly a standard Sanity Check challenge designed to: 1. Ensure players could join the communication platform 2. Test interaction with the Discord bot 3. Familiarize participants with slash commands Strategy: I decided to follow the crowd's behavior and attempt common Discord bot commands. Commands Attempted: Why These Commands?

```bash
/flag
/verify
/sane
```

### flag_recovery: Step 4: Flag Retrieval

The bot's response contained the cleartext flag with no additional decoding or manipulation required. Flag Format: Flag Content: Flag Meaning: w3lcome = "welcome" (leetspeak) 70 = "to" (leetspeak) cod3f3s7 = "codefest" (leetspeak) Translation: "Welcome to Codefest"

Documented artifact:
CodefestCTF{...}

### flag_recovery: Step 4: Flag Retrieval (command 2)

The bot's response contained the cleartext flag with no additional decoding or manipulation required. Flag Format: Flag Content: Flag Meaning: w3lcome = "welcome" (leetspeak) 70 = "to" (leetspeak) cod3f3s7 = "codefest" (leetspeak) Translation: "Welcome to Codefest"

Documented artifact:
<REDACTED_FLAG>

### exploitation: Leetspeak Decoder

The flag w3lcome_70_cod3f3s7 uses common leetspeak substitutions: Full Translation:

**Expected:** w3lcome_70_cod3f3s7
↓
welcome_to_codefest

## Lessons Learned

- What We Learned:

## Source

- Repository: `Pranav-m7/Codefest-CTF-IITBHU-Writeups`
- Path: `sanity-check/README.md`
- Commit: `6a8da929b3db37a3708454156a5445ddf71548d4`
- URL: https://github.com/Pranav-m7/Codefest-CTF-IITBHU-Writeups/blob/6a8da929b3db37a3708454156a5445ddf71548d4/sanity-check/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
