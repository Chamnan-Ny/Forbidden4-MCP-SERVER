---
id: gap-misc-linux-privesc
name: Linux privilege escalation
description: Enumerate SUID/capabilities/sudo/cron on an authorized SSH host.
category: misc
triggers: [linux privesc, suid, sudo, capabilities, cron]
tools: [sshpass, ssh]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 83
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-postgresql-injection-02a11a]
references: [skill:misc-category-overview, skill:challenge-postgresql-injection-02a11a]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Linux privesc

Set `SSH_USER` and `SSH_PASS`; target is the authorized host.

## Steps

### 1. Enumerate common privesc paths

```bash
: "${SSH_USER:?set SSH_USER}" "${SSH_PASS:?set SSH_PASS}"
sshpass -p "$SSH_PASS" ssh -o StrictHostKeyChecking=no "$SSH_USER@{target}" \
  'id; sudo -l; find / -perm -4000 -type f 2>/dev/null | head -30; getcap -r / 2>/dev/null | head -30; crontab -l 2>/dev/null' 2>&1 | head -120
```

## Expected

A sudo rule, SUID binary, capability, or cron job that yields root.
