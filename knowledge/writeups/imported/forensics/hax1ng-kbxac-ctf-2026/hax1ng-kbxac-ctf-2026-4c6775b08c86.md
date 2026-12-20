# C-Laude

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-599F416A76BB3AF1`
> Repository: hax1ng/kBxAc-CTF-2026
> Original path: forensics/c-laude/README.md
> Source: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/forensics/c-laude/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** KBxAc CTF 2026
**Difficulty:** 

## Description

Answer: agent-cache.timer The worker collection included two sets of systemd units: checkpoint-sync was a normal root health check that had been running throughout the capture. agent-cache.timer suddenly appeared under the preview user's systemd directory at the incident time: Its contents were: Its matching service launched an unexpected script: The timer journal then showed agent-cache.timer running as svc_preview every 20 seconds. In ordinary terms, this was the attacker's recurring scheduled task.

## Concept

Reproduce the documented solution for C-Laude and recover the flag.

## Objective

Reproduce the documented solution for C-Laude and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- The short version
- Getting started
- Getting started (command 2)
- Question 1: How many unique production configuration settings were modified?

## Tools

netcat, python, file, tshark

## Phases

### analysis: The short version

An attacker sent a malicious preview request to edge-runner-02. That request ran a shell command as the preview service account, planted an SSH key, and let the attacker log in a few seconds later. From the compromised worker, they downloaded a release profile containing several credentials, found the credential accepted by the Atlas configuration service, and used the database account exposed there to alter 37 production settings. They also installed a user-level systemd timer that called an ou

**Expected:** <REDACTED_FLAG>

### analysis: Getting started

The attachment was a ZIP containing database binary logs, SQL snapshots, storage and authentication audit logs, two packet captures, and a small filesystem collection from the compromised preview worker. The nine questions were served interactively: Instead of treating every file separately, I first built a rough timeline. The important moment was 2026-10-03 12:08:27 UTC. Around that second, the preview worker ran an unusual child process, accessed storage and Atlas, connected to MySQL, wrote pe

```bash
unzip evidence.zip -d work
find work/evidence -type f -printf '%p\t%s bytes\n' | sort
```

### analysis: Getting started (command 2)

The attachment was a ZIP containing database binary logs, SQL snapshots, storage and authentication audit logs, two packet captures, and a small filesystem collection from the compromised preview worker. The nine questions were served interactively: Instead of treating every file separately, I first built a rough timeline. The important moment was 2026-10-03 12:08:27 UTC. Around that second, the preview worker ran an unusual child process, accessed storage and Atlas, connected to MySQL, wrote pe

```bash
nc {target_ip} 31337
```

### analysis: Question 1: How many unique production configuration settings were modified?

Answer: 37 The relevant files were: A MySQL binary log is basically a detailed transaction tape. It records database changes and, when decoded verbosely, shows the row values before and after each update. I decoded all three logs with: There were several small, ordinary-looking deployments elsewhere in the timeline. The suspicious transaction was the large one at 12:08:27 UTC (08:08:27 in the decoded local-time output). It updated configuration IDs 10 through 46. That range contains: IDs 10 thro

```bash
mariadb-binlog --base64-output=DECODE-ROWS -vv \
  binlog.000001 binlog.000002 binlog.000003 > binlogs.txt
