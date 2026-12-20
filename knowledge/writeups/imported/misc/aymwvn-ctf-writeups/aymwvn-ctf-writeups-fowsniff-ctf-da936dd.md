# Fowsniff CTF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8A87552D36C2EA6`
> Repository: Aymwvn/CTF-Writeups
> Original path: misc/thm_fowsniff-ctf/README.md
> Source: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/misc/thm_fowsniff-ctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** beginner

## Description

Commands: Output: Why this specific find command: baksteen belongs to the users group (in addition to their own personal group). Searching for files that are both owned by that group *and* executable by it is a direct, deliberate way of asking "what am I actually allowed to run here that isn't obvious from just poking around home directories?" — and it immediately surfaces /opt/cube/cube.sh.

## Concept

Commands: Output: Why this specific find command: baksteen belongs to the users group (in addition to their own personal group). Searching for files that are both owned by that group *and* executable by it is a direct, deliberate way of asking "what am I actually allowed to run here that isn't obvious from just poking around home directories?" — and it immediately surfaces /opt/cube/cube.sh.

## Objective

Commands: Output: Why this specific find command: baksteen belongs to the users group (in addition to their own personal group). Searching for files that are both owned by that group *and* executable by it is a direct, deliberate way of asking "what am I actually allowed to run here that isn't obvious from just poking around home directories?" — and it immediately surfaces /opt/cube/cube.sh.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 9/9 snippets parsed; none executed.

## Indicators

- Service Enumeration · OSINT / Public Breach Research · MD5 Hash Cracking · Metasploit Auxiliary Modules (pop3_login) · Manual POP3 Protocol Interaction · Credential Reuse Analysis

## Tools

nmap, netcat, python, file

## Phases

### recon: 1.1 Nmap scan

Command: Output: Why this step, and why these four ports matter together: SSH and HTTP are the usual suspects, but POP3 and IMAP being open is the real signal here — this is a mail-focused box, and that immediately reframes the whole approach: instead of hunting for a web app vulnerability, the plan becomes "find valid mail credentials, then read what's in the mailboxes."

```bash
nmap -sV -O {target_ip}
```

**Expected:** PORT    STATE SERVICE VERSION
22/tcp  open  ssh     OpenSSH 7.2p2 Ubuntu 4ubuntu2.4 (Ubuntu Linux; protocol 2.0)
80/tcp  open  http    Apache httpd 2.4.18 ((Ubuntu))
110/tcp open  pop3    Dovecot pop3d
143/tcp open  imap    Dovecot imapd

### analysis: 4.1 Locating and inspecting the module

Commands: Why this module specifically: rather than hand-scripting a POP3 brute forcer, Metasploit's auxiliary/scanner/pop3/pop3_login already handles the protocol handshake, credential iteration, and success detection — exactly the primitive needed after Section 3 produced candidate usernames and passwords.

```bash
msfconsole
search pop3
use auxiliary/scanner/pop3/pop3_login
info
```

### analysis: 4.2 Building the wordlists from the cracked leak

Commands: Why build these by hand instead of using a generic wordlist: this is the whole point of Section 3 — a wordlist made from *this company's actual leaked, cracked credentials* is far more targeted than rockyou.txt, and it's exactly what a real attacker would build after finding a breach dump.

```bash
nano users.txt
nano pass.txt
ls
```

**Expected:** passwords.txt  users.txt

### analysis: 4.3 First attempt — separate USER_FILE / PASS_FILE

Commands: Why this is a rougher approach: USER_FILE + PASS_FILE tries every username against every password — combinatorial, and wasteful when the leak actually gave *paired* username:password combinations rather than two independent lists.

```bash
set USER_FILE /home/aymwvn/thm/Fowsniff_CTF/users.txt
set PASS_FILE /home/aymwvn/thm/Fowsniff_CTF/passwords.txt
unset USERPASS_FILE
set RHOSTS {target_ip}
set RPORT 110
set STOP_ON_SUCCESS false
```

### analysis: 4.4 Better approach — paired USERPASS_FILE

Commands: Why the switch: since the leak gave matched pairs (a specific hash next to a specific email), preserving that pairing in a single user:pass per-line file is both faster and more accurate than the brute-combination approach from 4.3 — this is the difference between "credential stuffing with known pairs" and "a blind dictionary attack," and recognizing which one the available data supports is a real methodology decision, not just a syntax choice.

```bash
set USERPASS_FILE /home/aymwvn/thm/Fowsniff_CTF/fowsniff_creds.txt
unset USER_FILE
unset PASS_FILE
show options
```

### analysis: 4.5 Running it

Command: Output: Q: What was seina's password to the email service? A: scoobydoo2

```bash
run
```

**Expected:** [+] {target_ip}:110 - {target_ip}:110 - Success: 'seina:scoobydoo2' '+OK Logged in.'
[!] No active DB -- Credential data will not be saved!
[*] {target_ip}:110 - Scanned 1 of 1 hosts (100% complete)

