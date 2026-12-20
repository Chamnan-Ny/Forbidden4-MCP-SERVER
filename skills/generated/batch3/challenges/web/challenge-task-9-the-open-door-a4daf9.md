---
id: challenge-task-9-the-open-door-a4daf9
name: TASK 9 - The Open Door
description: Help Goose Lucas in the hotel parking lot find the dangerously misconfigured Network Security Group rule that's allowing unrestricted internet access to sensitive ports like RDP or SSH.
category: web
triggers: [task 9 - the open door, general, sans holiday hack challenge 2025, task, open, door]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2025-9a8bd77c3559
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TASK 9 - The Open Door

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2025-9a8bd77c3559.json` (`TECH-46AB62EA4DED09D4`)
**Source validation:** `imported`

## When to use

- TASK 9 - The Open Door
- general
- SANS Holiday Hack Challenge 2025

## Steps

### 1. PROCEDURE :

🎄 Welcome to The Open Door Challenge! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Review their network configurations and find what doesn't belong. Connecting you now... ❄️ Welcome back! Let's start by exploring output formats. First, let's see resource groups in JSON format (the default): $ az group list JSON format shows detailed structured data. Great! Now let's see the same data in table format for better readability 👀 $ az group list -o ta Documented artifact: $ az group list [ { "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/theneighborhood-rg1", "location": "eastus", "managedBy": null, "name": "theneighborhood-rg1", "properties": { "provisioningState": "Succeeded" }, "tags": {} }, { "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/theneighborhood-rg2", "location": "westus", "managedBy": null, "name": "theneighborhood-rg2", "properties": { "provisioningState": "Succeeded" }, "t

**Expected:** output formats.

### 2. PROCEDURE : (command 2)

🎄 Welcome to The Open Door Challenge! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Review their network configurations and find what doesn't belong. Connecting you now... ❄️ Welcome back! Let's start by exploring output formats. First, let's see resource groups in JSON format (the default): $ az group list JSON format shows detailed structured data. Great! Now let's see the same data in table format for better readability 👀 $ az group list -o ta Documented artifact: $ az group list -o table Name Location ProvisioningState ------------------- ---------- ------------------- theneighborhood-rg1 eastus Succeeded theneighborhood-rg2 westus Succeeded

**Expected:** output formats.

### 3. PROCEDURE : (command 3)

🎄 Welcome to The Open Door Challenge! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Review their network configurations and find what doesn't belong. Connecting you now... ❄️ Welcome back! Let's start by exploring output formats. First, let's see resource groups in JSON format (the default): $ az group list JSON format shows detailed structured data. Great! Now let's see the same data in table format for better readability 👀 $ az group list -o ta Documented artifact: $ az network nsg list -o table Location Name ResourceGroup ---------- --------------------- ------------------- eastus nsg-web-eastus theneighborhood-rg1 eastus nsg-db-eastus theneighborhood-rg1 eastus nsg-dev-eastus theneighborhood-rg2 eastus nsg-mgmt-eastus theneighborhood-rg2 eastus nsg-production-eastus theneighborhood-rg1

**Expected:** output formats.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
