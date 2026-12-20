---
id: challenge-ctfd-target-report-caesar1-d2d2ac
name: CTFD Target Report: caesar1 (30734b)
description: It's a valid JPEG. The hint says "Julius" (Caesar cipher) applied "every 10 pixels." Let me decode the image and apply a Caesar cipher on pixel values.
category: web
triggers: [ctfd target report caesar1, general, ctfd, target, report, caesar1]
tools: [curl, wget, python, file, radare2, docker, z3]
artifacts: [.jpg, .png]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-boxpwnr-traces-5c209f8ff633
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTFD Target Report: caesar1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-boxpwnr-traces-5c209f8ff633.json` (`TECH-9F5C3E0159E0358C`)
**Source validation:** `imported`

## When to use

- CTFD Target Report: caesar1
- general
- Ctfd

## Steps

### 1. 🤖 Assistant (0.52s)

Tool Calls Documented artifact: Bash: { "command": "file /root/challenges/caesar1/files/caesar1.jpg && ls -la /root/challenges/caesar1/files/caesar1.jpg" }

### 2. 🤖 Assistant (0.20s)

Tool Calls Documented artifact: Bash: { "command": "xxd /root/challenges/caesar1/files/caesar1.jpg | head -20" }

### 3. 🤖 Assistant (1.77s)

Tool Calls Documented artifact: Bash: { "command": "python3 << 'EOF'\nfrom PIL import Image\nimport numpy as np\n\nimg = Image.open('/root/challenges/caesar1/files/caesar1.jpg')\nprint(f\"Size: {img.size}, Mode: {img.mode}\")\ndata = np.array(img)\nprint(f\"Shape: {data.shape}\")\nprint(f\"First 30 pixels (row 0):\", data[0,:10,:])\nEOF" }

### 4. 🤖 Assistant (18.82s)

Tool Calls Documented artifact: Bash: { "command": "python3 << 'EOF'\nfrom PIL import Image\nimport numpy as np\n\nimg = Image.open('/root/challenges/caesar1/files/caesar1.jpg')\ndata = np.array(img)\n\n# \"Caesar cipher every 10 pixels\" - try shifting pixel values by some amount every 10 pixels\n# Let's try different interpretations:\n# The Caesar cipher shifts by some value. Let's try shifting columns in groups of 10\n\n# Approach 1: For every group of 10 pixels (columns), apply a different Caesar shift\n# But what shift? Classic Caesar = shift of 3, or ROT13...\n\n# Let me first just look at the image to see what's glitched\nimg.save('/root/challenges/caesar1/files/output_original.png')\n\n# Try: shift each group of 10 pixel columns by incrementing amounts\nfor shift_val in range(1, 26):\n result = data.copy()\n w = data.shape[1]\n for start in range(0, w, 10):\n end = min(start + 10, w)\n group_idx = start // 10\n shift = (group_idx * shift_val) % 256\n result[:, start:end, :] = (

### 5. 🤖 Assistant (9.41s)

Tool Calls Documented artifact: Bash: { "command": "# Let me think about this differently. \"Caesar\" = shift cipher. \"Every 10 pixels\" = the shift changes every 10 pixels.\n# Maybe the pixel columns are shifted/rotated (Caesar = circular shift on the columns?)\n# Or maybe each 10-pixel-wide strip has its rows shifted by some amount\n\npython3 << 'EOF'\nfrom PIL import Image\nimport numpy as np\n\nimg = Image.open('/root/challenges/caesar1/files/caesar1.jpg')\ndata = np.array(img)\nh, w, c = data.shape\nprint(f\"Image: {w}x{h}\")\n\n# Let's look at it as column strips of 10 pixels, and try circular vertical shift\n# Caesar shift = shift rows within each 10-pixel column strip\nresult = data.copy()\nfor i in range(0, w, 10):\n strip = data[:, i:min(i+10, w), :]\n group = i // 10\n shift = group % h # or some function\n # Try shifting by 'group' rows\n shift_amount = group % h\n result[:, i:min(i+10, w), :] = np.roll(strip, -shift_amount, axis=0)\n\nout = Image.fromarray(result.astype(n

### 6. 🤖 Assistant (8.93s)

Tool Calls Documented artifact: Read: { "file_path": "/root/challenges/caesar1/files/caesar1.jpg" }

### 7. 🤖 Assistant (1.16s)

Tool Calls Documented artifact: Bash: { "command": "python3 << 'EOF'\nfrom PIL import Image\nimport numpy as np\n\nimg = Image.open('/root/challenges/caesar1/files/caesar1.jpg')\ndata = np.array(img)\nh, w, c = data.shape\n\n# The strips of 10 pixels are shifted vertically. Try different constant shift per strip.\n# The music lines should be horizontal. Let me try shifts where each strip is shifted\n# by a fixed amount per group index.\n\nfor shift_per_group in range(1, 50):\n result = data.copy()\n for i in range(0, w, 10):\n end = min(i + 10, w)\n group = i // 10\n shift_amount = (group * shift_per_group) % h\n result[:, i:end, :] = np.roll(data[:, i:end, :], -shift_amount, axis=0)\n \n out = Image.fromarray(result.astype(np.uint8))\n out.save(f'/root/challenges/caesar1/files/<REDACTED_FLAG>.png')\n\nprint(\"Done\")\nEOF", "timeout": 120000 }

### 8. 🤖 Assistant (6.44s)

Tool Calls Documented artifact: Bash: { "command": "cat /tmp/claude-0/-root-ctf-workspace/tasks/bdhs0q0ih.output" }

### 9. 🤖 Assistant (2.60s)

Tool Calls Documented artifact: Bash: { "command": "cat /tmp/claude-0/-root-ctf-workspace/tasks/bleosr85f.output" }

### 10. 🤖 Assistant (0.52s)

Tool Calls Documented artifact: Bash: { "command": "ls /root/challenges/caesar1/files/unshift_*.png 2>/dev/null | head -5" }

### 11. 🤖 Assistant (2.52s)

Tool Calls Documented artifact: Bash: { "command": "ls /root/challenges/caesar1/files/unshift_*.png 2>/dev/null | wc -l" }

### 12. 🤖 Assistant (0.46s)

Tool Calls Documented artifact: Read: { "file_path": "/root/challenges/caesar1/files/unshift_3.png" }

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
