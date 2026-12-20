# Cypher Anxiety Challenge Description

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A1D21D316505439`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/Cypher Anxiety/Cypher Anxiety.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Cypher%20Anxiety/Cypher%20Anxiety.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

An image was leaked from a babies store. the manager is so annoyed because he needs to identify the image to fire charges against the responsible employee. the key is the md5 of the image

## Concept

An image was leaked from a babies store. the manager is so annoyed because he needs to identify the image to fire charges against the responsible employee. the key is the md5 of the image

## Objective

Reproduce the documented solution for Cypher Anxiety Challenge Description and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Inspection
- Reconstructing the Data
- Reconstructing the Data (command 2)
- Getting the Flag

## Tools

netcat, strings, file, wireshark

## Phases

### analysis: Initial Inspection

The extracted file is a network capture (pcap). To check if there is any readable data inside, the strings command can be used: You will notice that there is a massage for us Tell us that the password for cryptcat description key is P@sswordaya and the port is 7070 in the pcap.

```bash
strings 'find the image.pcap' | more
```

### recon: Reconstructing the Data

To simulate the original encrypted communication, start a listener using cryptcat with the correct key: Then send the extracted raw file using nc: After a few seconds, stop the connection using CTRL+C. The output file should now be a JPEG image.

```bash
cryptcat -l -k P@ssawordaya -p 1234 > Output
```

**Expected:** output file should now be a JPEG image.

### recon: Reconstructing the Data (command 2)

To simulate the original encrypted communication, start a listener using cryptcat with the correct key: Then send the extracted raw file using nc: After a few seconds, stop the connection using CTRL+C. The output file should now be a JPEG image.

```bash
nc 127.0.0.1 1234 < file
```

**Expected:** output file should now be a JPEG image.

### flag_recovery: Getting the Flag

Finally, calculate the MD5 hash of the recovered image: The resulting hash is the flag :

```bash
md5sum Output
```

**Expected:** 3beef06be834f3151309037dde4714ec

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/Cypher Anxiety/Cypher Anxiety.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Cypher%20Anxiety/Cypher%20Anxiety.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
