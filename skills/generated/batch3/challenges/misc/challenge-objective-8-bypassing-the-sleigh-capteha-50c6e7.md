---
id: challenge-objective-8-bypassing-the-sleigh-capteha-50c6e7
name: Objective 8 - Bypassing the Sleigh CAPTEHA
description: First I sat through the suggested youtube video. The video makes use of a convenient but of code at https://github.com/chrisjd20/img_rec_tf_ml_demo This has a helpful README.md file with step-by-step installation and usage instructions Following the instructions in a Linux terminal: Still following the instructions we retrain on the downloaded CAPTEHA image set:
category: misc
triggers: [objective 8 - bypassing the sleigh capteha, general, sans holiday hack challenge 2019, objective, bypassing, sleigh, capteha]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2019-65fd8d8d1046
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Objective 8 - Bypassing the Sleigh CAPTEHA

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2019-65fd8d8d1046.json` (`TECH-2B150DF88B9D6788`)
**Source validation:** `imported`

## When to use

- Objective 8 - Bypassing the Sleigh CAPTEHA
- general
- SANS Holiday Hack Challenge 2019

## Steps

### 1. PROCEDURE:

First I sat through the suggested youtube video. The video makes use of a convenient but of code at https://github.com/chrisjd20/img_rec_tf_ml_demo This has a helpful README.md file with step-by-step installation and usage instructions Following the instructions in a Linux terminal: Still following the instructions we retrain on the downloaded CAPTEHA image set: Documented artifact: > sudo apt install python3 python3-pip -y > sudo python3 -m pip install --upgrade pip > sudo python3 -m pip install --upgrade setuptools > sudo python3 -m pip install --upgrade tensorflow==1.15 > sudo python3 -m pip install tensorflow_hub

### 2. PROCEDURE: (command 2)

First I sat through the suggested youtube video. The video makes use of a convenient but of code at https://github.com/chrisjd20/img_rec_tf_ml_demo This has a helpful README.md file with step-by-step installation and usage instructions Following the instructions in a Linux terminal: Still following the instructions we retrain on the downloaded CAPTEHA image set:

```bash
# python3 retrain.py --image_dir /root/SANS\ Holiday\ Hack\ 2019/img_rec_tf_ml_demo-master/img_rec_tf_ml_demo-master/capteha_images
```

## Placeholders to review

`SANS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
