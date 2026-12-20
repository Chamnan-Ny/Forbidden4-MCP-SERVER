---
id: ad-mssql-exchange-lateral-chains
name: AD lateral chains via MSSQL, Exchange, and Windows services
description: "Chain Active Directory footholds through MSSQL linked servers/xp_cmdshell, Exchange/EWS/ProxyShell-class flaws, WinRM, SMB, RBCD, and service abuse."
category: active-directory
triggers: ["mssql", "sql server", "linked server", "xp_cmdshell", "exchange", "proxyshell", "privexchange", "winrm", "psExec", "smb", "lateral movement", "rbcd"]
tools: ["python3"]
optional_tools: ["impacket", "mssqlclient.py", "netexec", "evil-winrm", "rubeus", "certipy", "python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-mssql-exchange]
references: [skill:active-directory-category-overview, skill:gap-active-directory-mssql-exchange]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# AD lateral chains via MSSQL, Exchange, and Windows services

Use in an authorized AD lab when a low-privileged credential/foothold must
reach a higher-value host or tier-zero identity.

## Workflow

1. **Map credentials and services**: current user/privileges, accessible hosts,
   SMB/WinRM/RDP/MSSQL/Exchange endpoints, SPNs, delegation rights, admin
   sessions, and databases/mailboxes that may hold secrets or execution paths.
2. **MSSQL path**: authenticate with Windows/SQL creds, enumerate logins/
   roles/databases, linked servers, `xp_cmdshell` (enabled or enable-able),
   `sp_OACreate`, CLR/agent jobs, impersonation (`EXECUTE AS`), and file read/
   write; chain linked-server hop to capture service-account credentials.
3. **Exchange path**: identify version/patch level, EWS/mailbox access,
   Exchange Windows Permissions/WriteDACL abuse, ProxyShell/ProxyLogon-style
   path only if vulnerable and authorized, mailbox forwarding/export, and
   service account privilege escalation.
4. **Windows lateral**: WinRM/SMB/WMI/PsExec with valid creds or hash/ticket,
   service binary/registry/ACL abuse, RBCD/constrained delegation, Computer
   account quota, and session harvesting; verify each hop with `whoami`/`klist`
   or file access.
5. **Validate and persist proof**: record command output, new identity/ticket,
   affected host, and clean up test artifacts. Map blocked paths to missing
   privilege/patch.

## Guardrails

Do not run noisy or destructive Exchange exploits outside a lab snapshot;
scope usernames/hosts and avoid touching unrelated mailboxes/data.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["impacket", "mssqlclient.py", "netexec", "evil-winrm", "rubeus", "certipy", "python3"]
print("stage_workflow_ready:", hashlib.sha256(b"ad-mssql-exchange-lateral-chains").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
