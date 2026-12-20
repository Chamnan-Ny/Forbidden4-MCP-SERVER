---
id: challenge-access-tokens-ac9d53
name: Access Tokens
description: WhiteIntel is a dark-web fueled search engine that offers free functionalities to check if a company or its customers have been compromised by stealer malwares. Their primary goal of WhiteIntel is to combat account takeovers and ransomware attacks resulting from information-stealing malware. You can check their website and try their engine for free at: {% embed url="https://whiteintel.io" %}
category: web
triggers: [access tokens, path_traversal, unknown, access, tokens]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-05b9aa4cc9e7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Access Tokens

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-05b9aa4cc9e7.json` (`TECH-F85B0D2328DAC6CE`)
**Source validation:** `imported`

## When to use

- Access Tokens
- path_traversal
- Unknown

## Steps

### 1. Access Tokens

Each user logged onto the system holds an access token with security information for that logon session. The system creates an access token when the user logs on. Every process executed on behalf of the user has a copy of the access token. The token identifies the user, the user's groups, and the user's privileges. A token also contains a logon SID (Security Identifier) that identifies the current logon session. You can see this information executing whoami /all or using _Process Explorer_ from Documented artifact: whoami /all USER INFORMATION ---------------- User Name SID ===================== ============================================ desktop-rgfrdxl\cpolo S-1-5-21-3359511372-53430657-2078432294-1001 GROUP INFORMATION ----------------- Group Name Type SID Attributes ============================================================= ================ ============================================================================================================= =============================

### 2. Credentials user impersonation

If you have valid credentials of any other user, you can create a new logon session with those credentials : The access token has also a reference of the logon sessions inside the LSASS, this is useful if the process needs to access some objects of the network.\ You can launch a process that uses different credentials for accessing network services using: This is useful if you have useful credentials to access objects in the network but those credentials aren't valid inside the current host as t

**Expected:** runas /user:domain\username cmd.exe ... runas /user:domain\username /netonly cmd.exe

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
