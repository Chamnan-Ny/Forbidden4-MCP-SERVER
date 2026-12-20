# Cyber Kill Chain

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-63DE44A8FA58F440`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Cyber Kill Chain.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Cyber%20Kill%20Chain.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

After going through six phases of the attack, "Megatron" can finally achieve his goals, which means taking action on the original objectives. With hands-on keyboard access, the attacker can achieve the following: Collect the credentials from users. Perform privilege escalation (gaining elevated access like domain administrator access from a workstation by exploiting the misconfiguration). Internal reconnaissance (for example, an attacker gets to interact with internal software to find its vulnerabilities). Lateral movement through the company's environment. Collect and exfiltrate sensitive data. Deleting the backups and shadow copies. Shadow Copy is a Microsoft technology that can create bac

## Concept

We really hope you enjoyed this room. In order to strengthen your knowledge, let's do a practice analysis. Here is the real-world scenario for you to tackle: The infamous Target cyber-attack, which led to one of the largest data breaches in history took place on November 27, 2013. On December 19th, 2013, Target released a statement confirming the breach, stating that approximately 40 million credit and debit card accounts were impacted between Nov. 27 and Dec. 15, 2013. Target had to pay the fine of $18.5 million under the terms of the multistate settlement agreement. This is considered to be the largest data-breach settlement in history. How did the data breach happen? Deploy the static sit

## Objective

After going through six phases of the attack, "Megatron" can finally achieve his goals, which means taking action on the original objectives. With hands-on keyboard access, the attacker can achieve the following: Collect the credentials from users. Perform privilege escalation (gaining elevated access like domain administrator access from a workstation by exploiting the misconfiguration). Internal reconnaissance (for example, an attacker gets to interact with internal software to find its vulnerabilities). Lateral movement through the company's environment. Collect and exfiltrate sensitive data. Deleting the backups and shadow copies. Shadow Copy is a Microsoft technology that can create bac

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Exploitation
- Practice Analysis

## Tools

file, responder, theharvester

## Phases

### recon: Reconnaissance

To learn what reconnaissance is from the attacker's perspective, first, let's define the term reconnaissance. Reconnaissance is discovering and collecting information on the system and the victim. The reconnaissance phase is the planning phase for the adversaries. OSINT (Open-Source Intelligence) also falls under reconnaissance. OSINT is the first step an attacker needs to complete to carry out the further phases of an attack. The attacker needs to study the victim by collecting every available

### exploitation: Exploitation

To gain access to the system, an attacker needs to exploit the vulnerability. In this phase, "Megatron" got a little bit creative - he created two phishing emails, one that contains a phishing link to a fake Office 365 login page and another one containing a macro attachment that would execute ransomware when the victim opens it. "Megatron" successfully delivered his exploits and got two victims to click on the malicious link and open the malicious file. After gaining access to the system, the m

### analysis: Practice Analysis

We really hope you enjoyed this room. In order to strengthen your knowledge, let's do a practice analysis. Here is the real-world scenario for you to tackle: The infamous Target cyber-attack, which led to one of the largest data breaches in history took place on November 27, 2013. On December 19th, 2013, Target released a statement confirming the breach, stating that approximately 40 million credit and debit card accounts were impacted between Nov. 27 and Dec. 15, 2013. Target had to pay the fin

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Cyber Kill Chain.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Cyber%20Kill%20Chain.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