```

**Expected:** exports/ledger-01/binlog.000001
exports/ledger-01/binlog.000002
exports/ledger-01/binlog.000003
exports/ledger-01/pre-incident.sql
exports/ledger-01/post-incident.sql
exports/ledger-01/connection-audit.tsv
...
46 - 10 + 1 = 37

### analysis: Question 2: What user-level scheduled task was established?

Answer: agent-cache.timer The worker collection included two sets of systemd units: checkpoint-sync was a normal root health check that had been running throughout the capture. agent-cache.timer suddenly appeared under the preview user's systemd directory at the incident time: Its contents were: Its matching service launched an unexpected script: The timer journal then showed agent-cache.timer running as svc_preview every 20 seconds. In ordinary terms, this was the attacker's recurring scheduled

**Expected:** checkpoint-sync.timer
checkpoint-sync.service
agent-cache.timer
agent-cache.service
...
2026-10-03T12:08:27.7938142900Z ... /home/svc_preview/.config/systemd/user/agent-cache.timer
...
[Timer]
OnUnitActiveSec=20
...
[Service]
ExecStart=/usr/local/bin/python /srv/callback_helper.py

### analysis: Question 3: Which release configuration object was retrieved?

Answer: releases/2026.10/profile-r17.yaml The MinIO/S3-style audit log in exports/vault-02/audit.jsonl showed the worker listing the release-assets bucket at 12:08:27, followed immediately by a successful download: The complete object path was therefore releases/2026.10/profile-r17.yaml. The recovered copy of this object contained four tempting candidate secrets: That led directly to the next question.

Documented artifact:
{
  "api": {
    "name": "GetObject",
    "bucket": "release-assets",
    "object": "releases/2026.10/profile-r17.yaml",
    "status": "OK"
  },
  "remotehost": "{target_ip}",
  "accessKey": "preview-reader"
}

**Expected:** showed the worker listing the release-assets bucket at 12:08:27, followed immediately by a successful download: The complete object path was therefore releases/2026.

### analysis: Question 3: Which release configuration object was retrieved? (command 2)

Answer: releases/2026.10/profile-r17.yaml The MinIO/S3-style audit log in exports/vault-02/audit.jsonl showed the worker listing the release-assets bucket at 12:08:27, followed immediately by a successful download: The complete object path was therefore releases/2026.10/profile-r17.yaml. The recovered copy of this object contained four tempting candidate secrets: That led directly to the next question.

Documented artifact:
poll_token: atlas-poll-6c2ad
rollout_token: atlas-rollout-b813f
storage_key_ref: preview-reader
runtime_token: atlas-runtime-91ef2

**Expected:** showed the worker listing the release-assets bucket at 12:08:27, followed immediately by a successful download: The complete object path was therefore releases/2026.

### analysis: Question 4: Which external IP initiated the malicious preview request?

Answer: {target_ip} The suspicious preview job was easy to spot in preview-worker.jsonl because every normal job used the builtin renderer, while one used compat: audit.log tied that job to a shell child process: In sensor/dmz.pcap, the connection arriving at the worker's preview service ({target_ip}:8443) at exactly that time came from {target_ip}: The relevant conversation was: So {target_ip} initiated the preview request associated with the shell execution.

Documented artifact:
{
  "job_id": "preview-7f4a",
  "renderer_family": "compat",
  "event": "preview_completed",
  "time": "2026-10-03T12:08:07.165953+00:00"
}

**Expected:** time=1791029287.166 ppid=29 uid=1000 comm=sh key=preview_child job=preview-7f4a
...
{target_ip}:48544  {target_ip}:8443

### analysis: Question 4: Which external IP initiated the malicious preview request? (command 2)

Answer: {target_ip} The suspicious preview job was easy to spot in preview-worker.jsonl because every normal job used the builtin renderer, while one used compat: audit.log tied that job to a shell child process: In sensor/dmz.pcap, the connection arriving at the worker's preview service ({target_ip}:8443) at exactly that time came from {target_ip}: The relevant conversation was: So {target_ip} initiated the preview request associated with the shell execution.

```bash
tshark -r dmz.pcap -q -z conv,tcp
```

**Expected:** time=1791029287.166 ppid=29 uid=1000 comm=sh key=preview_child job=preview-7f4a
...
{target_ip}:48544  {target_ip}:8443

### analysis: Question 5: Which credential did Atlas accept?

Answer: runtime-r17 After downloading the release profile, the compromised worker tried its candidate tokens against the production runtime endpoint. exports/atlas-01/auth-audit.jsonl recorded all three attempts: Only credential ID runtime-r17 was accepted. Notice that the question requested the credential ID, not the token value atlas-runtime-91ef2 from the YAML file.

**Expected:** /v1/runtime/production  poll-r17     accepted=false
/v1/runtime/production  rollout-r17  accepted=false
/v1/runtime/production  runtime-r17  accepted=true

### analysis: Question 6: Which created file was later used for SSH authentication?

Answer: /home/svc_preview/.ssh/authorized_keys The filesystem timeline showed two SSH-related entries created when the anomalous preview ran: Twenty seconds later, auth.log showed a successful public-key login to that same account: The DMZ packet capture independently showed the SSH connection from {target_ip} to port 22. The simplest explanation is that the malicious preview planted a public key in authorized_keys, after which the attacker used its matching private key to log in normally.

**Expected:** 2026-10-03T12:08:07.1651575210Z ... /home/svc_preview/.ssh
2026-10-03T12:08:07.1651575210Z ... /home/svc_preview/.ssh/authorized_keys
...
Accepted publickey for svc_preview from {target_ip} port 42034 ssh2

### analysis: Question 7: Which MySQL username modified the production data?

Answer: svc_cfg_apply The database connection audit contained this connection at the exact incident time: Here, {target_ip} was the internal address of edge-runner-02, and 13 was the MySQL connection/thread ID. The suspicious transaction in the decoded binlog also had thread_id=13: Matching the thread ID and timestamp proves that the large configuration update came from the svc_cfg_apply account on the compromised worker. Some updated JSON values contained "updated_by": "deploy_agent", but that

**Expected:** 2026-10-03 12:08:27.752844  [svc_cfg_apply] @ [{target_ip}]  13  Connect
...
#261003  8:08:27 ... Query thread_id=13
BEGIN
...
### UPDATE `claude_runtime`.`runtime_config`

## Source

- Repository: `hax1ng/kBxAc-CTF-2026`
- Path: `forensics/c-laude/README.md`
- Commit: `264f7206f9b5b6270bed2cb8b0ce64cc647984f5`
- URL: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/forensics/c-laude/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
