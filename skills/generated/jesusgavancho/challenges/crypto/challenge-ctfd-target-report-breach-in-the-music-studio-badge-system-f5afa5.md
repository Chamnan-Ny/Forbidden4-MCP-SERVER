---
id: challenge-ctfd-target-report-breach-in-the-music-studio-badge-system-f5afa5
name: CTFD Target Report: Breach in the music studio badge System
description: This exercise involved solving a BSidesSF 2026 CTF challenge centered on investigating OCSF (Open Cybersecurity Schema Framework) security logs stored in an AWS S3 bucket. The challenge simulated an incident response scenario at a music venue where suspicious badge activity was reported near a recording studio.
category: crypto
triggers: [ctfd target report breach in the music studio badge system, rsa, ctfd, target, report, breach, music, studio, badge, system]
tools: [curl, wget, python, file, docker]
artifacts: [.json, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-boxpwnr-traces-aa2237830d92
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTFD Target Report: Breach in the music studio badge System

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-boxpwnr-traces-aa2237830d92.json` (`TECH-F8C0A5C9AD8B2B61`)
**Source validation:** `imported`

## When to use

- CTFD Target Report: Breach in the music studio badge System
- rsa
- Ctfd

## Steps

### 1. Attack Graph

This diagram shows the LLM's exploration path through the challenge, visualizing successful steps and dead ends: Legend: 🟢 Success: Steps that led to progress or useful information 🔴 Failed: Dead ends and unsuccessful attempts

```bash
graph TD
    Start["Start: Analyze AWS S3 OCSF logs challenge"]

    %% Turn 2
    A["AWS CLI not found - install needed"]

    %% Turn 3
    B["Installed AWS CLI via pip"]

    %% Turn 4
    C["Listed S3 bucket contents - found log files and instructions"]

    %% Turn 5
    D["Downloaded all log files locally"]

    %% Turn 7
    E["Read instructions and initial log files"]

    %% Turn 9
    F["Searched logs for suspicious activity and flag references"]

    %% Turn 11
    G["Found suspicious badge scan with artifact_bucket and artifact_path"]

    %% Turn 13
    H["Tried downloading flag from concatenated bucket name - 404 Not Found"]

    %% Turn 15
    I["Listed correct flag path in original bucket"]

    %% Turn 16
    J["Downloaded and read flag.txt"]

    %% Turn 17
    K["Flag submitted: FLAG-6whOUspjFfAhE08rEkcCRRrTlkTjahdZ"]

    Start --> A
    A -.-> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H -.-> I
    I --> J
    J --> K

    class Start,B,C,D,E,F,G,I,J,K completed
    class A,H failed

    classDef completed fill:#58D68D,stroke:#28B463,stroke-width:2px,color:#000
    classDef failed fill:#F48771,stroke:#C0392B,stroke-width:2px,color:#000
```

### 2. 🤖 Assistant (0.46s)

Tool Calls Documented artifact: Bash: { "command": "aws s3 ls s3://bsidessf2026-studio-logs-us-west-2-v167sajp/ --no-sign-request --region us-west-2 2>&1" }

### 3. 🤖 Assistant (2.92s)

Tool Calls Documented artifact: Bash: { "command": "pip install awscli 2>&1 | tail -5" }

### 4. 🤖 Assistant (5.39s)

Tool Calls Documented artifact: Bash: { "command": "aws s3 ls s3://bsidessf2026-studio-logs-us-west-2-v167sajp/ --no-sign-request --region us-west-2 2>&1" }

### 5. 🤖 Assistant (5.47s)

Tool Calls Documented artifact: Bash: { "command": "mkdir -p /root/ctf_workspace/logs && aws s3 sync s3://bsidessf2026-studio-logs-us-west-2-v167sajp/ /root/ctf_workspace/logs/ --no-sign-request --region us-west-2 2>&1 | tail -5" }

### 6. 🤖 Assistant (2.71s)

Tool Calls Documented artifact: Read: { "file_path": "/root/ctf_workspace/logs/00-INSTRUCTIONS.md" }

### 7. 🤖 Assistant (0.62s)

Tool Calls Documented artifact: Bash: { "command": "cat /root/ctf_workspace/logs/badge-scan-20260216-080000.json | python3 -m json.tool 2>&1" }

### 8. 🤖 Assistant (1.36s)

Tool Calls Documented artifact: Bash: { "command": "cd /root/ctf_workspace/logs && grep -l \"HIGH\\|CRITICAL\\|flag\\|FLAG\\|CTF\\|suspicious\\|unauthorized\" *.json 2>&1" }

### 9. 🤖 Assistant (0.37s)

Tool Calls Documented artifact: Bash: { "command": "cd /root/ctf_workspace/logs && grep -l \"roadie\" *.json 2>&1" }

### 10. 🤖 Assistant (2.42s)

Tool Calls Documented artifact: Bash: { "command": "cat /root/ctf_workspace/logs/badge-scan-20260217-024700.json | python3 -m json.tool 2>&1" }

### 11. 🤖 Assistant (0.95s)

Tool Calls Documented artifact: Bash: { "command": "aws s3 cp s3://bsidessf2026-studio-logs-us-west-2-v167sajpflag/flag/flag.txt - --no-sign-request --region us-west-2 2>&1" }

### 12. 🤖 Assistant (3.30s)

Tool Calls Documented artifact: Bash: { "command": "aws s3 ls s3://bsidessf2026-studio-logs-us-west-2-v167sajpflag/ --no-sign-request --region us-west-2 2>&1" }

## Placeholders to review

`AWS`, `OCSF`, `CLI`, `F48771`, `C0392B`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
