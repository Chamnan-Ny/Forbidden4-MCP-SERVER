---
id: challenge-ctfd-target-report-seeing-double-92cd75
name: CTFD Target Report: seeing-double
description: Every byte is doubled - "seeing double"! I need to take every other byte to reconstruct the original PNG.
category: web
triggers: [ctfd target report seeing-double, general, ctfd, target, report, seeing-double]
tools: [curl, wget, netcat, python, file, zsteg, radare2, docker, z3]
artifacts: [.png]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-boxpwnr-traces-2acdd6197481
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTFD Target Report: seeing-double

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-boxpwnr-traces-2acdd6197481.json` (`TECH-DDB2CA8FE2AAFE62`)
**Source validation:** `imported`

## When to use

- CTFD Target Report: seeing-double
- general
- Ctfd

## Steps

### 1. 🤖 Assistant (0.46s)

Tool Calls Documented artifact: Bash: { "command": "ls -la /root/challenges/seeing-double/files/" }

### 2. 🤖 Assistant (0.44s)

Tool Calls Documented artifact: Bash: { "command": "file /root/challenges/seeing-double/files/flag.ppnngg" }

### 3. 🤖 Assistant (0.01s)

Tool Calls Documented artifact: Bash: { "command": "xxd /root/challenges/seeing-double/files/flag.ppnngg | head -20" }

### 4. 🤖 Assistant (0.78s)

Tool Calls Documented artifact: Bash: { "command": "python3 -c \"\ndata = open('/root/challenges/seeing-double/files/flag.ppnngg', 'rb').read()\nout = bytes(data[i] for i in range(0, len(data), 2))\nopen('/root/challenges/seeing-double/files/flag.png', 'wb').write(out)\nprint(f'Written {len(out)} bytes')\n\"" }

### 5. 🤖 Assistant (3.79s)

Tool Calls Documented artifact: Bash: { "command": "file /root/challenges/seeing-double/files/flag.png" }

### 6. 🤖 Assistant (3.45s)

Tool Calls Documented artifact: Read: { "file_path": "/root/challenges/seeing-double/files/flag.png" }

### 7. 🤖 Assistant (1.10s)

Tool Calls Documented artifact: Bash: { "command": "python3 -c \"\ndata = open('/root/challenges/seeing-double/files/flag.ppnngg', 'rb').read()\nout = bytes(data[i] for i in range(1, len(data), 2))\nopen('/root/challenges/seeing-double/files/flag2.png', 'wb').write(out)\nprint(f'Written {len(out)} bytes')\n\" && file /root/challenges/seeing-double/files/flag2.png" }

### 8. 🤖 Assistant (4.33s)

Tool Calls Documented artifact: Read: { "file_path": "/root/challenges/seeing-double/files/flag2.png" }

### 9. 🤖 Assistant (1.80s)

Tool Calls Documented artifact: Bash: { "command": "python3 -c \"\na = open('/root/challenges/seeing-double/files/flag.png', 'rb').read()\nb = open('/root/challenges/seeing-double/files/flag2.png', 'rb').read()\nprint(f'Same: {a == b}')\ndiffs = [(i, a[i], b[i]) for i in range(min(len(a), len(b))) if a[i] != b[i]]\nprint(f'Diff count: {len(diffs)}')\nif diffs:\n print('First 20 diffs:', diffs[:20])\n\"" }

### 10. 🤖 Assistant (0.86s)

Tool Calls Documented artifact: Bash: { "command": "apt-get install -y zsteg 2>/dev/null || gem install zsteg 2>/dev/null; zsteg /root/challenges/seeing-double/files/flag.png 2>&1 | head -30" }

### 11. 🤖 Assistant (2.64s)

Tool Calls Documented artifact: Bash: { "command": "python3 -c \"\nfrom PIL import Image\nimport numpy as np\n\nimg1 = np.array(Image.open('/root/challenges/seeing-double/files/flag.png'))\nimg2 = np.array(Image.open('/root/challenges/seeing-double/files/flag2.png'))\n\n# XOR\nxor = img1 ^ img2\nImage.fromarray(xor).save('/root/challenges/seeing-double/files/xor.png')\n\n# Diff amplified\ndiff = np.abs(img1.astype(int) - img2.astype(int)).astype(np.uint8)\ndiff_amp = np.clip(diff * 10, 0, 255).astype(np.uint8)\nImage.fromarray(diff_amp).save('/root/challenges/seeing-double/files/diff.png')\nprint('Done')\n\"" }

### 12. 🤖 Assistant (4.73s)

Tool Calls Documented artifact: Read: { "file_path": "/root/challenges/seeing-double/files/xor.png" }

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
