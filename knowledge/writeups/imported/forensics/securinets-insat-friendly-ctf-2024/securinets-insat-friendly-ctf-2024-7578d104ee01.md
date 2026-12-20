# random puzzle 433 - Malware Analysis Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2DB084E205423A01`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Forensics/random puzzle/readme.md
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Forensics/random%20puzzle/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

Someone hacked into our servers and stole a critical piece of information. we got the script he used to get the data but we still cant find what he stole. Hints: the shuffling is reversible. You just need to find the seed in the packets file.

## Concept

Someone hacked into our servers and stole a critical piece of information. we got the script he used to get the data but we still cant find what he stole. Hints: the shuffling is reversible. You just need to find the seed in the packets file.

## Objective

Reproduce the documented solution for random puzzle 433 - Malware Analysis Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Initial Analysis (command 3)

## Tools

python, file, wireshark

## Phases

### analysis: Initial Analysis

For this task, the player is given a capture file and the script used to transmit the packets. Opening the capture file with wireshark wont reveal much except a long tcp stream. Let's start by analysing the python code. Reading the first few lines reveal that this script is sending a png over TCP to the localhost address from port 25000 to port 12345. It then sets the seed as the return value of time.time() floored using the math.floor() function. This function returns the local time in linux ep

```py
from scapy.all import *
import time
from math import floor

# Define the target IP and port
target_ip = "127.0.0.1"
target_port = 12345

# Path to the image file
image_path = "flag.png"

# Create the TCP connection (just send the data without handshaking)
src_port = 25000
```

**Expected:** ['d', 'b', 'c', 'e', 'a']
[ 3 ,  1 ,  2 ,  4 ,  0 ]

### analysis: Initial Analysis (command 2)

For this task, the player is given a capture file and the script used to transmit the packets. Opening the capture file with wireshark wont reveal much except a long tcp stream. Let's start by analysing the python code. Reading the first few lines reveal that this script is sending a png over TCP to the localhost address from port 25000 to port 12345. It then sets the seed as the return value of time.time() floored using the math.floor() function. This function returns the local time in linux ep

```py
# Use the current time as a random seed
random.seed(floor(time.time()))

# Read the image file and split it into chunks
chunk_size = 1024  # Fixed chunk size
chunks = []

with open(image_path, "rb") as img_file:
    while True:
        data_chunk = img_file.read(chunk_size)
        if not data_chunk:
            break
        chunks.append(data_chunk)

# Randomize the order of the chunks
random.shuffle(chunks)
```

**Expected:** ['d', 'b', 'c', 'e', 'a']
[ 3 ,  1 ,  2 ,  4 ,  0 ]

### analysis: Initial Analysis (command 3)

For this task, the player is given a capture file and the script used to transmit the packets. Opening the capture file with wireshark wont reveal much except a long tcp stream. Let's start by analysing the python code. Reading the first few lines reveal that this script is sending a png over TCP to the localhost address from port 25000 to port 12345. It then sets the seed as the return value of time.time() floored using the math.floor() function. This function returns the local time in linux ep

```py
# Send the randomized chunks over TCP
seq_num = random.randint(0, 10000)  # Random initial sequence number
for data_chunk in chunks:
    packet = IP(dst=target_ip) / TCP(sport=src_port, dport=target_port, flags='P', seq=seq_num) / Raw(load=data_chunk)
    send(packet)
    seq_num += len(data_chunk)  # Update sequence number for each chunk

print("Image sent successfully in randomized order!")
```

**Expected:** ['d', 'b', 'c', 'e', 'a']
[ 3 ,  1 ,  2 ,  4 ,  0 ]

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Forensics/random puzzle/readme.md`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Forensics/random%20puzzle/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
