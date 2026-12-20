---
id: challenge-ctfd-target-report-image-progress-918ae4
name: CTFD Target Report: image-progress
description: Interesting! The image shows ASCII characters overlaid on a photo (left) and a saliency map (right). The hints "PROGRESS", "SALIENT", and "ORDER" suggest I need to extract characters in order of their saliency values. Let me analyze the saliency map.
category: web
triggers: [ctfd target report image-progress, path_traversal, ctfd, target, report, image-progress]
tools: [curl, wget, netcat, python, file, exiftool, radare2, git, docker, z3]
artifacts: [.png]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-boxpwnr-traces-b2cb1d427e40
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTFD Target Report: image-progress

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-boxpwnr-traces-b2cb1d427e40.json` (`TECH-4F835CE11424CE9F`)
**Source validation:** `imported`

## When to use

- CTFD Target Report: image-progress
- path_traversal
- Ctfd

## Steps

### 1. 🤖 Assistant (0.46s)

Tool Calls Documented artifact: Bash: { "command": "file /root/challenges/image-progress/files/flag.jxl && ls -la /root/challenges/image-progress/files/flag.jxl" }

### 2. 🤖 Assistant (2.16s)

Tool Calls Documented artifact: Bash: { "command": "xxd /root/challenges/image-progress/files/flag.jxl | head -20" }

### 3. 🤖 Assistant (3.13s)

Tool Calls Documented artifact: Bash: { "command": "which djxl 2>/dev/null || apt-get install -y libjxl-tools 2>/dev/null | tail -5" }

### 4. 🤖 Assistant (2.40s)

Tool Calls Documented artifact: Bash: { "command": "apt-get install -y libjxl-tools 2>&1 | tail -3", "timeout": 60000 }

### 5. 🤖 Assistant (4.22s)

Tool Calls Documented artifact: Bash: { "command": "apt-cache search jxl 2>/dev/null; pip install jxlpy 2>/dev/null | tail -3; pip install pillow-jxl-plugin 2>/dev/null | tail -3", "timeout": 60000 }

### 6. 🤖 Assistant (4.14s)

Tool Calls Documented artifact: Bash: { "command": "python3 -c \"\nimport pillow_jxl\nfrom PIL import Image\nimg = Image.open('/root/challenges/image-progress/files/flag.jxl')\nprint(f'Size: {img.size}, Mode: {img.mode}, Info: {img.info}')\nimg.save('/root/challenges/image-progress/files/flag.png')\nprint('Saved as PNG')\n\"", "timeout": 30000 }

### 7. 🤖 Assistant (2.31s)

Tool Calls Documented artifact: Read: { "file_path": "/root/challenges/image-progress/files/flag.png" }

### 8. 🤖 Assistant (8.28s)

Tool Calls Documented artifact: Bash: { "command": "python3 ?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~\nchars = [chr(i) for i in range(0x21, 0x7F)]\nprint(f\"Number of printable ASCII chars: {len(chars)}\")\nprint(f\"Chars: {''.join(chars)}\")\n\n# Let me look at the right half saliency map\n# Extract the right half\nright_half = arr[:, 2048:, :]\nprint(f\"Right half shape: {right_half.shape}\")\n\n

### 9. 🤖 Assistant (23.06s)

Tool Calls Documented artifact: Bash: { "command": "python3 << 'EOF'\nimport pillow_jxl\nfrom PIL import Image\nimport numpy as np\n\nimg = Image.open('/root/challenges/image-progress/files/flag.jxl')\narr = np.array(img)\n\n# The characters are arranged in a grid across the full image\n# From the visual: 16 columns x 6 rows = 96 cells\n# Characters start at ! (33) and go to ~ (126) = 94 chars\n# Grid appears to be organized as rows of 16 chars each\n\n# Let me identify the grid layout by looking at the character positions\n# The image is 4096x4096, chars appear evenly spaced\n# Let me estimate: 16 cols across 4096 pixels = 256px each\n# 6 rows across 4096 pixels \u2248 683px each\n\n# Let me look at each character cell in the saliency map (right half)\n# The right half corresponds to columns 8-15 of the character grid\n# Actually wait - the full 4096px wide image has characters across it\n# Left half and right half each show the same scene but different rendering\n\n# Let me reconside

### 10. 🤖 Assistant (0.42s)

Tool Calls Documented artifact: Bash: { "command": "apt-get install -y libjxl-dev cmake build-essential 2>&1 | tail -5", "timeout": 60000 }

### 11. 🤖 Assistant (3.08s)

Tool Calls Documented artifact: Bash: { "command": "pip install imagecodecs 2>&1 | tail -5", "timeout": 60000 }

### 12. 🤖 Assistant (2.53s)

Tool Calls Documented artifact: Bash: { "command": "python3 << 'EOF'\n# Try to use imagecodecs for progressive JXL decoding\nimport imagecodecs\nhelp(imagecodecs.jpegxl_decode)\nEOF" }

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