### analysis: 5.1 Logging in and listing messages

Commands: Output (message 1): Why this email matters beyond flavor text: it's an in-universe confirmation of *how* the original breach happened (SQL injection via improperly filtered input against a legacy auth system) — and it also leaks the full list of company usernames in its To: header (baksteen, mauer, mursten, mustikka, parede, sciana, seina, tegel), which is useful context even though the actual foothold path goes through message 2 instead.

```bash
nc {target_ip} 110
USER seina
PASS scoobydoo2
LIST
RETR 1
```

### analysis: 5.1 Logging in and listing messages (command 2)

Commands: Output (message 1): Why this email matters beyond flavor text: it's an in-universe confirmation of *how* the original breach happened (SQL injection via improperly filtered input against a legacy auth system) — and it also leaks the full list of company usernames in its To: header (baksteen, mauer, mursten, mustikka, parede, sciana, seina, tegel), which is useful context even though the actual foothold path goes through message 2 instead.

Documented artifact:
+OK Welcome to the Fowsniff Corporate Mail Server!
+OK Logged in.
+OK 2 messages:
1 1622
2 1280

### analysis: 5.1 Logging in and listing messages (command 3)

Commands: Output (message 1): Why this email matters beyond flavor text: it's an in-universe confirmation of *how* the original breach happened (SQL injection via improperly filtered input against a legacy auth system) — and it also leaks the full list of company usernames in its To: header (baksteen, mauer, mursten, mustikka, parede, sciana, seina, tegel), which is useful context even though the actual foothold path goes through message 2 instead.

Documented artifact:
From: stone@fowsniff
Subject: URGENT! Security EVENT!

Dear All,

A few days ago, a malicious actor was able to gain entry to
our internal email systems. The attacker was able to exploit
incorrectly filtered escape characters within our SQL database
to access our login credentials. Both the SQL and authentication
system used legacy methods that had not been updated in some time.

### analysis: 5.2 Reading the second message — the temp password

Commands: Output (message 2): Q: In the email, who sent it? A: baksteen — confirmed both by the Return-Path/From header and by the SSH login that follows in the next section. Q: What was a temporary password set for her? A: Not captured — the password text itself falls outside what's visible in this screenshot (the message continues past what was captured). What matters for the writeup is that it *was* found in this email and used successfully in the next step.

```bash
RETR 2
```

**Expected:** Output (message 2): Q: In the email, who sent it? A: baksteen — confirmed both by the Return-Path/From header and by the SSH login that follows in the next section.

### analysis: 5.2 Reading the second message — the temp password (command 2)

Commands: Output (message 2): Q: In the email, who sent it? A: baksteen — confirmed both by the Return-Path/From header and by the SSH login that follows in the next section. Q: What was a temporary password set for her? A: Not captured — the password text itself falls outside what's visible in this screenshot (the message continues past what was captured). What matters for the writeup is that it *was* found in this email and used successfully in the next step.

Documented artifact:
Return-Path: 
To: seina@fowsniff
Subject: You missed out!
From: baksteen@fowsniff

Devin,

You should have seen the brass lay into AJ today!
We are going to be talking about this one for a looooong time hahaha.
Who knew the regional manager had been in the navy? She was swearing like a sailor!

I don't know what kind of pneumonia or something you brought back with
you from your camping trip, but I think I'm coming down with it myself.
How long have you been gone - a week?
Next time you're going to get sick and miss the managerial blowout of the century,
at least keep it to yourself!

**Expected:** Output (message 2): Q: In the email, who sent it? A: baksteen — confirmed both by the Return-Path/From header and by the SSH login that follows in the next section.

### exploitation: 6. SSH Foothold

Command: Result: Why this worked: the temporary password recovered from message 2 — sent by baksteen — turned out to be reused as baksteen's actual SSH password. This is the credential-reuse pattern described in the Concept Glossary: reading one person's mailbox (seina) leaked a *different* person's (baksteen's) working password, entirely by accident from the company's own internal communications.

```bash
ssh baksteen@{target_ip}
```

## Lessons Learned

- A public breach notice is itself a recon goldmine.
- The website didn't just hint at a vulnerability — it directly told me a leak existed and named the affected social handle, which was enough to locate the actual dump.
- Real companies handling a breach disclosure should assume attackers will read that notice exactly this way.
- Old leaks don't expire as attack material.
- A years-old Pastebin, mirrored on GitHub, produced a working, valid password in this exact box.
- Password reuse (and reuse of old, "already leaked" passwords specifically) remains one of the most reliable ways in — which is exactly why credential-leak monitoring and mandatory rotation after a breach both matter operationally, not just as compliance checkboxes.

## Source

- Repository: `Aymwvn/CTF-Writeups`
- Path: `misc/thm_fowsniff-ctf/README.md`
- Commit: `ab5c7caad986ebdfcc99c1677aea89f82f12d053`
- URL: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/misc/thm_fowsniff-ctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
