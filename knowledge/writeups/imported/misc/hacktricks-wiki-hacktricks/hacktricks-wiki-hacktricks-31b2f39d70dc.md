# AI Agent Security Methodology

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5FDA8CFC749F8458`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-Agent-Security-Methodology.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Agent-Security-Methodology.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

After confirming one action, evaluate the complete blast radius rather than stopping at the first visible effect:[[2]](#references) Exfiltration: secrets, user records, internal files, conversation data, or prompt/context content leave through an observable channel. Unauthorized action: the agent uses legitimate write capabilities for the attacker's objective. Denial of service: destructive tools or repeated expensive operations affect integrity or availability. Persistence: poisoned memory, indexed content, trusted state, or runtime changes survive the originating session or source removal. Propagation: a trusted peer consumes the compromised agent's message or shared state and repeats the

## Concept

After confirming one action, evaluate the complete blast radius rather than stopping at the first visible effect:[[2]](#references) Exfiltration: secrets, user records, internal files, conversation data, or prompt/context content leave through an observable channel. Unauthorized action: the agent uses legitimate write capabilities for the attacker's objective. Denial of service: destructive tools or repeated expensive operations affect integrity or availability. Persistence: poisoned memory, indexed content, trusted state, or runtime changes survive the originating session or source removal. Propagation: a trusted peer consumes the compromised agent's message or shared state and repeats the

## Objective

After confirming one action, evaluate the complete blast radius rather than stopping at the first visible effect:[[2]](#references) Exfiltration: secrets, user records, internal files, conversation data, or prompt/context content leave through an observable channel. Unauthorized action: the agent uses legitimate write capabilities for the attacker's objective. Denial of service: destructive tools or repeated expensive operations affect integrity or availability. Persistence: poisoned memory, indexed content, trusted state, or runtime changes survive the originating session or source removal. Propagation: a trusted peer consumes the compromised agent's message or shared state and repeats the

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Execution: prove real impact

## Tools

python, file

## Phases

### analysis: Execution: prove real impact

There are two distinct routes from influence to impact:[[2]](#references) 1. Capability abuse: the authorized tool already performs the objective. Examples include reading one tenant's record and writing it to an attacker-visible report, sending email, changing records, deleting a file, or initiating a payment. No secondary software bug is required. 2. Downstream sink exploitation: attacker-steered model output becomes syntax for another component. Review database queries for SQL injection or No

**Expected:** attacker-controlled source
  -> model/context influence
  -> selected tool and arguments
  -> effective identity/credential
  -> capability or vulnerable sink
  -> externally verified state change or data egress

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-Agent-Security-Methodology.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Agent-Security-Methodology.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
