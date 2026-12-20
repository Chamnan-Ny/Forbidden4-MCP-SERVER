# Hillary's Emails - Forensics 500

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C047ACE5B8150386`
> Repository: RPISEC/HackTheVote
> Original path: 2016/forensics/hc_emails/sol/README.md
> Source: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/forensics/hc_emails/sol/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 2016
**Difficulty:** 

## Description

Public 2016 write-up for Hillary's Emails - Forensics 500.

## Concept

Public 2016 write-up for Hillary's Emails - Forensics 500.

## Objective

Reproduce the documented solution for Hillary's Emails - Forensics 500 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- NOTE: due to connection issues with dumping the snapshot, this part was updated:

## Tools

wget, netcat, python, file, wireshark, dig, nslookup

## Phases

### exfiltration: NOTE: due to connection issues with dumping the snapshot, this part was updated:

Perform the documented NOTE: due to connection issues with dumping the snapshot, this part was updated: step.

```bash
nc email.clinton.io 9999
+-----------------------------+
|       !!! WARNING !!!       |
| SYSTEM HAS BEEN LOCKED DOWN |
|     NON-ADMIN USERS ARE     |
|        NOW  DISABLED        |
+-----------------------------+

login: clinton
password: <REDACTED_SECRET>
Welcome, clinton
+-----------------------------+
|       !!! WARNING !!!       |
|   EMAILS HAVE  BEEN WIPED   |
| A SYSTEM SNAPSHOT WAS TAKEN |
|     BEFORE THE INCIDENT     |
+-----------------------------+

Download the snapshot from http://email.clinton.io/[admin username]/[admin pass]/snapshot
wget http://email.clinton.io/clinton/IAmGoingToBeTheNextPresidentAndIWillDestroyTrump/snapshot
```

## Source

- Repository: `RPISEC/HackTheVote`
- Path: `2016/forensics/hc_emails/sol/README.md`
- Commit: `266fab23b441169435aa9fbaa8814cf33250b293`
- URL: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/forensics/hc_emails/sol/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
