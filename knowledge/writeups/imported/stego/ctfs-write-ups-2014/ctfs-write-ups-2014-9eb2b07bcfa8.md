# Sharif University Quals CTF 2014: Hidden Message

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61D84FB34017D8D5`
> Repository: ctfs/write-ups-2014
> Original path: su-ctf-quals-2014/hidden_message/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/hidden_message/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Su CTF Quals 2014
**Difficulty:** 

## Description

The pcap contains an UDP exchange with an excerpt of the Classical Physics Wiki page. We can extract the payload using this command: That's not quite it. Let's try to invert the binary output using tr before evaluating the binary output: Success! The flag is Heisenberg!

## Concept

The pcap contains an UDP exchange with an excerpt of the Classical Physics Wiki page. We can extract the payload using this command: That's not quite it. Let's try to invert the binary output using tr before evaluating the binary output: Success! The flag is Heisenberg!

## Objective

Reproduce the documented solution for Sharif University Quals CTF 2014: Hidden Message and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

tshark

## Phases

### analysis: Write-up

The pcap contains an UDP exchange with an excerpt of the Classical Physics Wiki page. We can extract the payload using this command: That's not quite it. Let's try to invert the binary output using tr before evaluating the binary output: Success! The flag is Heisenberg!

```bash
tshark -r hidden-message.pcap -Tfields -e data | xxd -r -p
In contrast to classical physics modern physics is a slightly looser term which may refer to just quantum physics or to 20th and 21st century physics in general and so always includes quantum theory and may include relativity
A physical system on the classical level is a physical system in which the laws of classical physics are valid There are no restrictions on the application of classical principles but practically the scale of classical physics is the level of isolated atoms and molecules on upwards including the macroscopic and astronomical realm Inside the atom and among atoms in a molecule the laws of classical physics break down and generally do not provide a correct description
Moreover the classical theory of electromagnetic radiation is somewhat limited in its ability to provide correct descriptions since quantum effects are observable in more everyday circumstances than quantum effects of matter Unlike quantum physics classical physics is generally characterized by the principle of complete determinism although the Manyworlds interpretation of quantum mechanics is in a sense deterministic
Mathematically classical physics equations are ones in which Plancks constant does not appear According to the correspondence principle and Ehrenfests theorem as a system becomes larger or more massive action  Plancks constant the classical dynamics tends to emerge with some exceptions such as superfluidity This is why we can usually ignore quantum mechanics when dealing with everyday objects instead the classical description will suffice However one of the most vigorous ongoing fields of research in physics is classicalquantum correspondence This field of research is concerned with the discovery of how the laws of quantum physics give rise to classical physics in the limit of the large scales of the classical le
```

### analysis: Write-up (command 2)

The pcap contains an UDP exchange with an excerpt of the Classical Physics Wiki page. We can extract the payload using this command: That's not quite it. Let's try to invert the binary output using tr before evaluating the binary output: Success! The flag is Heisenberg!

```bash
tshark -r hidden-message.pcap -Tfields -e udp.srcport | while read port; do echo -n ${port: -1}; done | perl -lpe '$_=pack"B*",$_'
??????????
```

### analysis: Write-up (command 3)

The pcap contains an UDP exchange with an excerpt of the Classical Physics Wiki page. We can extract the payload using this command: That's not quite it. Let's try to invert the binary output using tr before evaluating the binary output: Success! The flag is Heisenberg!

```bash
tshark -r hidden-message.pcap -Tfields -e udp.srcport | while read port; do echo -n ${port: -1}; done | tr 01 10 | perl -lpe '$_=pack"B*",$_'
Heisenberg
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `su-ctf-quals-2014/hidden_message/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/hidden_message/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
