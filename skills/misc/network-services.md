---
id: gap-misc-network-services
name: Network service enumeration
description: Enumerate common services (SMB, Redis, SNMP, MySQL) for weak access.
category: misc
triggers: [smb, redis, snmp, mysql, network services]
tools: [nmap, smbclient, redis-cli, snmpwalk, mysql]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 83
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-walkthrough-fd69ab]
references: [skill:misc-category-overview, skill:challenge-walkthrough-fd69ab]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Network services

## Steps

### 1. Identify services

```bash
nmap -Pn -sV -p 445,6379,161,3306,139,135 "{target}" 2>&1 | tail -60
```

### 2. Probe common weak configurations

```bash
smbclient -L "//{target}" -N 2>&1 | head -30
redis-cli -h "{target}" ping 2>&1 | head -10
snmpwalk -v2c -c public "{target}" 2>&1 | head -20
```

## Expected

Anonymous SMB shares, unauthenticated Redis, public SNMP, or weak MySQL.
