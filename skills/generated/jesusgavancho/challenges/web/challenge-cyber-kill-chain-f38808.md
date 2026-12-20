---
id: challenge-cyber-kill-chain-f38808
name: Cyber Kill Chain (e58a1a)
description: After going through six phases of the attack, "Megatron" can finally achieve his goals, which means taking action on the original objectives. With hands-on keyboard access, the attacker can achieve the following: Collect the credentials from users. Perform privilege escalation (gaining elevated access like domain administrator access from a workstation by exploiting the misconfiguration). Internal reconnaissance (for example, an attacker gets to interact with internal software to find its vulnerabilities). Lateral movement through the company's environment. Collect and exfiltrate sensitive dat
category: web
triggers: [cyber kill chain, general, unknown, cyber, kill, chain]
tools: [file, responder, theharvester]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-d5fcef6d85c8
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Cyber Kill Chain

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-d5fcef6d85c8.json` (`TECH-63DE44A8FA58F440`)
**Source validation:** `imported`

## When to use

- Cyber Kill Chain
- general
- Unknown

## Steps

### 1. Reconnaissance

To learn what reconnaissance is from the attacker's perspective, first, let's define the term reconnaissance. Reconnaissance is discovering and collecting information on the system and the victim. The reconnaissance phase is the planning phase for the adversaries. OSINT (Open-Source Intelligence) also falls under reconnaissance. OSINT is the first step an attacker needs to complete to carry out the further phases of an attack. The attacker needs to study the victim by collecting every available

### 2. Exploitation

To gain access to the system, an attacker needs to exploit the vulnerability. In this phase, "Megatron" got a little bit creative - he created two phishing emails, one that contains a phishing link to a fake Office 365 login page and another one containing a macro attachment that would execute ransomware when the victim opens it. "Megatron" successfully delivered his exploits and got two victims to click on the malicious link and open the malicious file. After gaining access to the system, the m

### 3. Practice Analysis

We really hope you enjoyed this room. In order to strengthen your knowledge, let's do a practice analysis. Here is the real-world scenario for you to tackle: The infamous Target cyber-attack, which led to one of the largest data breaches in history took place on November 27, 2013. On December 19th, 2013, Target released a statement confirming the breach, stating that approximately 40 million credit and debit card accounts were impacted between Nov. 27 and Dec. 15, 2013. Target had to pay the fin

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
