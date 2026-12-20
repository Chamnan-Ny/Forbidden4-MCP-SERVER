# cyber defenders pwneddc lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B81D4290E5C29DBD`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_pwneddc_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_pwneddc_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

PwnedDC Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Hard Tools Used: Event Log Explorer, Arsenal Image Mounter, Outlook Forensics Wizard, olevba, scdbg, Volatility 2, ClamScan, VirusTotal, HxD, Resource Hacker, Strings Summary: This lab involves investigating a compromised domain controller that was infected with DarkSide ransomware. Initial access was achieved through a phishing email containing a malicious Excel attachment (“Unpaid Invoice.xls”) that contained malicious VBA macros which injected shellcode into rundll32.exe, establishing a reverse shell to {target_ip} over port

## Concept

PwnedDC Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Hard Tools Used: Event Log Explorer, Arsenal Image Mounter, Outlook Forensics Wizard, olevba, scdbg, Volatility 2, ClamScan, VirusTotal, HxD, Resource Hacker, Strings Summary: This lab involves investigating a compromised domain controller that was infected with DarkSide ransomware. Initial access was achieved through a phishing email containing a malicious Excel attachment (“Unpaid Invoice.xls”) that contained malicious VBA macros which injected shellcode into rundll32.exe, establishing a reverse shell to {target_ip} over port

## Objective

Reproduce the documented solution for cyber defenders pwneddc lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TDLR:
- TLDR:
- TLDR: (command 2)
- TAB OF THE LAB):

## Tools

python, strings, file, volatility, bloodhound

## Phases

### analysis: TDLR:

Filter for .pst files located within the “Documents\Outlook Files” directory for each user. Analyse each .pst file using a tool like Outlook Forensics Wizard, focusing on emails that contain an attachment. An Outlook .pst file is a “Personal Storage Table” that stores copies of your Outlook items, such as emails, contacts, and more, locally. These files are often used for email backups, archiving, and offline access. We can use a tool called Outlook Forensics Wizard to analyse these PST files an

**Expected:** %USERPROFILE%\Documents\Outlook Files

### analysis: TLDR:

Use olevba and the --show-pcode flag to detect VBA Stomping. Extract the hexadecimal shellcode from the p-code and use scdbg to analyse it. Let’s start by analysing the “Unpaid Invoice.xls” file which we extracted earlier using Outlook Forensics Wizard. If we generate the SHA256 hash of this file using the Get-FileHash cmdlet: And submit this hash to VirusTotal, we can see a significant number of detections: We can also see references to macros and code injection. Let’s use a great tool called o

```bash
python olevba.py "Unpaid Invoice.xls"
```

**Expected:** show-pcode flag to detect VBA Stomping.

### analysis: TLDR: (command 2)

Use olevba and the --show-pcode flag to detect VBA Stomping. Extract the hexadecimal shellcode from the p-code and use scdbg to analyse it. Let’s start by analysing the “Unpaid Invoice.xls” file which we extracted earlier using Outlook Forensics Wizard. If we generate the SHA256 hash of this file using the Get-FileHash cmdlet: And submit this hash to VirusTotal, we can see a significant number of detections: We can also see references to macros and code injection. Let’s use a great tool called o

```bash
python olevba.py --show-pcode "Unpaid Invoice.xls"
```

**Expected:** show-pcode flag to detect VBA Stomping.

### analysis: TAB OF THE LAB):

• Here we can find the address of the KdCopyDataBlock: Now let’s run the procdump plugin to extract the executable files of all processes from the memory dump: • We can now scan the dumped executables for known malware signatures by using a tool called ClamScan, which is the CLI component of ClamAV: • each process labelled with “OK” does not match a known malware signature, however, we can see one process that is detected as malicious: This suggests that the malicious process is PID 3140. Using

Documented artifact:
strings.exe .\memory.dmp | Select-String -Pattern "svchost.exe" >
strings_out.txt

**Expected:** vol.exe -f "C:\Users\Administrator\Desktop\Start Here\Artifacts\AD-
MEM\memory.dmp" --profile=Win2016x64_14393 kdbgscan
...
vol.exe -f "C:\Users\Administrator\Desktop\Start Here\Artifacts\AD-
MEM\memory.dmp" --profile=Win2016x64_14393 -g 0xf8030e7d2e00
procdump --dump-dir=.\process_dump\
...
clamscan.exe .\process_dump\
...
vol.exe -f "C:\Users\Administrator\Desktop\Start Here\Artifacts\AD-
MEM\memory.dmp" --profile=Win2016x64_14393 -g 0xf8030e7d2e00 pslist
-p 3140 –verbose
...
vol.exe -f "C:\Users\Administrator\Desktop\Start Here\Artifacts\AD-
MEM\memory.dmp" --profile=Win2016x64_14393 -g 0xf8030e7d2e00 pstree
...
vol.exe -f "C:\Users\Administrator\Desktop\Start Here\Artifacts\AD-
MEM\memory.dmp" --profile=Win2016x64_14393 -g 0xf8030e7d2e00 malfind
...
vol.exe -f "C:\Users\Administrator\Desktop\Start Here\Artifacts\AD-
MEM\memory.dmp" --profile=Win2016x64_14393 -g 0xf8030e7d2e00 cmdline
...
vol.exe -f "C:\Users\Administrator\Desktop\Start Here\Artifacts\AD-
MEM\memory.dmp" --profile=Win2016x64_14393 -g 0xf8030e7d2e00
yarascan -p 3140 -Y "When you open our website"
...
vol.exe -f "C:\Users\Administrator\Desktop\Start Here\Artifacts\AD-
MEM\memory.dmp" --profile=Win2016x64_14393 -g

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_pwneddc_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_pwneddc_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
