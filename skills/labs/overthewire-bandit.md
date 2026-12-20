---
id: overthewire-bandit-workflow
name: OverTheWire Bandit workflow
description: Level-progression workflow for the Bandit Linux wargame - SSH access, file discovery, find/grep filters, encodings, SSH keys, netcat, setuid, cron, restricted shells, and git history.
category: labs
triggers: [overthewire, bandit, wargame, ssh levels, linux basics]
tools: [ssh, sshpass, ls, cat, find, grep, base64, git]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 60
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: []
references: []
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# OverTheWire Bandit workflow

Reference workflow. Credentials are supplied through environment variables so no
password is stored in this skill.

## Steps

### 1. Connect to the current level

```bash
: "${OTW_USER:?set OTW_USER to the level account, e.g. bandit0}"
: "${OTW_PASS:?set OTW_PASS to the current level password}"
sshpass -p "$OTW_PASS" ssh -o StrictHostKeyChecking=no -p 2220 "$OTW_USER@{target}" 'id; pwd; ls -la'
```

### 2. Handle awkward filenames

```bash
ls -la
cat ./--help 2>/dev/null || cat './-file' 2>/dev/null || true
cat 'file with spaces' 2>/dev/null || true
find . -maxdepth 2 -type f -printf '%p\n' 2>/dev/null
```

### 3. Filter by owner, group, size, or content

```bash
find / -user bandit7 -group bandit6 -size 33c 2>/dev/null
grep -RIn 'password' . 2>/dev/null | head -20
sort data.txt | uniq -u 2>/dev/null
strings data.txt | grep -E '^[A-Za-z0-9]{8,}$' 2>/dev/null
```

### 4. Decode encodings and compression

```bash
base64 -d data.txt 2>/dev/null
tr 'A-Za-z' 'N-ZA-Mn-za-m' < data.txt 2>/dev/null
xxd file.bin | head
file archive 2>/dev/null
gunzip -c archive.gz 2>/dev/null | tar -x 2>/dev/null || true
```

### 5. SSH keys and remote commands

```bash
chmod 600 key
ssh -i key -p 2220 "$OTW_USER@{target}" 'cat /etc/bandit_pass/$OTW_USER'
ssh -p 2220 "$OTW_USER@{target}" 'ls -la /tmp'
```

### 6. Netcat and TLS services

```bash
printf 'input\n' | nc {target} <port>
printf 'input\n' | ncat --ssl {target} <port>
```

### 7. Setuid, cron, and restricted shells

```bash
find / -perm -4000 -type f 2>/dev/null
ls -la /etc/cron.d /var/spool/cron/crontabs 2>/dev/null
# restricted shell: try an allowed editor or shell expansion
vi -c ':!sh' 2>/dev/null || true
```

### 8. Git history, branches, and tags

```bash
git clone ssh://"$OTW_USER"@{target}:<port>/<repo> 2>/dev/null || true
git log --all --oneline --decorate
git branch -a; git tag; git reflog
git show <commit>:<path>
```

## Expected

Each level's objective is completed and the next level credential is recovered.
The credential is used for the next SSH login and is not stored here.
