---
id: forensics-linux-auditd-ebpf-trace-analysis
name: Linux auditd and eBPF trace forensics
description: "Reconstruct Linux process/file/network activity from auditd logs and eBPF/bpftrace traces, correlate syscall records, detect tampering/persistence, and verify timeline evidence."
category: forensics
triggers: ["auditd", "audit.log", "ausearch", "auditctl", "ebpf trace", "bpftrace", "kprobe", "tracepoint", "linux trace", "execve audit", "aureport"]
tools: ["python3"]
optional_tools: ["python3", "ausearch", "aureport", "auditctl", "bpftrace", "bpftool", "jq", "grep"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, challenge-brim-f1d37e]
references: [skill:forensics-category-overview, skill:challenge-brim-f1d37e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://docs.kernel.org/security/audit.html"
source_license: "Reference-documentation"
---
# Linux auditd and eBPF trace forensics

Use for Linux audit logs, `ausearch` exports, bpftrace/eBPF traces, or timeline artifacts from an authorized host/CTF challenge.

## Workflow

1. **Parse auditd records.** Audit events group records by event ID (`msg=audit(<epoch>:<id>)`): `SYSCALL` (syscall, ppid/pid, uid/auid/euid, exe, comm, argv fields), `EXECVE` (a0/a1/... argument pieces; hex-encoded if `a0=...`), `PATH` (nametype, inode, mode, path), `PROCTITLE`, `CWD`, `USER_*`, `CONFIG_CHANGE`, `SERVICE_START/STOP`. Join records into events and decode hex strings.
2. **Build a process/file timeline.** Track execve chains, file writes/renames/chmod/chown, persistence paths (`/etc/systemd`, cron, ssh authorized_keys, ld.so.preload, `/etc/passwd`), network syscalls/connects, ptrace, module load, and privilege transitions. Correlate `auid` (loginuid) across sudo/su sessions and note audit disable/config changes.
3. **Analyze eBPF traces.** For bpftrace/ftrace/perf output, identify probe type (tracepoint/kprobe/uprobe), PID/TID/comm, arguments, return values, latency, and dropped events. Correlate with audit logs and filesystem changes; treat incomplete/dropped traces as coverage gaps.
4. **Detect anti-forensics.** Look for gaps in audit sequence/event IDs, `auditctl -e 0`, service restarts, log truncation, clock jumps, or disabled audit rules. Compare `/var/log/audit/audit.log` with journald/kernel logs and file timestamps if provided.
5. **Evidence.** Extract key execve/argv, file path/inode, uid/auid/session, timestamp, and trace probe; map to MITRE ATT&CK when useful. Quote exact audit event IDs and collision-free repro commands (`ausearch -i -a <id>`).

## Research basis

- Primary reference: https://docs.kernel.org/security/audit.html and https://docs.kernel.org/trace/
- Secondary reference: https://man7.org/linux/man-pages/man8/auditd.8.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
import re
from collections import Counter
from pathlib import Path

path = Path(r"{attachment}")
text = path.read_bytes()[:4_000_000].decode("utf-8", errors="ignore") if path.is_file() else ""
types = Counter(re.findall(r"type=([A-Z0-9_]+)", text))
event_ids = set(re.findall(r"audit\((\d+(?:\.\d+)?:\d+)\)", text))
lower = text.lower()
hits = [term for term in ["execve", "proctitle", "auditctl", "systemd", "authorized_keys", "ld.so.preload", "bpftrace", "kprobe", "tracepoint"] if term in lower]
print("artifact:", path.name, "audit_types:", dict(types.most_common(12)), "events:", len(event_ids), "signals:", hits)
print("next: group records by event id, decode EXECVE hex args, correlate PATH/CWD/PROCTITLE and timeline")
```
