# cyber defenders mrrobot lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-820337A72378EB08`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_mrrobot_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_mrrobot_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

MrRobot Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Volatility 2, Outlook Forensics Wizard, R-Studio, Strings, Notepad++, VirusTotal Summary: This lab involved investigating a phishing-led compromise across multiple hosts within the environment. The tools used include Volatility 2, R-Studio, and Outlook Forensics Wizard. Analysis of the front-desk machine revealed that an employee was deceived by an email from th3wh1t3r0s3@gmail.com containing a fake Cisco AnyConnect installer (AnyConnectInstaller.exe), identified as XtremeRAT. The threat actor achieved persistence via a Run-key named MrRobot, performed process hollowing in iexplore.exe, and used a mutex to prevent duplicate infections. Subsequent lateral movement via RDP to the “Gideon” machine exposed password dumping with WCE, credential reuse, and data exfiltration of multiple text files.

## Concept

MrRobot Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Volatility 2, Outlook Forensics Wizard, R-Studio, Strings, Notepad++, VirusTotal Summary: This lab involved investigating a phishing-led compromise across multiple hosts within the environment. The tools used include Volatility 2, R-Studio, and Outlook Forensics Wizard. Analysis of the front-desk machine revealed that an employee was deceived by an email from th3wh1t3r0s3@gmail.com containing a fake Cisco AnyConnect installer (AnyConnectInstaller.exe), identified as XtremeRAT. The threat actor achieved persistence via a Run-key named MrRobot, performed process hollowing in iexplore.exe, and used a mutex to prevent duplicate infections. Subsequent lateral movement via RDP to the “Gideon” machine exposed password dumping with WCE, credential reuse, and data exfiltration of multiple text files.

## Objective

Reproduce the documented solution for cyber defenders mrrobot lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- {target_ip} over port 80, which was confirmed as Dexter POS malware. This was an enjoyable
- {target_ip} over port 80, which was confirmed as Dexter POS malware. This was an enjoyable (command 2)

## Tools

strings, file, volatility

## Phases

### analysis: {target_ip} over port 80, which was confirmed as Dexter POS malware. This was an enjoyable

and challenging lab, I recommend giving it a go if you enjoy memory forensics. Scenario: An employee reported that his machine started to act strangely after receiving a suspicious email for a security update. The incident response team captured a couple of memory dumps from the suspected machines for further inspection. Analyze the dumps and help the SOC analysts team figure out what happened! Machine:Target1 What email address tricked the front desk employee into installing a security update?

```bash
strings 3048.dmp | grep "crownjewlez.rar" -A 10 -B 10
```

**Expected:** .\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss"
imageinfo
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 kdbgscan
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 dumpfiles -n -u -r ost$ -D
"\dump_files\"
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 filescan | Select-String -
Pattern "AnyConnectInstaller.exe"
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 dumpfiles -n -u -Q
0x000000003e0bc5e0 -D "\dump_files\"
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 malfind | Select-String -
Pattern "Process:"
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 pstree
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 dlllist -p 2996
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 printkey -V 0x8

### analysis: {target_ip} over port 80, which was confirmed as Dexter POS malware. This was an enjoyable (command 2)

and challenging lab, I recommend giving it a go if you enjoy memory forensics. Scenario: An employee reported that his machine started to act strangely after receiving a suspicious email for a security update. The incident response team captured a couple of memory dumps from the suspected machines for further inspection. Analyze the dumps and help the SOC analysts team figure out what happened! Machine:Target1 What email address tricked the front desk employee into installing a security update?

```bash
strings "process.0x83f324d8.0x50000.dmp" | grep ".exe"
```

**Expected:** .\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss"
imageinfo
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 kdbgscan
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 dumpfiles -n -u -r ost$ -D
"\dump_files\"
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 filescan | Select-String -
Pattern "AnyConnectInstaller.exe"
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 dumpfiles -n -u -Q
0x000000003e0bc5e0 -D "\dump_files\"
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 malfind | Select-String -
Pattern "Process:"
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 pstree
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 dlllist -p 2996
...
.\volatility_2.6_win64_standalone.exe -f "Target1-1dd8701f.vmss" --
profile=Win7SP1x86_23418 -g 0x82765be8 printkey -V 0x8

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_mrrobot_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_mrrobot_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
