# OBJECTIVE 17 - SSHennanigans

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC5EA7E133232AFC`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2023
> Original path: OBJECTIVE 17 - SSHennanigans .md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2017%20-%20SSHennanigans%20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2023
**Difficulty:** 

## Description

_Completed by 4.63% of challenge participants_

## Concept

_Completed by 4.63% of challenge participants_

## Objective

_Completed by 4.63% of challenge participants_

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Tools

curl, file

## Phases

### analysis: PROCEDURE :

Alabaster Snowball tells us that he needs our help with his “fancy new Azure server” at ssh-server-vm.santaworkshopgeeseislands.org. He also tells us that with the help of ChatNPT he has created a website that automatically generates certificates for users and that the website is found at: https://northpole-ssh-certs-fa.azurewebsites.net/api/create-cert?code=candy-cane-twirl. This video by Thomas Bouve is very helpful to get started with this one. First order of business is to go ahead and creat

```bash
Ssh-keygen -C ‘SSH Certificate CA’ -f ca
```

**Expected:** monitor@ssh-server-vm:/etc/ssh/auth_principals$ cat alabaster monitor 
admin
elf
...
"resourceGroupName": "northpole-rg1",   
"resourceId": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/northpole-rg1/providers/Microsoft.Compute/virtualMachines/ssh-server-vm",   
    "subscriptionId": "2b0942f3-9bca-484b-a508-abdae2db5e64",

### analysis: PROCEDURE : (command 2)

Alabaster Snowball tells us that he needs our help with his “fancy new Azure server” at ssh-server-vm.santaworkshopgeeseislands.org. He also tells us that with the help of ChatNPT he has created a website that automatically generates certificates for users and that the website is found at: https://northpole-ssh-certs-fa.azurewebsites.net/api/create-cert?code=candy-cane-twirl. This video by Thomas Bouve is very helpful to get started with this one. First order of business is to go ahead and creat

```bash
ssh -i ca -i SSHCert.pub monitor@ssh-server-vm.santaworkshopgeeseislands.org
```

**Expected:** monitor@ssh-server-vm:/etc/ssh/auth_principals$ cat alabaster monitor 
admin
elf
...
"resourceGroupName": "northpole-rg1",   
"resourceId": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/northpole-rg1/providers/Microsoft.Compute/virtualMachines/ssh-server-vm",   
    "subscriptionId": "2b0942f3-9bca-484b-a508-abdae2db5e64",

### analysis: PROCEDURE : (command 3)

Alabaster Snowball tells us that he needs our help with his “fancy new Azure server” at ssh-server-vm.santaworkshopgeeseislands.org. He also tells us that with the help of ChatNPT he has created a website that automatically generates certificates for users and that the website is found at: https://northpole-ssh-certs-fa.azurewebsites.net/api/create-cert?code=candy-cane-twirl. This video by Thomas Bouve is very helpful to get started with this one. First order of business is to go ahead and creat

```bash
curl -s -H Metadata:true --noproxy "*" "http://{target_ip}/metadata/instance?api-version=2021-02-01" | jq
```

**Expected:** monitor@ssh-server-vm:/etc/ssh/auth_principals$ cat alabaster monitor 
admin
elf
...
"resourceGroupName": "northpole-rg1",   
"resourceId": "/subscriptions/2b0942f3-9bca-484b-a508-abdae2db5e64/resourceGroups/northpole-rg1/providers/Microsoft.Compute/virtualMachines/ssh-server-vm",   
    "subscriptionId": "2b0942f3-9bca-484b-a508-abdae2db5e64",

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2023`
- Path: `OBJECTIVE 17 - SSHennanigans .md`
- Commit: `ca1bcfe001b310f6186a0b959ae05824e829dd6e`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2017%20-%20SSHennanigans%20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
