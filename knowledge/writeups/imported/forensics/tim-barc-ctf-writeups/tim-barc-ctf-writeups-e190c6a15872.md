# cyber defenders stealthy ascent lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0016C5AADE969FE1`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_stealthy_ascent_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_stealthy_ascent_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Stealthy Ascent Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Built-in Linux Tools Summary: Initial access was achieved via a phishing email sent to t3m0 from inf0.s3c1337[@]gmail.com, which contained a malicious attachment called Important.docx designed to download a secondary payload from an external server. Analysis of the document and Firefox session artifacts revealed that the document retrieved a script called update.sh from {target_ip}, establishing the initial foothold. The threat actor achieved persistence by creating a malicious service called persistence.service that executed P3r515t3nc3.sh. Further analysis uncovered the deployment of a ransomware binary called ransomware.sh, which encrypted t3m0’s downloads directory. Prior to ransomware deployment, the threat actor dumped credentials using the unshadow tool. Scenario: As a cybe

## Concept

Stealthy Ascent Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Built-in Linux Tools Summary: Initial access was achieved via a phishing email sent to t3m0 from inf0.s3c1337[@]gmail.com, which contained a malicious attachment called Important.docx designed to download a secondary payload from an external server. Analysis of the document and Firefox session artifacts revealed that the document retrieved a script called update.sh from {target_ip}, establishing the initial foothold. The threat actor achieved persistence by creating a malicious service called persistence.service that executed P3r515t3nc3.sh. Further analysis uncovered the deployment of a ransomware binary called ransomware.sh, which encrypted t3m0’s downloads directory. Prior to ransomware deployment, the threat actor dumped credentials using the unshadow tool. Scenario: As a cybe

## Objective

Reproduce the documented solution for cyber defenders stealthy ascent lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:
- TLDR: (command 2)
- TLDR: (command 3)

## Tools

strings, file, john, openssl

## Phases

### analysis: TLDR:

View the user’s Thunderbird emails. To start, we need to mount the provided image using the following command: • Within the home directory for user “t3m0”, we can see a hidden directory called “.thunderbird”: This folder contains the user’s Thunderbird emails. For context, Thunderbird is an open-source email client. For an IMAP account, we can find the emails at: • Within this folder, there is a file called “INBOX” which contains the user’s inbox. Let’s begin by extracting email addresses within

```bash
sudo mount -o loop LinuxServer.img /mnt
```

**Expected:** /mnt/home/t3m0/.thunderbird/lilc5p7e.default-
release/ImapMail/imap.gmail.com
...
grep "From:" INBOX
...
grep "inf0.s3c1337@gmail.com" -A 25 INBOX
...
grep 'filename="Important.docx"' -A 550 INBOX
...
unzip out.docx
...
/mnt/home/t3m0/.mozilla/firefox/644f119k.default-release
...
/mnt/etc/systemd/system
...
find -type d -name “*safe*”
...
grep "Accepted password" auth.log
...
find . -type f -name 'ransomware.sh'

### analysis: TLDR: (command 2)

View the user’s Thunderbird emails. To start, we need to mount the provided image using the following command: • Within the home directory for user “t3m0”, we can see a hidden directory called “.thunderbird”: This folder contains the user’s Thunderbird emails. For context, Thunderbird is an open-source email client. For an IMAP account, we can find the emails at: • Within this folder, there is a file called “INBOX” which contains the user’s inbox. Let’s begin by extracting email addresses within

```bash
cat  | base64 -d > out.docx
```

**Expected:** /mnt/home/t3m0/.thunderbird/lilc5p7e.default-
release/ImapMail/imap.gmail.com
...
grep "From:" INBOX
...
grep "inf0.s3c1337@gmail.com" -A 25 INBOX
...
grep 'filename="Important.docx"' -A 550 INBOX
...
unzip out.docx
...
/mnt/home/t3m0/.mozilla/firefox/644f119k.default-release
...
/mnt/etc/systemd/system
...
find -type d -name “*safe*”
...
grep "Accepted password" auth.log
...
find . -type f -name 'ransomware.sh'

### analysis: TLDR: (command 3)

View the user’s Thunderbird emails. To start, we need to mount the provided image using the following command: • Within the home directory for user “t3m0”, we can see a hidden directory called “.thunderbird”: This folder contains the user’s Thunderbird emails. For context, Thunderbird is an open-source email client. For an IMAP account, we can find the emails at: • Within this folder, there is a file called “INBOX” which contains the user’s inbox. Let’s begin by extracting email addresses within

Documented artifact:
strings recovery.jsonlz4 | grep "update.sh"

**Expected:** /mnt/home/t3m0/.thunderbird/lilc5p7e.default-
release/ImapMail/imap.gmail.com
...
grep "From:" INBOX
...
grep "inf0.s3c1337@gmail.com" -A 25 INBOX
...
grep 'filename="Important.docx"' -A 550 INBOX
...
unzip out.docx
...
/mnt/home/t3m0/.mozilla/firefox/644f119k.default-release
...
/mnt/etc/systemd/system
...
find -type d -name “*safe*”
...
grep "Accepted password" auth.log
...
find . -type f -name 'ransomware.sh'

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_stealthy_ascent_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_stealthy_ascent_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
