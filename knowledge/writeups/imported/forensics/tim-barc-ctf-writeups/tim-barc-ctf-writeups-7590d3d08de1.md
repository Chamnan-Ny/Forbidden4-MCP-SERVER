# cyber defenders telestealer lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FAC493C4A6DCCD0D`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_telestealer_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_telestealer_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

TeleStealer Lab Platform: CyberDefenders Category: Malware Analysis Difficulty: Medium Tools Used: DiE, ProcMon, Wireshark, Python Summary: This lab involved analysing a packed malware sample to determine its behaviour, including employed persistence mechanisms and data exfiltration methods. Initial static analysis using Detect It Easy (DiE) revealed the sample was packed using UPX. During dynamic analysis with ProcMon, the sample was observed dropping a second-stage PowerShell script to the AppData\Roaming directory and establishing persistence via a registry Run key. Further analysis of the second-stage payload revealed a data staging script that recursively harvested files from the user’s Desktop and compressed them into an archive for exfiltration. Network traffic analysis using Wireshark, alongside a Python HTTP server, identified DNS queries to api.telegram.org and subsequent GET r

## Concept

TeleStealer Lab Platform: CyberDefenders Category: Malware Analysis Difficulty: Medium Tools Used: DiE, ProcMon, Wireshark, Python Summary: This lab involved analysing a packed malware sample to determine its behaviour, including employed persistence mechanisms and data exfiltration methods. Initial static analysis using Detect It Easy (DiE) revealed the sample was packed using UPX. During dynamic analysis with ProcMon, the sample was observed dropping a second-stage PowerShell script to the AppData\Roaming directory and establishing persistence via a registry Run key. Further analysis of the second-stage payload revealed a data staging script that recursively harvested files from the user’s Desktop and compressed them into an archive for exfiltration. Network traffic analysis using Wireshark, alongside a Python HTTP server, identified DNS queries to api.telegram.org and subsequent GET r

## Objective

Reproduce the documented solution for cyber defenders telestealer lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, wireshark

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** powershell.exe -WindowStyle Hidden -ExecutionPolicy Bypass -File
"C:\Users\Administrator\AppData\Roaming\Dropper\script.ps1"

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** C:\Users\Administrator\AppData\Roaming\Dropper

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Get-ChildItem -Path C:\Users\Administrator\Desktop -Recurse -File |
ForEach-Object { try { Compress-Archive -Path $_.FullName -
DestinationPath
C:\Users\Administrator\AppData\Roaming\Dropper\Archive.zip -Update -
ErrorAction Stop } catch {} }

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** dns

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
python -m http.server 80
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** C:\Windows\System32\drivers\etc\hosts

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_telestealer_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_telestealer_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
