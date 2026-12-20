# CTF Misc - Games, VMs & Constraint Solving (Part 1) - Pixel-Sampling BFS Maze Auto-Solver (HackCon 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D86165E8BE49AA10`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms.md#wasm-game-exploitation-via-patching
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Challenge streams a PNG of a grid maze and expects the player to type WASD moves within a tight time limit. Manual solving is impossible at scale, but the maze is a uniform grid — each cell is exactly N pixels wide and each wall is 1 cell wide.

## Concept

Challenge streams a PNG of a grid maze and expects the player to type WASD moves within a tight time limit. Manual solving is impossible at scale, but the maze is a uniform grid — each cell is exactly N pixels wide and each wall is 1 cell wide.

## Objective

Apply the documented Lua Sandbox Escape via Function Name Injection (CSAW CTF 2016) technique when a challenge shows the same pattern.

## Prerequisites

- Other dangerous environment variables: PYTHONSTARTUP - Script executed on interactive startup PYTHONPATH - Inject modules via path hijacking PYTHONINSPECT - Drop to interactive shell after script How PYTHONWARNINGS works: Setting PYTHONWARNINGS=ignore::antigravity.Foo::0 triggers import antigravity, which opens a URL via $BROWSER. Control $BROWSER to execute arbitrary commands.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- (Tac Tic Toe, Pragyan 2026): Game with unbeatable AI in WebAssembly. Proof/verification system validates moves but doesn't check optimality.
- WASM Game Exploitation via Patching
- (MazeRunna, 0xFun 2026): Roblox game where the flag is hidden in an older published version. Latest version contains a decoy flag.
- Roblox Place File Reversing
- Other dangerous environment variables: PYTHONSTARTUP - Script executed on interactive startup PYTHONPATH - Inject modules via path hijacking PYTHONINSPECT - Drop to interactive she
- Python Environment RCE
- (CTFaaS, LACTF 2026): Container deployer with claimed ServiceAccount isolation.
- Kubernetes RBAC Bypass
- (Chusembly): Web app with custom instruction set (LD, PUSH, PROP, CALL, IDX, etc.) running on a Python backend. Safety check only blocks the word "flag" in source code.
- Custom Assembly Language Sandbox Escape (EHAX 2026)
- Lua sandboxes that filter load() and os.execute() by name can be bypassed if function references exist in other accessible tables or through string concatenation of function names.
- Lua Sandbox Escape via Function Name Injection (CSAW CTF 2016)
- Ruby sandbox uses set_trace_func to monitor execution and block dangerous calls. Bypass: register a TracePoint hook for :c_call events. TracePoint fires at the C-extension level, b
- Ruby Sandbox Escape via TracePoint.trace (HITCON 2017)
- Challenge streams a PNG of a grid maze and expects the player to type WASD moves within a tight time limit. Manual solving is impossible at scale, but the maze is a uniform grid —
- Pixel-Sampling BFS Maze Auto-Solver (HackCon 2018)

## Tools

curl, python, strings, file, netcat

## Phases

### analysis: Recognize Pixel-Sampling BFS Maze Auto-Solver (HackCon 2018)

Challenge streams a PNG of a grid maze and expects the player to type WASD moves within a tight time limit. Manual solving is impossible at scale, but the maze is a uniform grid — each cell is exactly N pixels wide and each wall is 1 cell wide.

### exploitation: Pixel-Sampling BFS Maze Auto-Solver (HackCon 2018)

Apply the documented pixel-sampling bfs maze auto-solver (hackcon 2018) technique with challenge-specific parameters and inspect the result.

```python
import requests, numpy as np
from collections import deque
from PIL import Image
from io import BytesIO

CELL = 10  # measured cell width in pixels

def fetch_grid(url):
    img = np.array(Image.open(BytesIO(requests.get(url).content)).convert('L'))
    rows, cols = img.shape[0] // CELL, img.shape[1] // CELL
    # 1 = wall (dark pixel at cell center), 0 = open
    grid = [[1 if img[r*CELL + CELL//2, c*CELL + CELL//2] < 128 else 0
             for c in range(cols)] for r in range(rows)]
    return grid

def bfs(grid, start, goal):
    dirs = [(-1, 0, 'W'), (1, 0, 'S'), (0, -1, 'A'), (0, 1, 'D')]
    q = deque([(start, '')])
    seen = {start}
    while q:
        (r, c), path = q.popleft()
        if (r, c) == goal:
            return path
        for dr, dc, m in dirs:
            nr, nc = r + dr, c + dc
            if (0 <= nr < len(grid) and 0 <= nc < len(grid[0])
                    and grid[nr][nc] == 0 and (nr, nc) not in seen):
                seen.add((nr, nc))
                q.append(((nr, nc), path + m))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms.md#wasm-game-exploitation-via-patching
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms.md#roblox-place-file-reversing
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms.md#python-environment-rce
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms.md#kubernetes-rbac-bypass
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms.md#custom-assembly-language-sandbox-escape-ehax-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms.md#lua-sandbox-escape-via-function-name-injection-csaw-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms.md#ruby-sandbox-escape-via-tracepointtrace-hitcon-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms.md#pixel-sampling-bfs-maze-auto-solver-hackcon-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
