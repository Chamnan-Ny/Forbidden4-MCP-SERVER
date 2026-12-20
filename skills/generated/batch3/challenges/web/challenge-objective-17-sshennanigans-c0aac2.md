---
id: challenge-objective-17-sshennanigans-c0aac2
name: OBJECTIVE 17 - SSHennanigans
description: _Completed by 4.63% of challenge participants_
category: web
triggers: [objective 17 - sshennanigans, general, sans holiday hack challenge 2023, objective, sshennanigans]
tools: [curl, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2023-a3e9f37c6565
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 17 - SSHennanigans

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2023-a3e9f37c6565.json` (`TECH-CC5EA7E133232AFC`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 17 - SSHennanigans
- general
- SANS Holiday Hack Challenge 2023

## Steps

### 1. PROCEDURE :

Alabaster Snowball tells us that he needs our help with his “fancy new Azure server” at ssh-server-vm.santaworkshopgeeseislands.org. He also tells us that with the help of ChatNPT he has created a website that automatically generates certificates for users and that the website is found at: https://northpole-ssh-certs-fa.azurewebsites.net/api/create-cert?code=candy-cane-twirl. This video by Thomas Bouve is very helpful to get started with this one. First order of business is to go ahead and creat

```bash
Ssh-keygen -C ‘SSH Certificate CA’ -f ca
```

**Expected:** monitor@ssh-server-vm:/etc/ssh/auth_principals$ cat alabaster monitor admin elf ... "resourceGroupName": "northpole-rg1", "resourceId": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/northpole-rg1/providers/Microsoft.Compute/virtualMachines/ssh-server-vm", "subscriptionId": "2b0942f3-9bca-484b-a508-abdae2db5e64",

### 2. PROCEDURE : (command 2)

Alabaster Snowball tells us that he needs our help with his “fancy new Azure server” at ssh-server-vm.santaworkshopgeeseislands.org. He also tells us that with the help of ChatNPT he has created a website that automatically generates certificates for users and that the website is found at: https://northpole-ssh-certs-fa.azurewebsites.net/api/create-cert?code=candy-cane-twirl. This video by Thomas Bouve is very helpful to get started with this one. First order of business is to go ahead and creat

```bash
ssh -i ca -i SSHCert.pub monitor@ssh-server-vm.santaworkshopgeeseislands.org
```

**Expected:** monitor@ssh-server-vm:/etc/ssh/auth_principals$ cat alabaster monitor admin elf ... "resourceGroupName": "northpole-rg1", "resourceId": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/northpole-rg1/providers/Microsoft.Compute/virtualMachines/ssh-server-vm", "subscriptionId": "2b0942f3-9bca-484b-a508-abdae2db5e64",

### 3. PROCEDURE : (command 3)

Alabaster Snowball tells us that he needs our help with his “fancy new Azure server” at ssh-server-vm.santaworkshopgeeseislands.org. He also tells us that with the help of ChatNPT he has created a website that automatically generates certificates for users and that the website is found at: https://northpole-ssh-certs-fa.azurewebsites.net/api/create-cert?code=candy-cane-twirl. This video by Thomas Bouve is very helpful to get started with this one. First order of business is to go ahead and creat

```bash
curl -s -H Metadata:true --noproxy "*" "http://{target_ip}/metadata/instance?api-version=2021-02-01" | jq
```

**Expected:** monitor@ssh-server-vm:/etc/ssh/auth_principals$ cat alabaster monitor admin elf ... "resourceGroupName": "northpole-rg1", "resourceId": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/northpole-rg1/providers/Microsoft.Compute/virtualMachines/ssh-server-vm", "subscriptionId": "2b0942f3-9bca-484b-a508-abdae2db5e64",

## Placeholders to review

`SSH`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
