# Challenge 4: El Kabbaria Hotel - Digital Forensics Challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3ECB9BB99F6C18C`
> Repository: securinets-enit/cat-the-flag2
> Original path: Forensics/challenge4_el_kabbaria_hotel/README.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge4_el_kabbaria_hotel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Location: El Kabbaria Hotel, Tunis, Tunisia Suspect: The Zodiac (serial killer) Agent: Gorjeni Special Agent Evidence: 7 photos uploaded to darknet forums Capture: Network traffic with Wireshark

## Concept

Location: El Kabbaria Hotel, Tunis, Tunisia Suspect: The Zodiac (serial killer) Agent: Gorjeni Special Agent Evidence: 7 photos uploaded to darknet forums Capture: Network traffic with Wireshark

## Objective

Reproduce the documented solution for Challenge 4: El Kabbaria Hotel - Digital Forensics Challenge and recover the flag.

## Prerequisites

- Python 3 - For automated solver Wireshark - PCAP analysis (optional for manual approach) ExifTool - Image metadata extraction Base64 decoder - Decode flag parts Text editor - Manual analysis

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Quick Start

## Tools

python, file, exiftool, wireshark, tshark

## Phases

### analysis: Quick Start

The challenge can be solved with a single command: This will automatically: Extract all 7 images from the PCAP Decode both single and double Base64 encoded images Extract flag parts from image metadata Reconstruct the complete flag Display the DuckDuckGo search query for the next challenge Show the next challenge password: <REDACTED_SECRET>

```bash
python3 solution_files/solver.py el_kabbaria_hotel_capture.pcap
```

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `Forensics/challenge4_el_kabbaria_hotel/README.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge4_el_kabbaria_hotel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
