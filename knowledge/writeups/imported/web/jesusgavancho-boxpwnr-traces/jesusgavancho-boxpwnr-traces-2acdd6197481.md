# CTFD Target Report: seeing-double

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DDB2CA8FE2AAFE62`
> Repository: jesusgavancho/BoxPwnr-Traces
> Original path: ctfd/bsidessf/seeing-double/traces/20260321_191306/report.md
> Source: https://github.com/jesusgavancho/BoxPwnr-Traces/blob/b853de5f1b2c340c7559b314f0ad6b0d1b3503cb/ctfd/bsidessf/seeing-double/traces/20260321_191306/report.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfd
**Difficulty:** 

## Description

Every byte is doubled - "seeing double"! I need to take every other byte to reconstruct the original PNG.

## Concept

Every byte is doubled - "seeing double"! I need to take every other byte to reconstruct the original PNG.

## Objective

Reproduce the documented solution for CTFD Target Report: seeing-double and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 🤖 Assistant (0.46s)
- 🤖 Assistant (0.44s)
- 🤖 Assistant (0.01s)
- 🤖 Assistant (0.78s)

## Tools

curl, wget, netcat, python, file, zsteg, radare2, docker, z3

## Phases

### analysis: 🤖 Assistant (0.46s)

Tool Calls

Documented artifact:
Bash: {
  "command": "ls -la /root/challenges/seeing-double/files/"
}

### analysis: 🤖 Assistant (0.44s)

Tool Calls

Documented artifact:
Bash: {
  "command": "file /root/challenges/seeing-double/files/flag.ppnngg"
}

### analysis: 🤖 Assistant (0.01s)

Tool Calls

Documented artifact:
Bash: {
  "command": "xxd /root/challenges/seeing-double/files/flag.ppnngg | head -20"
}

### analysis: 🤖 Assistant (0.78s)

Tool Calls

Documented artifact:
Bash: {
  "command": "python3 -c \"\ndata = open('/root/challenges/seeing-double/files/flag.ppnngg', 'rb').read()\nout = bytes(data[i] for i in range(0, len(data), 2))\nopen('/root/challenges/seeing-double/files/flag.png', 'wb').write(out)\nprint(f'Written {len(out)} bytes')\n\""
}

### analysis: 🤖 Assistant (3.79s)

Tool Calls

Documented artifact:
Bash: {
  "command": "file /root/challenges/seeing-double/files/flag.png"
}

### analysis: 🤖 Assistant (3.45s)

Tool Calls

Documented artifact:
Read: {
  "file_path": "/root/challenges/seeing-double/files/flag.png"
}

### analysis: 🤖 Assistant (1.10s)

Tool Calls

Documented artifact:
Bash: {
  "command": "python3 -c \"\ndata = open('/root/challenges/seeing-double/files/flag.ppnngg', 'rb').read()\nout = bytes(data[i] for i in range(1, len(data), 2))\nopen('/root/challenges/seeing-double/files/flag2.png', 'wb').write(out)\nprint(f'Written {len(out)} bytes')\n\" && file /root/challenges/seeing-double/files/flag2.png"
}

### analysis: 🤖 Assistant (4.33s)

Tool Calls

Documented artifact:
Read: {
  "file_path": "/root/challenges/seeing-double/files/flag2.png"
}

### analysis: 🤖 Assistant (1.80s)

Tool Calls

Documented artifact:
Bash: {
  "command": "python3 -c \"\na = open('/root/challenges/seeing-double/files/flag.png', 'rb').read()\nb = open('/root/challenges/seeing-double/files/flag2.png', 'rb').read()\nprint(f'Same: {a == b}')\ndiffs = [(i, a[i], b[i]) for i in range(min(len(a), len(b))) if a[i] != b[i]]\nprint(f'Diff count: {len(diffs)}')\nif diffs:\n    print('First 20 diffs:', diffs[:20])\n\""
}

### analysis: 🤖 Assistant (0.86s)

Tool Calls

Documented artifact:
Bash: {
  "command": "apt-get install -y zsteg 2>/dev/null || gem install zsteg 2>/dev/null; zsteg /root/challenges/seeing-double/files/flag.png 2>&1 | head -30"
}

### analysis: 🤖 Assistant (2.64s)

Tool Calls

Documented artifact:
Bash: {
  "command": "python3 -c \"\nfrom PIL import Image\nimport numpy as np\n\nimg1 = np.array(Image.open('/root/challenges/seeing-double/files/flag.png'))\nimg2 = np.array(Image.open('/root/challenges/seeing-double/files/flag2.png'))\n\n# XOR\nxor = img1 ^ img2\nImage.fromarray(xor).save('/root/challenges/seeing-double/files/xor.png')\n\n# Diff amplified\ndiff = np.abs(img1.astype(int) - img2.astype(int)).astype(np.uint8)\ndiff_amp = np.clip(diff * 10, 0, 255).astype(np.uint8)\nImage.fromarray(diff_amp).save('/root/challenges/seeing-double/files/diff.png')\nprint('Done')\n\""
}

### analysis: 🤖 Assistant (4.73s)

Tool Calls

Documented artifact:
Read: {
  "file_path": "/root/challenges/seeing-double/files/xor.png"
}

## Source

- Repository: `jesusgavancho/BoxPwnr-Traces`
- Path: `ctfd/bsidessf/seeing-double/traces/20260321_191306/report.md`
- Commit: `b853de5f1b2c340c7559b314f0ad6b0d1b3503cb`
- URL: https://github.com/jesusgavancho/BoxPwnr-Traces/blob/b853de5f1b2c340c7559b314f0ad6b0d1b3503cb/ctfd/bsidessf/seeing-double/traces/20260321_191306/report.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
