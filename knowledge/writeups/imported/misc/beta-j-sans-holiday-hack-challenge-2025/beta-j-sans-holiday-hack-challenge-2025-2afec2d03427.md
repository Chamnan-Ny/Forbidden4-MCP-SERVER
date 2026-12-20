# TASK 7 - Blob Storage Challenge in the Neighborhood

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3F7A65F90449E66`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2025
> Original path: ACT 1/ACT1 - TASK07 - Blob Storage Challenge.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%201/ACT1%20-%20TASK07%20-%20Blob%20Storage%20Challenge.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2025
**Difficulty:** 

## Description

Help the Goose Grace near the pond find which Azure Storage account has been misconfigured to allow public blob access by analyzing the export file.

## Concept

Help the Goose Grace near the pond find which Azure Storage account has been misconfigured to allow public blob access by analyzing the export file.

## Objective

Help the Goose Grace near the pond find which Azure Storage account has been misconfigured to allow public blob access by analyzing the export file.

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

You may not know this but the Azure cli help messages are very easy to access. First, try typing: $ az help | less Next, you've already been configured with credentials. 🔑 $ az account show | less Pipe the output to | less so you can scroll. Press q to exit less. Try: az storage account list | less For more information: https://learn.microsoft.com/en-us/cli/azure/storage/account?view=azure-cli-latest Running the suggested command we can see that one of the returned accounts has "allowBlobPublicA

Documented artifact:
$ az account show | less
{
  "environmentName": "AzureCloud",
  "id": "2b0942f3-9bca-484b-a508-abdae2db5e64",
  "isDefault": true,
  "name": "theneighborhood-sub",
  "state": "Enabled",
  "tenantId": "90a38eda-4006-4dd5-924c-6ca55cacc14d",
  "user": {
    "name": "theneighborhood@theneighborhood.invalid",
    "type": "user"
  }
}
(END)

**Expected:** show | less Pipe the output to | less so you can scroll.

### analysis: PROCEDURE : (command 2)

You may not know this but the Azure cli help messages are very easy to access. First, try typing: $ az help | less Next, you've already been configured with credentials. 🔑 $ az account show | less Pipe the output to | less so you can scroll. Press q to exit less. Try: az storage account list | less For more information: https://learn.microsoft.com/en-us/cli/azure/storage/account?view=azure-cli-latest Running the suggested command we can see that one of the returned accounts has "allowBlobPublicA

Documented artifact:
$ az storage account list | less

  {
    "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/theneighborhood-rg1/providers/Microsoft.Storage/storageAccounts/neighborhood2",
    "kind": "StorageV2",
    "location": "eastus2",
    "name": "neighborhood2",
    "properties": {
      "accessTier": "Cool",
      "allowBlobPublicAccess": true,
      "encryption": {
        "keySource": "Microsoft.Storage",
        "services": {
          "blob": {
            "enabled": false
          }
        }
      },
      "minimumTlsVersion": "TLS1_0"
    },
    "resourceGroup": "theneighborhood-rg1",
    "sku": {
      "name": "Standard_GRS"
    },
    "tags": {
      "owner": "Admin"
    }
  },

**Expected:** show | less Pipe the output to | less so you can scroll.

### analysis: PROCEDURE : (command 3)

You may not know this but the Azure cli help messages are very easy to access. First, try typing: $ az help | less Next, you've already been configured with credentials. 🔑 $ az account show | less Pipe the output to | less so you can scroll. Press q to exit less. Try: az storage account list | less For more information: https://learn.microsoft.com/en-us/cli/azure/storage/account?view=azure-cli-latest Running the suggested command we can see that one of the returned accounts has "allowBlobPublicA

Documented artifact:
$ az storage account show --name neighborhood2 | less
{
  "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/theneighborhood-rg1/providers/Microsoft.Storage/storageAccounts/neighborhood2",
  "name": "neighborhood2",
  "location": "eastus2",
  "kind": "StorageV2",
  "sku": {
    "name": "Standard_GRS"
  },
  "properties": {
    "accessTier": "Cool",
    "allowBlobPublicAccess": true,
    "minimumTlsVersion": "TLS1_0",
    "encryption": {
      "services": {
        "blob": {
          "enabled": false
        }
      },
      "keySource": "Microsoft.Storage"
    }
  },
  "resourceGroup": "theneighborhood-rg1",
  "tags": {
    "owner": "Admin"
  }
}

**Expected:** show | less Pipe the output to | less so you can scroll.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2025`
- Path: `ACT 1/ACT1 - TASK07 - Blob Storage Challenge.md`
- Commit: `ae52c4eae2f1b890bdcd4006494744d391f3b5fe`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%201/ACT1%20-%20TASK07%20-%20Blob%20Storage%20Challenge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
