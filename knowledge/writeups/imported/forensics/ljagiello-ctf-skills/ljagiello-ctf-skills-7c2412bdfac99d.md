# CTF Forensics - Windows - Volatility Credential Recovery Toolkit (OtterCTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-78233ADF2788E598`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/windows.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#sam-database-analysis
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Users copy passwords / keys / flags into the clipboard. Windows keeps clipboard data live in memory even after the source application closes. Volatility 2's clipboard plugin enumerates CF_UNICODETEXT / CF_TEXT buffers and prints the most recent copy-paste content verbatim. Volatility 3 has no windows.clipboard plugin (the windows/ directory jumps from callbacks.py to cmdline.py at volatility3 2.27.0) — scan process memory for clipboard text with windows.vadyarascan, or dump a process with windows.memmap --dump and run strings over the result.

## Concept

Users copy passwords / keys / flags into the clipboard. Windows keeps clipboard data live in memory even after the source application closes. Volatility 2's clipboard plugin enumerates CF_UNICODETEXT / CF_TEXT buffers and prints the most recent copy-paste content verbatim. Volatility 3 has no windows.clipboard plugin (the windows/ directory jumps from callbacks.py to cmdline.py at volatility3 2.27.0) — scan process memory for clipboard text with windows.vadyarascan, or dump a process with windows.memmap --dump and run strings over the result.

## Objective

Apply the documented Volatility clipboard Plugin for Copy-Paste Secret Recovery (OtterCTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Required files: Windows/System32/config/SAM - Password hashes Windows/System32/config/SYSTEM - Boot key
- SAM Database Analysis
- Location: $Recycle.Bin\\
- Recycle Bin Forensics
- Location: Users//AppData/Local/Packages/Microsoft.Windows.ContentDeliveryManager_*/LocalState/
- Windows Telemetry (imprbeacons.dat)
- NTFS supports multiple data streams per file. The default stream stores normal file content, but additional named streams (Alternate Data Streams / ADS) can hide arbitrary data inv
- NTFS Alternate Data Streams
- Location: C:\$MFT (Master File Table)
- NTFS MFT Analysis
- Location: C:\$Extend\$J (Update Sequence Number Journal)
- USN Journal ($J) Analysis
- When Security event logs (EventID 4720) are cleared, determine account creation time from the SAM registry:
- SAM Account Creation Timing
- wmiexec.py is a popular remote command execution tool using WMI. Key artifacts:
- Impacket wmiexec.py Artifacts
- Location: C:\Users\\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadline\ConsoleHost_history.txt
- PowerShell History as Timeline
- When event logs are cleared, the user profile directory creation in USN journal reveals the first interactive login:
- User Profile Creation as First Login Indicator
- Location: C:\ProgramData\Microsoft\Windows Defender\Support\MPLog-*.log
- Windows Defender MPLog Analysis
- Volatility memory dump analysis where psxview reveals hidden cmd/powershell processes. A malware batch script uses bitsadmin to download and certutil -decode to base64-decode paylo
- Windows Memory Forensics: certutil Base64 ZIP Recovery (SEC-T CTF 2017)
- (Mr.reagan): An NTFS image contains $RECYCLE.BIN but also a sparsely-used hidden directory named EFSTMPWP. This directory is created by cipher.exe /w — Windows' built-in tool for o
- NTFS EFSTMPWP Folder as cipher.exe Wipe Artifact (Security Fest CTF 2018)
- Users copy passwords / keys / flags into the clipboard. Windows keeps clipboard data live in memory even after the source application closes. Volatility 2's clipboard plugin enumer
- Volatility clipboard Plugin for Copy-Paste Secret Recovery (OtterCTF 2018)
- One memory dump, a shopping list of Volatility plugins to try in order:
- Volatility Credential Recovery Toolkit (OtterCTF 2018)

## Tools

python, hashcat, impacket, pycryptodome, strings, file, sleuthkit, volatility

## Phases

### analysis: Recognize Volatility Credential Recovery Toolkit (OtterCTF 2018)

One memory dump, a shopping list of Volatility plugins to try in order:

### exploitation: Volatility Credential Recovery Toolkit (OtterCTF 2018)

Apply the documented volatility credential recovery toolkit (otterctf 2018) technique with challenge-specific parameters and inspect the result.

```bash
# 1. Recent copy-pasted passwords
vol.py -f dump.vmem --profile=Win7SP1x64 clipboard

# 2. Loaded plugins: mimikatz (third-party) — plaintext wdigest creds
vol.py --plugins=./plugin/ -f dump.vmem --profile=Win7SP1x64 mimikatz

# 3. NTLM / LM hashes from SAM hive
vol.py -f dump.vmem --profile=Win7SP1x64 hivelist          # find SAM offset
vol.py -f dump.vmem --profile=Win7SP1x64 hashdump -y SYSTEM_off -s SAM_off

# 4. Registry values (computer name, policies)
vol.py -f dump.vmem --profile=Win7SP1x64 printkey \
    -K 'ControlSet001\Control\ComputerName\ComputerName'

# 5. Process memory carving: dump and grep for patterns
vol.py -f dump.vmem --profile=Win7SP1x64 memdump -p 3720 -D out/
strings out/3720.dmp | grep -iE 'pass|flag'

# 6. Network connection artifacts
vol.py -f dump.vmem --profile=Win7SP1x64 netscan

# 7. Process tree and loaded DLLs for malware triage
vol.py -f dump.vmem --profile=Win7SP1x64 pstree
vol.py -f dump.vmem --profile=Win7SP1x64 dlllist -p PID
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/windows.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#sam-database-analysis
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#recycle-bin-forensics
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#windows-telemetry-imprbeaconsdat
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#ntfs-alternate-data-streams
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#ntfs-mft-analysis
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#usn-journal-j-analysis
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#sam-account-creation-timing
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#impacket-wmiexecpy-artifacts
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#powershell-history-as-timeline
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#user-profile-creation-as-first-login-indicator
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#windows-defender-mplog-analysis
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#windows-memory-forensics-certutil-base64-zip-recovery-sec-t-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#ntfs-efstmpwp-folder-as-cipherexe-wipe-artifact-security-fest-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#volatility-clipboard-plugin-for-copy-paste-secret-recovery-otterctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/windows.md#volatility-credential-recovery-toolkit-otterctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
