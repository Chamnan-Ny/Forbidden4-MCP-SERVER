---
id: active-directory-category-overview
name: Active Directory category workflow
description: Category-level Active Directory workflow for authorized labs: enumeration, Kerberos/NTLM, ADCS, delegation, ACLs, and path-to-domain-admin validation.
category: active-directory
version: 1.0.0
level: category
triggers: [active directory, kerberos, ldap, adcs, domain controller, bloodhound]
tools: []
artifacts: []
requires: []
auto: false
trusted: true
priority: 60
network: false
validation: authored
evaluation_status: authored
depends_on: []
references: []
created_at: 2026-12-20
updated_at: 2026-12-20
---
# Active Directory category workflow

## Workflow

1. Confirm engagement scope and collect domain, users, groups, shares, SPNs, and certificate templates.
2. Analyze misconfigurations (Kerberos, ADCS ESC, ACL delegation) and select the least disruptive path.
3. Validate the path in the authorized lab, record evidence, and recover the flag.
