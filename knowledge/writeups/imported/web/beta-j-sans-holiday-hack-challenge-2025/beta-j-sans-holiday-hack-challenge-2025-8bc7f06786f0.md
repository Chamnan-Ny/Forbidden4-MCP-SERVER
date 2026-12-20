# TASK 8 - Spare Key

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8015D7BDE9971939`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2025
> Original path: ACT 1/ACT1 - TASK08 - Spare Key.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%201/ACT1%20-%20TASK08%20-%20Spare%20Key.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** SANS Holiday Hack Challenge 2025
**Difficulty:** 

## Description

Help Goose Barry near the pond identify which identity has been granted excessive Owner permissions at the subscription level, violating the principle of least privilege.

## Concept

Help Goose Barry near the pond identify which identity has been granted excessive Owner permissions at the subscription level, violating the principle of least privilege.

## Objective

Help Goose Barry near the pond identify which identity has been granted excessive Owner permissions at the subscription level, violating the principle of least privilege.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Tools

file

## Phases

### analysis: PROCEDURE :

🎄 Welcome to the Spare Key! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Someone left a spare key out in the open. Find WHERE it is. Connecting you now... ❄️ Let's start by listing all resource groups $ az group list -o table This will show all resource groups in a readable table format. Now let's find storage accounts in the neighborhood resource group 📦 $ az storage account list --resource-group rg-the-neighborhood -o table This shows what sto

Documented artifact:
$ az group list -o table
Name                 Location    ProvisioningState
-------------------  ----------  -------------------
rg-the-neighborhood  eastus      Succeeded
rg-hoa-maintenance   eastus      Succeeded
rg-hoa-clubhouse     eastus      Succeeded
rg-hoa-security      eastus      Succeeded
rg-hoa-landscaping   eastus      Succeeded

**Expected:** show all resource groups in a readable table format.

### analysis: PROCEDURE : (command 2)

🎄 Welcome to the Spare Key! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Someone left a spare key out in the open. Find WHERE it is. Connecting you now... ❄️ Let's start by listing all resource groups $ az group list -o table This will show all resource groups in a readable table format. Now let's find storage accounts in the neighborhood resource group 📦 $ az storage account list --resource-group rg-the-neighborhood -o table This shows what sto

Documented artifact:
$ az storage account list --resource-group rg-the-neighborhood -o table
Name             Kind         Location    ResourceGroup        ProvisioningState
---------------  -----------  ----------  -------------------  -------------------
neighborhoodhoa  StorageV2    eastus      rg-the-neighborhood  Succeeded
hoamaintenance   StorageV2    eastus      rg-hoa-maintenance   Succeeded
hoaclubhouse     StorageV2    eastus      rg-hoa-clubhouse     Succeeded
hoasecurity      BlobStorage  eastus      rg-hoa-security      Succeeded
hoalandscaping   StorageV2    eastus      rg-hoa-landscaping   Succeeded

**Expected:** show all resource groups in a readable table format.

### analysis: PROCEDURE : (command 3)

🎄 Welcome to the Spare Key! 🎄 You're connected to a read-only Azure CLI session in "The Neighborhood" tenant. Your mission: Someone left a spare key out in the open. Find WHERE it is. Connecting you now... ❄️ Let's start by listing all resource groups $ az group list -o table This will show all resource groups in a readable table format. Now let's find storage accounts in the neighborhood resource group 📦 $ az storage account list --resource-group rg-the-neighborhood -o table This shows what sto

Documented artifact:
neighbor@904d9c9a0781:~$ az storage blob service-properties show --account-name neighborhoodhoa --auth-mode login
{
  "enabled": true,
  "errorDocument404Path": "404.html",
  "indexDocument": "index.html"
}

**Expected:** show all resource groups in a readable table format.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2025`
- Path: `ACT 1/ACT1 - TASK08 - Spare Key.md`
- Commit: `ae52c4eae2f1b890bdcd4006494744d391f3b5fe`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%201/ACT1%20-%20TASK08%20-%20Spare%20Key.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
