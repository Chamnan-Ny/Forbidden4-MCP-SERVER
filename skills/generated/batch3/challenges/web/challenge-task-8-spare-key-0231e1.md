---
id: challenge-task-8-spare-key-0231e1
name: TASK 8 - Spare Key
description: Help Goose Barry near the pond identify which identity has been granted excessive Owner permissions at the subscription level, violating the principle of least privilege.
category: web
triggers: [task 8 - spare key, file_upload, sans holiday hack challenge 2025, task, spare, key]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2025-8bc7f06786f0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TASK 8 - Spare Key

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2025-8bc7f06786f0.json` (`TECH-8015D7BDE9971939`)
**Source validation:** `imported`

## When to use

- TASK 8 - Spare Key
- file_upload
- SANS Holiday Hack Challenge 2025

## Steps

### 1. PROCEDURE :

🎄 Welcome to the Spare Key! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Someone left a spare key out in the open. Find WHERE it is. Connecting you now... ❄️ Let's start by listing all resource groups $ az group list -o table This will show all resource groups in a readable table format. Now let's find storage accounts in the neighborhood resource group 📦 $ az storage account list --resource-group rg-the-neighborhood -o table This shows what sto Documented artifact: $ az group list -o table Name Location ProvisioningState ------------------- ---------- ------------------- rg-the-neighborhood eastus Succeeded rg-hoa-maintenance eastus Succeeded rg-hoa-clubhouse eastus Succeeded rg-hoa-security eastus Succeeded rg-hoa-landscaping eastus Succeeded

**Expected:** show all resource groups in a readable table format.

### 2. PROCEDURE : (command 2)

🎄 Welcome to the Spare Key! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Someone left a spare key out in the open. Find WHERE it is. Connecting you now... ❄️ Let's start by listing all resource groups $ az group list -o table This will show all resource groups in a readable table format. Now let's find storage accounts in the neighborhood resource group 📦 $ az storage account list --resource-group rg-the-neighborhood -o table This shows what sto Documented artifact: $ az storage account list --resource-group rg-the-neighborhood -o table Name Kind Location ResourceGroup ProvisioningState --------------- ----------- ---------- ------------------- ------------------- neighborhoodhoa StorageV2 eastus rg-the-neighborhood Succeeded hoamaintenance StorageV2 eastus rg-hoa-maintenance Succeeded hoaclubhouse StorageV2 eastus rg-hoa-clubhouse Succeeded hoasecurity BlobStorage eastus rg-hoa-security Succeeded hoalandscaping StorageV2 eastus rg-hoa

**Expected:** show all resource groups in a readable table format.

### 3. PROCEDURE : (command 3)

🎄 Welcome to the Spare Key! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Someone left a spare key out in the open. Find WHERE it is. Connecting you now... ❄️ Let's start by listing all resource groups $ az group list -o table This will show all resource groups in a readable table format. Now let's find storage accounts in the neighborhood resource group 📦 $ az storage account list --resource-group rg-the-neighborhood -o table This shows what sto Documented artifact: neighbor@904d9c9a0781:~$ az storage blob service-properties show --account-name neighborhoodhoa --auth-mode login { "enabled": true, "errorDocument404Path": "404.html", "indexDocument": "index.html" }

**Expected:** show all resource groups in a readable table format.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
