---
id: challenge-file-data-carving-recovery-tools-5825f1
name: File/Data Carving & Recovery Tools (395dde)
description: More tools in https://github.com/Claudio-C/awesome-datarecovery
category: forensics
triggers: [file data carving recovery tools, disk_forensics, unknown, file, data, carving, recovery, tools]
tools: [file, binwalk, foremost, photorec, autopsy]
artifacts: [.conf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-05826e27db6b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# File/Data Carving & Recovery Tools

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-05826e27db6b.json` (`TECH-61494D8A63318A2C`)
**Source validation:** `imported`

## When to use

- File/Data Carving & Recovery Tools
- disk_forensics
- Unknown

## Steps

### 1. Binwalk

Binwalk is a tool for analyzing binary files to find embedded content. It's installable via apt and its source is on GitHub. Useful commands:

```bash
sudo apt install binwalk #Insllation
binwalk file #Displays the embedded data in the given file
binwalk -e file #Displays and extracts some files from the given file
binwalk --dd ".*" file #Displays and extracts all files from the given file
```

### 2. Foremost

Another common tool to find hidden files is foremost. You can find the configuration file of foremost in /etc/foremost.conf. If you just want to search for some specific files uncomment them. If you don't uncomment anything foremost will search for its default configured file types.

```bash
sudo apt-get install foremost
foremost -v -i file.img -o output
#Discovered files will appear inside the folder "output"
```

### 3. **Scalpel**

Scalpel is another tool that can be used to find and extract files embedded in a file. In this case, you will need to uncomment from the configuration file (_/etc/scalpel/scalpel.conf_) the file types you want it to extract.

```bash
sudo apt-get install scalpel
scalpel file.img -o output
```

### 4. Bulk Extractor

This tool comes inside kali but you can find it here: https://github.com/simsong/bulk\_extractor This tool can scan an image and will extract pcaps inside it, network information (URLs, domains, IPs, MACs, mails) and more files. You only have to do: Navigate through all the information that the tool has gathered (passwords?), analyse the packets (read Pcaps analysis), search for weird domains (domains related to malware or non-existent).

**Expected:** bulk_extractor memory.img -o out_folder

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
