# TASK 9 - The Open Door

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46AB62EA4DED09D4`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2025
> Original path: ACT 1/ACT1 - TASK09 - The Open Door.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%201/ACT1%20-%20TASK09%20-%20The%20Open%20Door.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2025
**Difficulty:** 

## Description

Help Goose Lucas in the hotel parking lot find the dangerously misconfigured Network Security Group rule that's allowing unrestricted internet access to sensitive ports like RDP or SSH.

## Concept

Help Goose Lucas in the hotel parking lot find the dangerously misconfigured Network Security Group rule that's allowing unrestricted internet access to sensitive ports like RDP or SSH.

## Objective

Help Goose Lucas in the hotel parking lot find the dangerously misconfigured Network Security Group rule that's allowing unrestricted internet access to sensitive ports like RDP or SSH.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Phases

### analysis: PROCEDURE :

🎄 Welcome to The Open Door Challenge! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Review their network configurations and find what doesn't belong. Connecting you now... ❄️ Welcome back! Let's start by exploring output formats. First, let's see resource groups in JSON format (the default): $ az group list JSON format shows detailed structured data. Great! Now let's see the same data in table format for better readability 👀 $ az group list -o ta

Documented artifact:
$ az group list
[
  {
    "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/theneighborhood-rg1",
    "location": "eastus",
    "managedBy": null,
    "name": "theneighborhood-rg1",
    "properties": {
      "provisioningState": "Succeeded"
    },
    "tags": {}
  },
  {
    "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/theneighborhood-rg2",
    "location": "westus",
    "managedBy": null,
    "name": "theneighborhood-rg2",
    "properties": {
      "provisioningState": "Succeeded"
    },
    "tags": {}
  }
]

**Expected:** output formats.

### analysis: PROCEDURE : (command 2)

🎄 Welcome to The Open Door Challenge! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Review their network configurations and find what doesn't belong. Connecting you now... ❄️ Welcome back! Let's start by exploring output formats. First, let's see resource groups in JSON format (the default): $ az group list JSON format shows detailed structured data. Great! Now let's see the same data in table format for better readability 👀 $ az group list -o ta

Documented artifact:
$ az group list -o table
Name                 Location    ProvisioningState
-------------------  ----------  -------------------
theneighborhood-rg1  eastus      Succeeded
theneighborhood-rg2  westus      Succeeded

**Expected:** output formats.

### analysis: PROCEDURE : (command 3)

🎄 Welcome to The Open Door Challenge! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Review their network configurations and find what doesn't belong. Connecting you now... ❄️ Welcome back! Let's start by exploring output formats. First, let's see resource groups in JSON format (the default): $ az group list JSON format shows detailed structured data. Great! Now let's see the same data in table format for better readability 👀 $ az group list -o ta

Documented artifact:
$ az network nsg list -o table
Location    Name                   ResourceGroup
----------  ---------------------  -------------------
eastus      nsg-web-eastus         theneighborhood-rg1
eastus      nsg-db-eastus          theneighborhood-rg1
eastus      nsg-dev-eastus         theneighborhood-rg2
eastus      nsg-mgmt-eastus        theneighborhood-rg2
eastus      nsg-production-eastus  theneighborhood-rg1

**Expected:** output formats.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2025`
- Path: `ACT 1/ACT1 - TASK09 - The Open Door.md`
- Commit: `ae52c4eae2f1b890bdcd4006494744d391f3b5fe`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%201/ACT1%20-%20TASK09%20-%20The%20Open%20Door.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
