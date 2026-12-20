# OBJECTIVE 5 - Azure 101

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CADFD63A12289FDE`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2023
> Original path: OBJECTIVE 05 - Azure 101 .md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2005%20-%20Azure%20101%20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2023
**Difficulty:** 

## Description

_Completed by 18.9% of challenge participants_

## Concept

_Completed by 18.9% of challenge participants_

## Objective

_Completed by 18.9% of challenge participants_

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)

## Tools

file

## Phases

### analysis: PROCEDURE :

You may not know this but the Azure cli help messages are very easy to access. First, try typing: $ az help | less ~$ az help | less Next, you've already been configured with credentials. Use 'az' and your 'account' to 'show' your current details and make sure to pipe to less ( | less ) ~$ az account show | less Excellent! Now get a list of resources in Azure. For more information: https://learn.microsoft.com/en-us/cli/azure/group?view=azure-cli-latest ~$ az group list Ok, now use one of the res

Documented artifact:
{
  "environmentName": "AzureCloud",
  "id": "2b0942f3-9bca-484b-a508-abdae2db5e64",
  "isDefault": true,
  "name": "northpole-sub",
  "state": "Enabled",
  "tenantId": "90a38eda-4006-4dd5-924c-6ca55cacc14d",
  "user": {
    "name": "northpole@northpole.invalid",
    "type": "user"
  }
}

**Expected:** show' your current details and make sure to pipe to less ( | less ) ~$ az account show | less Excellent! Now get a list of resources in Azure.

### analysis: PROCEDURE : (command 2)

You may not know this but the Azure cli help messages are very easy to access. First, try typing: $ az help | less ~$ az help | less Next, you've already been configured with credentials. Use 'az' and your 'account' to 'show' your current details and make sure to pipe to less ( | less ) ~$ az account show | less Excellent! Now get a list of resources in Azure. For more information: https://learn.microsoft.com/en-us/cli/azure/group?view=azure-cli-latest ~$ az group list Ok, now use one of the res

Documented artifact:
{
    "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/northpole-rg1",
    "location": "eastus",
    "managedBy": null,
    "name": "northpole-rg1",
    "properties": {
      "provisioningState": "Succeeded"
    },
    "tags": {}
  },
  {
    "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/northpole-rg2",
    "location": "westus",
    "managedBy": null,
    "name": "northpole-rg2",
    "properties": {
      "provisioningState": "Succeeded"
    },
    "tags": {}
  }

**Expected:** show' your current details and make sure to pipe to less ( | less ) ~$ az account show | less Excellent! Now get a list of resources in Azure.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2023`
- Path: `OBJECTIVE 05 - Azure 101 .md`
- Commit: `ca1bcfe001b310f6186a0b959ae05824e829dd6e`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2005%20-%20Azure%20101%20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
