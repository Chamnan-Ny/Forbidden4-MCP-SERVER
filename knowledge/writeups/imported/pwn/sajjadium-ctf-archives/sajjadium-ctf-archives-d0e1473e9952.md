# chat app

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-730F714DFE24A646`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/BuckeyeCTF/2023/pwn/chat_app/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/BuckeyeCTF/2023/pwn/chat_app/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

ath0 This is really, truly, the most horribly unsafe thing you can do in Rust. The guardrails here are dental floss. The Rustmonicon chat ===== Important: the client is vulnerable (and has the flag). We do not recommend connecting the client to untrusted servers. The instancer is designed so that only you (your IP) can connect to your server instance, but you are using the client at your own risk. If you want to replicate the full remote (instancer) setup: You are not intended to exploit the instancer, so its operation is explained here: Connect to the instancer the IP and port specified in the challenge description. The instancer will direct you to another port, where the server binary is listening. The instancer will then immediately connect the client to the same server. You are provided with the stdout of the server. The private Client IP is provided just so you can identify that the

## Concept

ath0 This is really, truly, the most horribly unsafe thing you can do in Rust. The guardrails here are dental floss. The Rustmonicon chat ===== Important: the client is vulnerable (and has the flag). We do not recommend connecting the client to untrusted servers. The instancer is designed so that only you (your IP) can connect to your server instance, but you are using the client at your own risk. If you want to replicate the full remote (instancer) setup: You are not intended to exploit the instancer, so its operation is explained here: Connect to the instancer the IP and port specified in the challenge description. The instancer will direct you to another port, where the server binary is listening. The instancer will then immediately connect the client to the same server. You are provided with the stdout of the server. The private Client IP is provided just so you can identify that the

## Objective

Reproduce the documented solution for chat app and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
docker-compose up
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** == proof-of-work: disabled ==
[*] Queued in position 0
[+] Handling your job now

[*] ip = {target_ip}
[*] port = 7002

[*] This instance will stay up for 300 seconds
[*] Starting...
Listening on port 8000
[*] Client IP: {target_ip}
New connection from Ok({target_ip}:39596)

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/BuckeyeCTF/2023/pwn/chat_app/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/BuckeyeCTF/2023/pwn/chat_app/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
