# Machine: Devvortex

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C14AC5800C2207F7`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/unclasified/Devvortex/devvortex.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/Devvortex/devvortex.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

User Flag: ✓ System Flag: ✓ About Devvortex is an easy-difficulty Linux machine that features a Joomla CMS that is vulnerable to information disclosure. Accessing the service&#039;s configuration file reveals plaintext credentials that lead to Administrative access to the Joomla instance. With administrative access, the Joomla template is modified to include malicious PHP code and gain a shell. After gaining a shell and enumerating the database contents, hashed credentials are obtained, which are cracked and lead to SSH access to the machine. Post-exploitation enumeration reveals that the user is allowed to run apport-cli as root, which is leveraged to obtain a root shell. Area of Interest W

## Concept

User Flag: ✓ System Flag: ✓ About Devvortex is an easy-difficulty Linux machine that features a Joomla CMS that is vulnerable to information disclosure. Accessing the service&#039;s configuration file reveals plaintext credentials that lead to Administrative access to the Joomla instance. With administrative access, the Joomla template is modified to include malicious PHP code and gain a shell. After gaining a shell and enumerating the database contents, hashed credentials are obtained, which are cracked and lead to SSH access to the machine. Post-exploitation enumeration reveals that the user is allowed to run apport-cli as root, which is leveraged to obtain a root shell. Area of Interest W

## Objective

Reproduce the documented solution for Machine: Devvortex and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

nmap, gobuster, ffuf, file

## Phases

### exploitation: Exploitation

User Flag: ✓ System Flag: ✓ About Devvortex is an easy-difficulty Linux machine that features a Joomla CMS that is vulnerable to information disclosure. Accessing the service&#039;s configuration file reveals plaintext credentials that lead to Administrative access to the Joomla instance. With administrative access, the Joomla template is modified to include malicious PHP code and gain a shell. After gaining a shell and enumerating the database contents, hashed credentials are obtained, which ar

Documented artifact:
{
    "data": [
        {
            "id": 3173,
            "title": "Task 1",
            "description": "How many open TCP ports are listening on Devvortex?",
            "hint": "Start enumerating the host with `nmap`.",
            "type": {
                "id": 0,
                "text": "task"
            },
            "task_type": {
                "id": 0,
                "text": "text"
            },
            "prerequisite_id": null,
            "completed": false,
            "masked_flag": "number, such as 3, 17, or 4567",
            "options": []
        },
        {
            "id": 3174,
            "title": "Task 2",
            "description": "What subdomain is configured on the target's web server?",
            "hint": "When browsing to the web application, you are redirected to the devvortex.htb domain. Use a tool such as gobuster or ffuf to fuzz for common subdomains that respond differently.",
            "type": {
                "i

**Expected:** reveals plaintext credentials that lead to Administrative access to the Joomla instance.

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/unclasified/Devvortex/devvortex.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/Devvortex/devvortex.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
