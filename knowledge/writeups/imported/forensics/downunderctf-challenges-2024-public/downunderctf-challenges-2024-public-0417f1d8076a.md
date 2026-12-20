# emuc2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0784ED1EC2150F1F`
> Repository: downunderctf/Challenges_2024_Public
> Original path: forensics/emuc2/src/README.md
> Source: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/forensics/emuc2/src/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Challenges 2024 Public
**Difficulty:** 

## Description

1. Build the challenge container: 2. Run the challenge container 3. Generate the pcap (replace localhost:1337 with the appropriate url for the challenge container): 4. ??? 5. Start the challenge with publish/challenge.pcap :D

## Concept

1. Build the challenge container: 2. Run the challenge container 3. Generate the pcap (replace localhost:1337 with the appropriate url for the challenge container): 4. ??? 5. Start the challenge with publish/challenge.pcap :D

## Objective

Reproduce the documented solution for emuc2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to build this challenge:
- How to build this challenge: (command 2)
- How to build this challenge: (command 3)

## Tools

docker

## Phases

### analysis: How to build this challenge:

1. Build the challenge container: 2. Run the challenge container 3. Generate the pcap (replace localhost:1337 with the appropriate url for the challenge container): 4. ??? 5. Start the challenge with publish/challenge.pcap :D

```bash
cd container

docker build -t chal .
```

### analysis: How to build this challenge: (command 2)

1. Build the challenge container: 2. Run the challenge container 3. Generate the pcap (replace localhost:1337 with the appropriate url for the challenge container): 4. ??? 5. Start the challenge with publish/challenge.pcap :D

```bash
docker run -p 1337:1337 chal

cd ..
```

### analysis: How to build this challenge: (command 3)

1. Build the challenge container: 2. Run the challenge container 3. Generate the pcap (replace localhost:1337 with the appropriate url for the challenge container): 4. ??? 5. Start the challenge with publish/challenge.pcap :D

```bash
cd pcap

docker build -t pcapgen . && docker run -v ./../../publish/:/output/ --net=host pcapgen localhost:1337
```

## Source

- Repository: `downunderctf/Challenges_2024_Public`
- Path: `forensics/emuc2/src/README.md`
- Commit: `f2797a33d8f5851508f37e854afceedf85eee8a3`
- URL: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/forensics/emuc2/src/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
