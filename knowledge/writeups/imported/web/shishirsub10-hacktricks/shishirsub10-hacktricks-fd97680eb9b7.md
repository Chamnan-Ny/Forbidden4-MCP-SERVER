# File/Data Carving & Recovery Tools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-045F3B59D6968A97`
> Repository: shishirsub10/hacktricks
> Original path: generic-methodologies-and-resources/basic-forensic-methodology/partitions-file-systems-carving/file-data-carving-recovery-tools.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/basic-forensic-methodology/partitions-file-systems-carving/file-data-carving-recovery-tools.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

More tools in https://github.com/Claudio-C/awesome-datarecovery

## Concept

More tools in https://github.com/Claudio-C/awesome-datarecovery

## Objective

Reproduce the documented solution for File/Data Carving & Recovery Tools and recover the flag.

## Prerequisites

- Install: sudo apt install binwalk #Insllation; sudo apt-get install foremost; sudo apt-get install scalpel

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Binwalk
- Foremost
- Scalpel
- Bulk Extractor

## Tools

file, binwalk, foremost, photorec, autopsy

## Phases

### analysis: Binwalk

Binwalk is a tool for analyzing binary files to find embedded content. It's installable via apt and its source is on GitHub. Useful commands:

```bash
sudo apt install binwalk #Insllation
binwalk file #Displays the embedded data in the given file
binwalk -e file #Displays and extracts some files from the given file
binwalk --dd ".*" file #Displays and extracts all files from the given file
```

### analysis: Foremost

Another common tool to find hidden files is foremost. You can find the configuration file of foremost in /etc/foremost.conf. If you just want to search for some specific files uncomment them. If you don't uncomment anything foremost will search for its default configured file types.

```bash
sudo apt-get install foremost
foremost -v -i file.img -o output
#Discovered files will appear inside the folder "output"
```

### analysis: **Scalpel**

Scalpel is another tool that can be used to find and extract files embedded in a file. In this case, you will need to uncomment from the configuration file (_/etc/scalpel/scalpel.conf_) the file types you want it to extract.

```bash
sudo apt-get install scalpel
scalpel file.img -o output
```

### exfiltration: Bulk Extractor

This tool comes inside kali but you can find it here: https://github.com/simsong/bulk\_extractor This tool can scan an image and will extract pcaps inside it, network information (URLs, domains, IPs, MACs, mails) and more files. You only have to do: Navigate through all the information that the tool has gathered (passwords?), analyse the packets (read Pcaps analysis), search for weird domains (domains related to malware or non-existent).

**Expected:** bulk_extractor memory.img -o out_folder

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `generic-methodologies-and-resources/basic-forensic-methodology/partitions-file-systems-carving/file-data-carving-recovery-tools.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/basic-forensic-methodology/partitions-file-systems-carving/file-data-carving-recovery-tools.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
