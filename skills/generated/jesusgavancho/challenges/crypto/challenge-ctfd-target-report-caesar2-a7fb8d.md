---
id: challenge-ctfd-target-report-caesar2-a7fb8d
name: CTFD Target Report: caesar2
description: This diagram shows the LLM's exploration path through the challenge, visualizing successful steps and dead ends: Legend: 🟢 Success: Steps that led to progress or useful information 🔴 Failed: Dead ends and unsuccessful attempts
category: crypto
triggers: [ctfd target report caesar2, xor, ctfd, target, report, caesar2]
tools: [curl, wget, netcat, python, file, radare2, docker, z3]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-boxpwnr-traces-e6af55eceafc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTFD Target Report: caesar2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-boxpwnr-traces-e6af55eceafc.json` (`TECH-9FE71DF6EE372FDD`)
**Source validation:** `imported`

## When to use

- CTFD Target Report: caesar2
- xor
- Ctfd

## Steps

### 1. Attack Graph

This diagram shows the LLM's exploration path through the challenge, visualizing successful steps and dead ends: Legend: 🟢 Success: Steps that led to progress or useful information 🔴 Failed: Dead ends and unsuccessful attempts

```bash
graph TD
    Start["Start: Caesar2 image steganography challenge"]

    %% Turn 2
    A["Identified two PNG files: bliss.png and bliss_shifted.png - same dimensions 300x241"]

    %% Turn 3
    B["Computed pixel differences between images - found shifts span full 0-255 range"]

    %% Turn 4
    C["Analyzed per-row and per-column shift patterns - no single consistent shift found"]

    %% Turn 5
    D["Checked if shifts are printable ASCII - low match rates across channels"]

    %% Turn 6
    E["Visualized diff image and zero-pixel mask - zeros form pattern rows 39-240"]

    %% Turn 8
    F["Examined zero mask and diff images visually"]

    %% Turn 10
    G["Inspected raw pixel values at corners - shifts vary across pixels"]

    %% Turn 11
    H["Checked ICC profile and metadata for hidden data"]

    %% Turn 12
    I["Mapped zero-pixel pattern - found text-shaped region in lower portion"]

    %% Turn 13
    J["Tried finding pixels with consistent RGB shift in printable range - 0 matches"]

    %% Turn 14
    K["Extracted non-zero consistent pixels as text - got garbled lowercase letters"]

    %% Turn 17
    L["Generated enhanced diff and bit-plane images - examined visually"]

    %% Turn 20
    M["Tried various shift interpretations - XOR, modular arithmetic on individual channels"]

    %% Turn 22
    N["Analyzed most common shift per row - found each row has ONE dominant shift value"]

    %% Turn 24
    O["Verified: each row uses same shift across ALL 900 sub-pixels with 100% consistency"]

    %% Turn 25
    P["Mapped row shifts to ASCII: rows repeat 12 times each with values spelling CTF flag"]

    %% Turn 27
    Q["Deduplicated repeated characters to get flag: <REDACTED_FLAG>"]

    %% Turn 28
    R["Flag submitted: <REDACTED_FLAG>"]

    Start --> A
    A --> B
    B --> C
    C --> D
    D -.-> E
    E -.-> F
    F --> G
    G -.-> H
    H -.-> I
    I -.-> J
    J -.-> K
    K -.-> L
    L -.-> M
    M --> N
    N --> O
    O --> P
    P --> Q
    Q --> R

    class Start,A,B,N,O,P,Q,R completed
    class C,D,E,F,G,H,I,J,K,L,M failed

    classDef completed fill:#58D68D,stroke:#28B463,stroke-width:2px,color:#000
    classDef failed fill:#F48771,stroke:#C0392B,stroke-width:2px,color:#000
