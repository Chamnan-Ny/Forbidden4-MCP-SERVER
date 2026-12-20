---
id: challenge-task-10-owner-24a3b4
name: TASK 10 - Owner
description: Help Goose James near the park discover the accidentally leaked SAS token in a public JavaScript file and determine what Azure Storage resource it exposes and what permissions it grants.
category: misc
triggers: [task 10 - owner, general, sans holiday hack challenge 2025, task, owner]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2025-718ef2584170
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TASK 10 - Owner

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2025-718ef2584170.json` (`TECH-0BA69C2116939201`)
**Source validation:** `imported`

## When to use

- TASK 10 - Owner
- general
- SANS Holiday Hack Challenge 2025

## Steps

### 1. PROCEDURE :

Let's learn some more Azure CLI, the --query parameter with JMESPath syntax! $ az account list --query "[].name" Here, [] loops through each item, .name grabs the name field You can do some more advanced queries using conditional filtering with custom output. $ az account list --query "[?state=='Enabled'].{Name:name, ID:id}" Cool! 😎 [?condition] filters what you want, {custom:fields} makes clean output ✨ Let's take a look at the Owner's of the first listed subscription 🔍. Pass in the first subsc Documented artifact: $ az account list --query "[].name" [ "theneighborhood-sub", "theneighborhood-sub-2", "theneighborhood-sub-3", "theneighborhood-sub-4" ]

**Expected:** $ az ad group member list --group 6b982f2f-78a0-44a8-b915-79240b2b4796 -o table | less

### 2. PROCEDURE : (command 2)

Let's learn some more Azure CLI, the --query parameter with JMESPath syntax! $ az account list --query "[].name" Here, [] loops through each item, .name grabs the name field You can do some more advanced queries using conditional filtering with custom output. $ az account list --query "[?state=='Enabled'].{Name:name, ID:id}" Cool! 😎 [?condition] filters what you want, {custom:fields} makes clean output ✨ Let's take a look at the Owner's of the first listed subscription 🔍. Pass in the first subsc Documented artifact: $ az account list --query "[?state=='Enabled'].{Name:name, ID:id}" [ { "ID": "2b0942f3-9bca-484b-a508-abdae2db5e64", "Name": "theneighborhood-sub" }, { "ID": "4d9dbf2a-90b4-4d40-a97f-dc51f3c3d46e", "Name": "theneighborhood-sub-2" }, { "ID": "065cc24a-077e-40b9-b666-2f4dd9f3a617", "Name": "theneighborhood-sub-3" }, { "ID": "681c0111-ca84-47b2-808d-d8be2325b380", "Name": "theneighborhood-sub-4" } ]

**Expected:** $ az ad group member list --group 6b982f2f-78a0-44a8-b915-79240b2b4796 -o table | less

### 3. PROCEDURE : (command 3)

Let's learn some more Azure CLI, the --query parameter with JMESPath syntax! $ az account list --query "[].name" Here, [] loops through each item, .name grabs the name field You can do some more advanced queries using conditional filtering with custom output. $ az account list --query "[?state=='Enabled'].{Name:name, ID:id}" Cool! 😎 [?condition] filters what you want, {custom:fields} makes clean output ✨ Let's take a look at the Owner's of the first listed subscription 🔍. Pass in the first subsc Documented artifact: $ az role assignment list --scope "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64" --query [?roleDefinition=='Owner'] [ { "condition": "null", "conditionVersion": "null", "createdBy": "85b095fa-a9b4-4bdc-a3af-c9f95ebb8dd6", "createdOn": "2025-09-10T15:45:12.439266+00:00", "delegatedManagedIdentityResourceId": "null", "description": "null", "id": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/providers/Microsoft.Authorization/roleAssignments/b1c69caa-a4d6-449a-a09

**Expected:** $ az ad group member list --group 6b982f2f-78a0-44a8-b915-79240b2b4796 -o table | less

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
