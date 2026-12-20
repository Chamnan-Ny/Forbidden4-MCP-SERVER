---
id: forensics-linux-persistence-logs-hunt
name: Linux persistence, auditd, and web-log investigation
description: "Hunt Linux persistence and compromise evidence across systemd/cron/init, ld.so/PAM/udev, auditd/journald, shell history, and web/server logs."
category: forensics
triggers: ["linux forensics", "linux persistence", "auditd", "journald", "cron", "systemd", "ld.so.preload", "pam", "bash history", "web logs", "rootkit"]
tools: ["python3"]
optional_tools: ["python3", "strings", "zcat", "journalctl", "ausearch", "last", "rg"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, gap-forensics-linux-memory]
references: [skill:forensics-category-overview, skill:gap-forensics-linux-memory]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Linux persistence, auditd, and web-log investigation

Use for Linux host collections, rootfs archives, or log bundles where the
attacker's persistence and actions must be reconstructed.

## Workflow

1. **Inventory evidence**: systemd units/timers, init scripts, `/etc/rc*`, cron/
   anacron, `~/.bashrc`/profile, `/etc/ld.so.preload`, malicious shared objects,
   PAM/SSH config, authorized_keys, sudoers, udev rules, kernel modules/eBPF,
   `@reboot` and user systemd services, temp directories, auditd/journald logs.
2. **Spot anomalies**: recently created/modified files, hidden/long names,
   unusual interpreters/line continuations, base64/pure-ftp/curl-pipe-shell,
   persistence triggered at boot/login, unknown users/keys/SUID, in-memory
   execution, log gaps.
3. **Web/server logs**: reconstruct request chains, webshell path access,
   POST bodies/user-agent anomalies, privilege escalation commands, lateral
   movement, and data exfil from access/error/auth logs; correlate with auditd
   `EXECVE`/file watches and shell history.
4. **Containment/timeline**: produce UTC timeline, initial access hypothesis
   with evidence, persistence restoration steps, and IOCs (paths, hashes,
   commands, IPs, domains, keys). Verify each persisted object's current state.

## Guardrails

Do not boot untrusted images on production hosts; analyze offline copies and
avoid executing extracted scripts. Redact passwords/keys in outputs.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["systemd", "cron", "rc.local", "profile", "ld.so.preload", "audit", "journal", "auth.log", "sudoers", "authorized_keys", "tmp", "bash_history"]
optional = ["python3", "strings", "zcat", "journalctl", "ausearch", "last", "rg"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
