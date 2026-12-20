---
id: challenge-rpcclient-enumeration-760ce7
name: rpcclient enumeration
description: Relative Identifiers (RID) and Security Identifiers (SID) are key components in Windows operating systems for uniquely identifying and managing objects, such as users and groups, within a network domain. SIDs serve as unique identifiers for domains, ensuring that each domain is distinguishable. RIDs are appended to SIDs to create unique identifiers for objects within those domains. This combination allows for precise tracking and management of object permissions and access controls. For instance, a user named pepe might have a unique identifier combining the domain's SID with his specific RID,
category: misc
triggers: [rpcclient enumeration, encoding, unknown, rpcclient, enumeration]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-35bb218bff7b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# rpcclient enumeration

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-35bb218bff7b.json` (`TECH-27AB02CE39E29669`)
**Source validation:** `imported`

## When to use

- rpcclient enumeration
- encoding
- Unknown

## Steps

### 1. Enumeration of Users

Users can be listed using: querydispinfo and enumdomusers. Details of a user by: queryuser . Groups of a user with: queryusergroups . A user's SID is retrieved through: lookupnames . Aliases of users by: queryuseraliases [builtin|domain] .

```bash
# Users' RIDs-forced
for i in $(seq 500 1100); do
    rpcclient -N -U "" [IP_ADDRESS] -c "queryuser 0x$(printf '%x\n' $i)" | grep "User Name\|user_rid\|group_rid" && echo "";
done

# samrdump.py can also serve this purpose
```

## Placeholders to review

`IP_ADDRESS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
