# Challenge 4: El Kabbaria Hotel - Complete Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F33D1A1E246AF5AC`
> Repository: securinets-enit/cat-the-flag2
> Original path: Forensics/challenge4_el_kabbaria_hotel/WRITEUP.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge4_el_kabbaria_hotel/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Scenario: The Zodiac is staying at El Kabbaria Hotel in Tunis, using the hotel's Wi-Fi to upload evidence to darknet forums. A Gorjeni Special Agent has infiltrated the network and captured the traffic with Wireshark before the evidence gets lost in Tor nodes. Objective: Extract 7 images from the network capture and reconstruct the flag from their metadata. Flag Format: <REDACTED_FLAG>

## Concept

The PCAP contains 157 large HTTP packets with image data:

## Objective

Reproduce the documented solution for Challenge 4: El Kabbaria Hotel - Complete Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 3.5: Image Packet Analysis
- Step 4: Automated Solution
- Step 4.5: Manual Image Extraction

## Tools

python, file, exiftool, wireshark, tshark

## Phases

### analysis: Step 3.5: Image Packet Analysis

The PCAP contains 157 large HTTP packets with image data:

```bash
# List all large packets (should show 157 packets)
tshark -r challenge_files/el_kabbaria_hotel_capture.pcap -Y "http and frame.len > 10000" -T fields -e frame.number -e frame.len

# Show packet size distribution
tshark -r challenge_files/el_kabbaria_hotel_capture.pcap -Y "http and frame.len > 10000" -T fields -e frame.len | sort -n | uniq -c

# Find DuckDuckGo search packet
tshark -r challenge_files/el_kabbaria_hotel_capture.pcap -Y "frame.number == 69" -T fields -e frame.number -e ip.src -e ip.dst -e http.request.uri
```

### exploitation: Step 4: Automated Solution

The easiest approach is to use the provided solver: This will: Extract all images from the PCAP automatically Decode both single and double Base64 encoded images Extract flag parts from metadata Reconstruct the complete flag Show the DuckDuckGo search query in packet #69 Display the next challenge password

```bash
# Run the automated solver
python3 solution_files/solver.py challenge_files/el_kabbaria_hotel_capture.pcap
```

### exfiltration: Step 4.5: Manual Image Extraction

If you want to extract images manually:

```bash
# Create output directory
mkdir -p extracted_images

# Extract all large HTTP packets and look for Base64 data
tshark -r challenge_files/el_kabbaria_hotel_capture.pcap \
       -Y "http and frame.len > 10000" \
       -T fields -e http.file_data | \
grep -E "^[A-Za-z0-9+/=]+$" | \
while read -r line; do
    # Try to decode as image
    echo "$line" | base64 -d > "extracted_images/temp_$(date +%s).jpg" 2>/dev/null
    if [ $? -eq 0 ]; then
        echo "Extracted potential image"
    fi
done
```

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `Forensics/challenge4_el_kabbaria_hotel/WRITEUP.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge4_el_kabbaria_hotel/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