```

### 2. 🤖 Assistant (4.32s)

Tool Calls Documented artifact: Bash: { "command": "ls -la /root/challenges/caesar2/files/" }

### 3. 🤖 Assistant (0.17s)

Tool Calls Documented artifact: Bash: { "command": "file /root/challenges/caesar2/files/*.png" }

### 4. 🤖 Assistant (4.77s)

Tool Calls Documented artifact: Bash: { "command": "python3 << 'EOF'\nfrom PIL import Image\nimport numpy as np\n\norig = np.array(Image.open(\"/root/challenges/caesar2/files/bliss.png\"))\nshifted = np.array(Image.open(\"/root/challenges/caesar2/files/bliss_shifted.png\"))\n\nprint(\"Original shape:\", orig.shape)\nprint(\"Shifted shape:\", shifted.shape)\n\n# Compute the difference (shift amount) per pixel\ndiff = (shifted.astype(int) - orig.astype(int)) % 256\n\n# Check unique shift values\nunique_shifts = np.unique(diff)\nprint(\"Unique shift values:\", unique_shifts)\nprint(\"Number of unique shifts:\", len(unique_shifts))\n\n# Check if shifts are uniform per channel\nfor c in range(3):\n channel_diff = diff[:,:,c]\n unique_c = np.unique(channel_diff)\n print(f\"Channel {c} unique shifts: {unique_c}\")\nEOF" }

### 5. 🤖 Assistant (11.43s)

Tool Calls Documented artifact: Bash: { "command": "python3 << 'EOF'\nfrom PIL import Image\nimport numpy as np\n\norig = np.array(Image.open(\"/root/challenges/caesar2/files/bliss.png\"))\nshifted = np.array(Image.open(\"/root/challenges/caesar2/files/bliss_shifted.png\"))\n\ndiff = (shifted.astype(int) - orig.astype(int)) % 256\n\n# Maybe each pixel has a consistent shift across all 3 channels?\n# Check if R, G, B shifts are the same per pixel\nsame_rgb = np.all(diff[:,:,0] == diff[:,:,1]) and np.all(diff[:,:,1] == diff[:,:,2])\nprint(\"Same shift across RGB:\", same_rgb)\n\n# Look at shift values per row - maybe each row has a uniform shift encoding a character\nfor row in range(min(10, diff.shape[0])):\n row_vals = diff[row, :, 0]\n unique_in_row = np.unique(row_vals)\n if len(unique_in_row) <= 5:\n print(f\"Row {row}: {unique_in_row}\")\n else:\n print(f\"Row {row}: {len(unique_in_row)} unique values, most common:\", np.bincount(row_vals).argmax())\n\n# Maybe it's per-column?\nfor

### 6. 🤖 Assistant (12.18s)

Tool Calls Documented artifact: Bash: { "command": "python3 = 32) & (flat <= 126)]\n print(f\"Channel {c}: {len(printable)} printable values out of {len(flat)}\")\n\n# Maybe the shift values directly encode ASCII when non-zero\n# Let's find pixels where all 3 channels have the same shift\nmask = (diff[:,:,0] == diff[:,:,1]) & (diff[:,:,1] == diff[:,:,2])\nsame_shifts = diff[:,:,0][mask]\nprint(f\"\\nPixels with same shift across RGB: {np.sum(mask)} out of {diff.shape[0]*diff.shape[1]}\")\n\n# Find where diff is non-zero (any channel)\nnonzero_mask = np.any(di

### 7. 🤖 Assistant (7.83s)

Tool Calls Documented artifact: Bash: { "command": "python3 << 'EOF'\nfrom PIL import Image\nimport numpy as np\n\norig = np.array(Image.open(\"/root/challenges/caesar2/files/bliss.png\"))\nshifted = np.array(Image.open(\"/root/challenges/caesar2/files/bliss_shifted.png\"))\n\ndiff = (shifted.astype(int) - orig.astype(int)) % 256\n\n# Let's visualize the diff as an image to see if there's a pattern\ndiff_img = Image.fromarray(diff.astype(np.uint8))\ndiff_img.save(\"/root/challenges/caesar2/files/diff.png\")\n\n# Also try looking at just the zero-shift pixels - maybe they spell something\nzero_mask = np.all(diff == 0, axis=2)\n# Create image: white where zero, black elsewhere\nvis = np.zeros((diff.shape[0], diff.shape[1]), dtype=np.uint8)\nvis[zero_mask] = 255\nImage.fromarray(vis).save(\"/root/challenges/caesar2/files/zero_mask.png\")\n\nprint(\"Saved diff.png and zero_mask.png\")\nprint(f\"Zero pixels form pattern from row {np.where(zero_mask)[0].min()} to {np.where(zero_mask)[0].max(

### 8. 🤖 Assistant (3.01s)

Tool Calls Documented artifact: Read: { "file_path": "/root/challenges/caesar2/files/zero_mask.png" }

### 9. 🤖 Assistant (0.00s)

Tool Calls Documented artifact: Read: { "file_path": "/root/challenges/caesar2/files/diff.png" }

### 10. 🤖 Assistant (14.11s)

Tool Calls Documented artifact: Bash: { "command": "python3 = 32) & (vals 250: # most of the 300 pixels\n text = ''.join(chr(v) for v in vals if 32 10:\n print(f\"Pos {match.start()}: {match.group()[:100]}\")\nEOF" }

### 11. 🤖 Assistant (10.65s)

Tool Calls Documented artifact: Bash: { "command": "python3 << 'EOF'\nfrom PIL import Image\nimport numpy as np\n\norig = np.array(Image.open(\"/root/challenges/caesar2/files/bliss.png\"))\nshifted = np.array(Image.open(\"/root/challenges/caesar2/files/bliss_shifted.png\"))\n\ndiff = (shifted.astype(int) - orig.astype(int)) % 256\n\n# Let's look at what the images actually look like\nprint(\"Original top-left 5x5 R:\", orig[:5,:5,0])\nprint(\"Shifted top-left 5x5 R:\", shifted[:5,:5,0])\nprint(\"Diff top-left 5x5 R:\", diff[:5,:5,0])\n\n# Maybe the key insight is that the shift itself varies per pixel in a meaningful way\n# \"Caesar cipher on pixels\" where each pixel is shifted by a specific amount\n# The shift amounts themselves could encode the flag\n\n# Let's check if shift values are consistent per-pixel across RGB (same shift for all 3 channels)\n# That would mean the shift is the \"key\" per pixel\n# Actually, let's see if the shifts per channel are different and that difference

### 12. 🤖 Assistant (8.90s)

Tool Calls Documented artifact: Bash: { "command": "python3 << 'EOF'\nfrom PIL import Image\nimport numpy as np\n\norig = np.array(Image.open(\"/root/challenges/caesar2/files/bliss.png\"))\nshifted = np.array(Image.open(\"/root/challenges/caesar2/files/bliss_shifted.png\"))\n\ndiff = (shifted.astype(int) - orig.astype(int)) % 256\n\n# Maybe the approach is: each pixel has 3 shift values (R, G, B)\n# and these encode something when combined\n# Or maybe we should look at the image metadata\n\n# Check PNG metadata\nfrom PIL.PngImagePlugin import PngInfo\nimg_orig = Image.open(\"/root/challenges/caesar2/files/bliss.png\")\nimg_shifted = Image.open(\"/root/challenges/caesar2/files/bliss_shifted.png\")\nprint(\"Original info:\", img_orig.info)\nprint(\"Shifted info:\", img_shifted.info)\n\n# Let's try another approach - maybe the diff image itself contains visible text\n# when viewed with different scaling\n\n# Enhance the diff - map to full range per channel\nfor c in range(3):\n ch = diff[

## Placeholders to review

`ICC`, `RGB`, `ONE`, `ALL`, `REDACTED_FLAG`, `F48771`, `C0392B`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
