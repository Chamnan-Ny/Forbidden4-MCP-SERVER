# challenge1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D4CF6DEB7E7879F4`
> Repository: mzet-/ctf-writeups
> Original path: hacking-lab.com/webgoat/challenge1.md
> Source: https://github.com/mzet-/ctf-writeups/blob/064909ec5c7f2efd92b7d3a78744dddf7d91b8af/hacking-lab.com/webgoat/challenge1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

System policy states that: Only the [Admin] group should have access to the 'Account Manager' resource. There is an issue with [User] role. Larry which is assigned to this role is allowed to access restricted resource 'Account Manager' which is against system policy.

## Concept

System policy states that: Only the [Admin] group should have access to the 'Account Manager' resource. There is an issue with [User] role. Larry which is assigned to this role is allowed to access restricted resource 'Account Manager' which is against system policy.

## Objective

Reproduce the documented solution for challenge1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Roles:
- Users of the system:
- Resources:
- Role assignment looks like this:

## Phases

### analysis: Roles:

Perform the documented Roles: step.

**Expected:** [Public]
[User]
[Manager]
[Admin]

### analysis: Users of the system:

Perform the documented Users of the system: step.

Documented artifact:
Moe
Larry
Curly
Shemp

### exploitation: Resources:

Perform the documented Resources: step.

Documented artifact:
Public Share (ps)
Time Card Entry (tce)
Performance Review (pr)
Time Card Approval (tca)
Site Manager (sm)
Account Manager (am)

### analysis: Role assignment looks like this:

Perform the documented Role assignment looks like this: step.

Documented artifact:
Moe is assigned to: [Public]
Larry is assigned to role: [User], [Manager]
Curly is assigned to role: [Public], [Manager]
Shemp is assigned to role: [Admin]

### analysis: After reviewing allowed access for each user, we can build following role permissions matrix:

Perform the documented After reviewing allowed access for each user, we can build following role permissions matrix: step.

Documented artifact:
Public role has access to: ps
User role has access to: tce, am
Manager role has access to: pr, tca
Admin role has access to: sm, am

## Source

- Repository: `mzet-/ctf-writeups`
- Path: `hacking-lab.com/webgoat/challenge1.md`
- Commit: `064909ec5c7f2efd92b7d3a78744dddf7d91b8af`
- URL: https://github.com/mzet-/ctf-writeups/blob/064909ec5c7f2efd92b7d3a78744dddf7d91b8af/hacking-lab.com/webgoat/challenge1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
