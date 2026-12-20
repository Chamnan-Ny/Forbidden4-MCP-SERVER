---
id: gap-active-directory-adcs-esc
name: ADCS ESC discovery
description: Enumerate ADCS templates and flag ESC1-ESC13 misconfigurations with Certipy.
category: active-directory
triggers: [adcs, esc1, certipy, certificate template]
tools: [certipy]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [active-directory-category-overview, gap-active-directory-dcsync]
references: [skill:active-directory-category-overview, skill:gap-active-directory-dcsync]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ADCS ESC discovery

Requires `AD_DOMAIN`, `AD_USER`, `AD_PASS` and an authorized CA/DC.

## Steps

### 1. Find vulnerable templates

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
certipy find -u "$AD_USER@$AD_DOMAIN" -p "$AD_PASS" -dc-ip "{target}" \
  -vulnerable -stdout 2>&1 | tee "{workspace}/adcs.txt" | tail -120
```

### 2. Extract ESC findings

```bash
grep -aE 'ESC[0-9]+|Template Name|Enrollee Supplies Subject|flag\{' \
  "{workspace}/adcs.txt" 2>/dev/null | head -60
```

## Expected

A vulnerable template (ESC1/ESC8/etc.) and the CA name needed for a request.
