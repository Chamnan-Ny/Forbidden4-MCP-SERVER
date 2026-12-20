---
id: challenge-volatility-cheatsheet-14631b
name: Volatility - CheatSheet
description: {% tabs %} {% tab title="Method1" %} {% tab title="Method 2" %} {% endtabs %}
category: forensics
triggers: [volatility - cheatsheet, memory_forensics, unknown, volatility, cheatsheet]
tools: [wget, python, strings, file, volatility, git, dig]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-40290d5b79d0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Volatility - CheatSheet

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-40290d5b79d0.json` (`TECH-A3DEDF319F5F1D14`)
**Source validation:** `imported`

## When to use

- Volatility - CheatSheet
- memory_forensics
- Unknown

## Steps

### 1. volatility2

{% tabs %} {% tab title="Method1" %} {% tab title="Method 2" %} {% endtabs %}

```bash
git clone https://github.com/volatilityfoundation/volatility.git
cd volatility
python setup.py install
```

**Expected:** Download the executable from https://www.volatilityfoundation.org/26

### 2. External Profile

You can get the list of supported profiles doing: If you want to use a new profile you have downloaded (for example a linux one) you need to create somewhere the following folder structure: _plugins/overlays/linux_ and put inside this folder the zip file containing the profile. Then, get the number of the profiles using: You can download Linux and Mac profiles from https://github.com/volatilityfoundation/profiles In the previous chunk you can see that the profile is called LinuxCentOS7_3_10_0-12

```bash
./volatility_2.6_lin64_standalone --info | grep "Profile"
```

### 3. External Profile (command 2)

You can get the list of supported profiles doing: If you want to use a new profile you have downloaded (for example a linux one) you need to create somewhere the following folder structure: _plugins/overlays/linux_ and put inside this folder the zip file containing the profile. Then, get the number of the profiles using: You can download Linux and Mac profiles from https://github.com/volatilityfoundation/profiles In the previous chunk you can see that the profile is called LinuxCentOS7_3_10_0-12

```bash
./vol --plugins=/home/kali/Desktop/ctfs/final/plugins --info
Volatility Foundation Volatility Framework 2.6

