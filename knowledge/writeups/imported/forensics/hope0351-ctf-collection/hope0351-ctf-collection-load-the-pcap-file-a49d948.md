# Load the pcap file

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F3612C8DB77E924`
> Repository: Hope0351/CTF-collection
> Original path: 05-forensics/writeups/medium/htb-cyber-apocalypse-ctf-2024-forensics-16f4c9af5c47.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/05-forensics/writeups/medium/htb-cyber-apocalypse-ctf-2024-forensics-16f4c9af5c47.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

In the shadowed realm where the Phreaks hold sway, A mole lurks within, leading them astray. Sending keys to the Talents, so sly and so slick, A network packet capture must reveal the trick. Through data and bytes, the sleuth seeks the sign, Decrypting messages, crossing the line. The traitor unveiled, with nowhere to hide, Betrayal confirmed, they’d no longer abide. File: phreaky.pcap

## Concept

Reproduce the documented solution for Load the pcap file and recover the flag.

## Objective

Reproduce the documented solution for Load the pcap file and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- 💡Solution
- Method 2: Using Python and Scapy
- Method 2: Using Python and Scapy (command 2)
- Method 2: Using Python and Scapy (command 3)

## Tools

python, file, wireshark, tshark, cyberchef

## Phases

### exploitation: 💡Solution

We know the drill by now. We begin with a High-level analysis of the packet capture before a deep dive low-level analysis. The TCP traffic contains Mail (SMTP) and Web (HTTP) traffic. Paying attention to the challenge description there was a hint about decrypting messages. So, we investigate the SMTP traffic further as it is clear-text. We use *Analyze → Follow → TCP Stream:SMTP data* This looked promising. Now we know where the gold is, let’s narrow down our network traffic and inspect SMTP dat

**Expected:** (smtp) && (data-text-lines)
...
(data-text-lines) && (smtp contains "Password")

### analysis: Method 2: Using Python and Scapy

Scapy is a powerful interactive packet manipulation program and library. It allows you to forge or decode packets of a wide number of protocols, send them on the wire, capture them, match requests and replies, and much more. Scapy can also be used for analyzing packet captures in various ways. The following script will help us extract the data we need from the SMTP traffic. I’ve used ipython3(Interactive Python) for this task: Using Scapy modules in an Interactive Python session* Now we have the

```text
from scapy.all import *

# Load the pcap file
packets = rdpcap("phreaky.pcap")

# Filter SMTP packets containing the word "Password"
filtered_packets = [pkt for pkt in packets if TCP in pkt and Raw in pkt and b"Password" in pkt[Raw].load]

# Extract data from filtered packets
email_content = []
for pkt in filtered_packets:
email_content.append(pkt[Raw].load)

# Print extracted email content
for idx, content in enumerate(email_content, start=1):
print(f"Packet {idx}:\n{content.decode('utf-8')}\n{'='*50}\n")
```

**Expected:** reveal folks.

### analysis: Method 2: Using Python and Scapy (command 2)

Scapy is a powerful interactive packet manipulation program and library. It allows you to forge or decode packets of a wide number of protocols, send them on the wire, capture them, match requests and replies, and much more. Scapy can also be used for analyzing packet captures in various ways. The following script will help us extract the data we need from the SMTP traffic. I’ve used ipython3(Interactive Python) for this task: Using Scapy modules in an Interactive Python session* Now we have the

```bash
ls | sort -V

phreaks_plan.pdf.part1
phreaks_plan.pdf.part2
phreaks_plan.pdf.part3
phreaks_plan.pdf.part4
phreaks_plan.pdf.part5
phreaks_plan.pdf.part6
phreaks_plan.pdf.part7
phreaks_plan.pdf.part8
phreaks_plan.pdf.part9
phreaks_plan.pdf.part10
phreaks_plan.pdf.part11
phreaks_plan.pdf.part12
phreaks_plan.pdf.part13
phreaks_plan.pdf.part14
phreaks_plan.pdf.part15
```

**Expected:** reveal folks.

### analysis: Method 2: Using Python and Scapy (command 3)

Scapy is a powerful interactive packet manipulation program and library. It allows you to forge or decode packets of a wide number of protocols, send them on the wire, capture them, match requests and replies, and much more. Scapy can also be used for analyzing packet captures in various ways. The following script will help us extract the data we need from the SMTP traffic. I’ve used ipython3(Interactive Python) for this task: Using Scapy modules in an Interactive Python session* Now we have the

```bash
cat $(ls phreaks_plan.pdf.part* | sort -V) > phreaks_plan.pdf
```

**Expected:** reveal folks.

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `05-forensics/writeups/medium/htb-cyber-apocalypse-ctf-2024-forensics-16f4c9af5c47.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/05-forensics/writeups/medium/htb-cyber-apocalypse-ctf-2024-forensics-16f4c9af5c47.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
