# cyber defenders t1598 002 lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E45648EB98689208`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_t1598_002_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_t1598_002_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

T1598.002 Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Easy Tools Used: Oledump, Google Admin Toolbox Messageheader Summary: This lab involved analysing a spearphishing email, using tools such as oledump and Google’s Message Header Analyser to extract artifacts from a msg file. The investigation involved identifying msg stream metadata with oledump plugins, determining attachment details, extracting message-class information, and analysing header fields to uncover the senders IP address, total delivery delay, and the antispam software used by the recipient. Further analysis included dumping and examining a malicious HTML attachment that downloaded a password-protected ZIP archive, from which a malicious LNK file was extracted. Inspection of the LNK file uncovered a curl command used to retrieve a malicious payload from an external URL. Overall, this was an enjoya

## Concept

T1598.002 Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Easy Tools Used: Oledump, Google Admin Toolbox Messageheader Summary: This lab involved analysing a spearphishing email, using tools such as oledump and Google’s Message Header Analyser to extract artifacts from a msg file. The investigation involved identifying msg stream metadata with oledump plugins, determining attachment details, extracting message-class information, and analysing header fields to uncover the senders IP address, total delivery delay, and the antispam software used by the recipient. Further analysis included dumping and examining a malicious HTML attachment that downloaded a password-protected ZIP archive, from which a malicious LNK file was extracted. Inspection of the LNK file uncovered a curl command used to retrieve a malicious payload from an external URL. Overall, this was an enjoya

## Objective

Reproduce the documented solution for cyber defenders t1598 002 lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

curl, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
python .\oledump.py -p plugin_msg
C:\Users\Administrator\Desktop\Challenge\T1598.msg | Select-String
"Attach long filename"
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python .\oledump.py -p plugin_msg
C:\Users\Administrator\Desktop\Challenge\T1598.msg | Select-String
"Message class"
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
python .\oledump.py -p plugin_msg_summary --pluginoptions -H
C:\Users\Administrator\Desktop\Challenge\T1598.msg
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
python .\oledump.py -p plugin_msg_summary --pluginoptions -H
C:\Users\Administrator\Desktop\Challenge\T1598.msg
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
python .\oledump.py -p plugin_msg_summary -s 4 -d
C:\Users\Administrator\Desktop\Challenge\T1598.msg > .output.html
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Get-FileHash -Algorithm MD5 -Path .\Compensation_897179.zip

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_t1598_002_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_t1598_002_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