Profiles
--------
LinuxCentOS7_3_10_0-123_el7_x86_64_profilex64 - A Profile for Linux CentOS7_3.10.0-123.el7.x86_64_profile x64
VistaSP0x64                                   - A Profile for Windows Vista SP0 x64
VistaSP0x86                                   - A Profile for Windows Vista SP0 x86
```

### 4. External Profile (command 3)

You can get the list of supported profiles doing: If you want to use a new profile you have downloaded (for example a linux one) you need to create somewhere the following folder structure: _plugins/overlays/linux_ and put inside this folder the zip file containing the profile. Then, get the number of the profiles using: You can download Linux and Mac profiles from https://github.com/volatilityfoundation/profiles In the previous chunk you can see that the profile is called LinuxCentOS7_3_10_0-12

```bash
./vol -f file.dmp --plugins=. --profile=LinuxCentOS7_3_10_0-123_el7_x86_64_profilex64 linux_netscan
```

### 5. **Differences between imageinfo and kdbgscan**

From here: As opposed to imageinfo which simply provides profile suggestions, kdbgscan is designed to positively identify the correct profile and the correct KDBG address (if there happen to be multiple). This plugin scans for the KDBGHeader signatures linked to Volatility profiles and applies sanity checks to reduce false positives. The verbosity of the output and the number of sanity checks that can be performed depends on whether Volatility can find a DTB, so if you already know the correct p

```bash
# GOOD
PsActiveProcessHead           : 0xfffff800011977f0 (37 processes)
PsLoadedModuleList            : 0xfffff8000119aae0 (116 modules)
```

**Expected:** output and the number of sanity checks that can be performed depends on whether Volatility can find a DTB, so if you already know the correct profile (or if you have a profile suggestion from imageinfo), then make sure you use it from .

### 6. **Differences between imageinfo and kdbgscan** (command 2)

From here: As opposed to imageinfo which simply provides profile suggestions, kdbgscan is designed to positively identify the correct profile and the correct KDBG address (if there happen to be multiple). This plugin scans for the KDBGHeader signatures linked to Volatility profiles and applies sanity checks to reduce false positives. The verbosity of the output and the number of sanity checks that can be performed depends on whether Volatility can find a DTB, so if you already know the correct p

```bash
# BAD
PsActiveProcessHead           : 0xfffff800011947f0 (0 processes)
PsLoadedModuleList            : 0xfffff80001197ac0 (0 modules)
```

**Expected:** output and the number of sanity checks that can be performed depends on whether Volatility can find a DTB, so if you already know the correct profile (or if you have a profile suggestion from imageinfo), then make sure you use it from .

### 7. OS Information

The plugin banners.Banners can be used in vol3 to try to find linux banners in the dump.

```bash
#vol3 has a plugin to give OS information (note that imageinfo from vol2 will give you OS info)
./vol.py -f file.dmp windows.info.Info
```

### 8. Hashes/Passwords

Extract SAM hashes, domain cached credentials and lsa secrets. {% tabs %} {% tab title="vol3" %} {% tab title="vol2" %} {% endtabs %}

```bash
./vol.py -f file.dmp windows.hashdump.Hashdump #Grab common windows hashes (SAM+SYSTEM)
./vol.py -f file.dmp windows.cachedump.Cachedump #Grab domain cache hashes inside the registry
./vol.py -f file.dmp windows.lsadump.Lsadump #Grab lsa secrets
```

### 9. Hashes/Passwords (command 2)

Extract SAM hashes, domain cached credentials and lsa secrets. {% tabs %} {% tab title="vol3" %} {% tab title="vol2" %} {% endtabs %}

```bash
volatility --profile=Win7SP1x86_23418 hashdump -f file.dmp #Grab common windows hashes (SAM+SYSTEM)
volatility --profile=Win7SP1x86_23418 cachedump -f file.dmp #Grab domain cache hashes inside the registry
volatility --profile=Win7SP1x86_23418 lsadump -f file.dmp #Grab lsa secrets
```

### 10. Memory Dump

The memory dump of a process will extract everything of the current status of the process. The procdump module will only extract the code. ​ ​​​RootedCON is the most relevant cybersecurity event in Spain and one of the most important in Europe. With the mission of promoting technical knowledge, this congress is a boiling meeting point for technology and cybersecurity professionals in every discipline. {% embed url="https://www.rootedcon.com/" %}

```bash
volatility -f file.dmp --profile=Win7SP1x86 memdump -p 2168 -D conhost/
```

### 11. List processes

Try to find suspicious processes (by name) or unexpected child processes (for example a cmd.exe as a child of iexplorer.exe).\ It could be interesting to compare the result of pslist with the one of psscan to identify hidden processes. {% tabs %} {% tab title="vol3" %} {% tab title="vol2" %} {% endtabs %}

```bash
python3 vol.py -f file.dmp windows.pstree.PsTree # Get processes tree (not hidden)
python3 vol.py -f file.dmp windows.pslist.PsList # Get process list (EPROCESS)
python3 vol.py -f file.dmp windows.psscan.PsScan # Get hidden process list(malware)
```

### 12. List processes (command 2)

Try to find suspicious processes (by name) or unexpected child processes (for example a cmd.exe as a child of iexplorer.exe).\ It could be interesting to compare the result of pslist with the one of psscan to identify hidden processes. {% tabs %} {% tab title="vol3" %} {% tab title="vol2" %} {% endtabs %}

```bash
volatility --profile=PROFILE pstree -f file.dmp # Get process tree (not hidden)
volatility --profile=PROFILE pslist -f file.dmp # Get process list (EPROCESS)
volatility --profile=PROFILE psscan -f file.dmp # Get hidden process list(malware)
volatility --profile=PROFILE psxview -f file.dmp # Get hidden process list
```

## Placeholders to review

`SP0`, `GOOD`, `BAD`, `SAM`, `SYSTEM`, `EPROCESS`, `PROFILE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
