---
id: challenge-task-7-blob-storage-challenge-in-the-neighborhood-295f20
name: TASK 7 - Blob Storage Challenge in the Neighborhood
description: Help the Goose Grace near the pond find which Azure Storage account has been misconfigured to allow public blob access by analyzing the export file.
category: misc
triggers: [task 7 - blob storage challenge in the neighborhood, general, sans holiday hack challenge 2025, task, blob, storage, challenge, neighborhood]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2025-2afec2d03427
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TASK 7 - Blob Storage Challenge in the Neighborhood

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2025-2afec2d03427.json` (`TECH-F3F7A65F90449E66`)
**Source validation:** `imported`

## When to use

- TASK 7 - Blob Storage Challenge in the Neighborhood
- general
- SANS Holiday Hack Challenge 2025

## Steps

### 1. PROCEDURE :

You may not know this but the Azure cli help messages are very easy to access. First, try typing: $ az help | less Next, you've already been configured with credentials. 🔑 $ az account show | less Pipe the output to | less so you can scroll. Press q to exit less. Try: az storage account list | less For more information: https://learn.microsoft.com/en-us/cli/azure/storage/account?view=azure-cli-latest Running the suggested command we can see that one of the returned accounts has "allowBlobPublicA Documented artifact: $ az account show | less { "environmentName": "AzureCloud", "id": "2b0942f3-9bca-484b-a508-abdae2db5e64", "isDefault": true, "name": "theneighborhood-sub", "state": "Enabled", "tenantId": "90a38eda-4006-4dd5-924c-6ca55cacc14d", "user": { "name": "theneighborhood@theneighborhood.invalid", "type": "user" } } (END)

**Expected:** show | less Pipe the output to | less so you can scroll.

### 2. PROCEDURE : (command 2)

You may not know this but the Azure cli help messages are very easy to access. First, try typing: $ az help | less Next, you've already been configured with credentials. 🔑 $ az account show | less Pipe the output to | less so you can scroll. Press q to exit less. Try: az storage account list | less For more information: https://learn.microsoft.com/en-us/cli/azure/storage/account?view=azure-cli-latest Running the suggested command we can see that one of the returned accounts has "allowBlobPublicA Documented artifact: $ az storage account list | less { "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/theneighborhood-rg1/providers/Microsoft.Storage/storageAccounts/neighborhood2", "kind": "StorageV2", "location": "eastus2", "name": "neighborhood2", "properties": { "accessTier": "Cool", "allowBlobPublicAccess": true, "encryption": { "keySource": "Microsoft.Storage", "services": { "blob": { "enabled": false } } }, "minimumTlsVersion": "TLS1_0" }, "resourceGroup": "th

**Expected:** show | less Pipe the output to | less so you can scroll.

### 3. PROCEDURE : (command 3)

You may not know this but the Azure cli help messages are very easy to access. First, try typing: $ az help | less Next, you've already been configured with credentials. 🔑 $ az account show | less Pipe the output to | less so you can scroll. Press q to exit less. Try: az storage account list | less For more information: https://learn.microsoft.com/en-us/cli/azure/storage/account?view=azure-cli-latest Running the suggested command we can see that one of the returned accounts has "allowBlobPublicA Documented artifact: $ az storage account show --name neighborhood2 | less { "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/theneighborhood-rg1/providers/Microsoft.Storage/storageAccounts/neighborhood2", "name": "neighborhood2", "location": "eastus2", "kind": "StorageV2", "sku": { "name": "Standard_GRS" }, "properties": { "accessTier": "Cool", "allowBlobPublicAccess": true, "minimumTlsVersion": "TLS1_0", "encryption": { "services": { "blob": { "enabled": false } }, "k

**Expected:** show | less Pipe the output to | less so you can scroll.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
