---
id: challenge-objective-5-recover-the-cloud-ring-069e92
name: OBJECTIVE 5 - Recover the Cloud Ring
description: Use Trufflehog to find secrets in a Git repo. Work with Jill Underpole in the Cloud Ring for hints. What’s the name of the file that has AWS credentials?
category: crypto
triggers: [objective 5 - recover the cloud ring, general, sans holiday hack challenge 2022, objective, recover, cloud, ring]
tools: [file, git]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2022-a8d0e123832a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 5 - Recover the Cloud Ring

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2022-a8d0e123832a.json` (`TECH-956C92A1A634F4CC`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 5 - Recover the Cloud Ring
- general
- SANS Holiday Hack Challenge 2022

## Steps

### 1. PROCEDURE :

First, we use Trufflehog to look through the git repository: The first result it gives us indicates that AWS credentials have been detected in a file called put_policy.py but it’s not in the latest commit. So we can clone the repository using git clone https://haugfactory.com/asnowball/aws_scripts.git and have a look at the contents of put_policy.py with the commit hash we got from Trufflehog by running git show 106d33e1ffd53eea753c1365eafc6588398279b5 inside the aws_scripts folder we just clone

```bash
Found unverified result 🐷🔑❓
Detector Type: AWS
Decoder Type: PLAIN
Raw result: <REDACTED_TOKEN>
Line: 6
Commit: 106d33e1ffd53eea753c1365eafc6588398279b5
File: put_policy.py
Email: asnowball 
Repository: https://haugfactory.com/asnowball/aws_scripts.git
Timestamp: 2022-09-07 07:53:12 -0700 -0700
```

**Expected:** ~$ trufflehog git https://haugfactory.com/asnowball/aws_scripts.git ... All we need to do know is configure these credentials by running `aws configure` and running `aws sts get-caller-identity`. From the output we can see that our username is `haug` and we can plug this in the next command to get the list of attached user policies: ... We now know that our policy’s arn is `arn:aws:iam::602123424321:policy/TIER1_READONLY_POLICY`. We can use this to get the policy assigned to our user by running:

## Placeholders to review

`AWS`, `PLAIN`, `REDACTED_TOKEN`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
