---
id: challenge-objective-5-azure-101-9582e9
name: OBJECTIVE 5 - Azure 101
description: _Completed by 18.9% of challenge participants_
category: misc
triggers: [objective 5 - azure 101, general, sans holiday hack challenge 2023, objective, azure]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2023-38637aabe1e4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 5 - Azure 101

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2023-38637aabe1e4.json` (`TECH-CADFD63A12289FDE`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 5 - Azure 101
- general
- SANS Holiday Hack Challenge 2023

## Steps

### 1. PROCEDURE :

You may not know this but the Azure cli help messages are very easy to access. First, try typing: $ az help | less ~$ az help | less Next, you've already been configured with credentials. Use 'az' and your 'account' to 'show' your current details and make sure to pipe to less ( | less ) ~$ az account show | less Excellent! Now get a list of resources in Azure. For more information: https://learn.microsoft.com/en-us/cli/azure/group?view=azure-cli-latest ~$ az group list Ok, now use one of the res Documented artifact: { "environmentName": "AzureCloud", "id": "2b0942f3-9bca-484b-a508-abdae2db5e64", "isDefault": true, "name": "northpole-sub", "state": "Enabled", "tenantId": "90a38eda-4006-4dd5-924c-6ca55cacc14d", "user": { "name": "northpole@northpole.invalid", "type": "user" } }

**Expected:** show' your current details and make sure to pipe to less ( | less ) ~$ az account show | less Excellent! Now get a list of resources in Azure.

### 2. PROCEDURE : (command 2)

You may not know this but the Azure cli help messages are very easy to access. First, try typing: $ az help | less ~$ az help | less Next, you've already been configured with credentials. Use 'az' and your 'account' to 'show' your current details and make sure to pipe to less ( | less ) ~$ az account show | less Excellent! Now get a list of resources in Azure. For more information: https://learn.microsoft.com/en-us/cli/azure/group?view=azure-cli-latest ~$ az group list Ok, now use one of the res Documented artifact: { "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/northpole-rg1", "location": "eastus", "managedBy": null, "name": "northpole-rg1", "properties": { "provisioningState": "Succeeded" }, "tags": {} }, { "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/northpole-rg2", "location": "westus", "managedBy": null, "name": "northpole-rg2", "properties": { "provisioningState": "Succeeded" }, "tags": {} }

**Expected:** show' your current details and make sure to pipe to less ( | less ) ~$ az account show | less Excellent! Now get a list of resources in Azure.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
