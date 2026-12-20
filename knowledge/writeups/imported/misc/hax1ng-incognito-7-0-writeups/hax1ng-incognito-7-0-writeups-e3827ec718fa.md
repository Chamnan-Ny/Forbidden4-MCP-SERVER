# Entropy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A736B5584FE6473`
> Repository: hax1ng/Incognito-7.0-Writeups
> Original path: misc/Entropy/writeup.md
> Source: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/misc/Entropy/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

A 51x51 ANSI terminal maze that morphs every ~5 seconds and resets you to the start. The trick: parse the maze walls from xterm-256 color codes, BFS the shortest path, then blast the entire key sequence in one sendall() — you literally cannot afford one keystroke per round-trip against a 5-second time limit.

## Concept

Reproduce the documented solution for Entropy and recover the flag.

## Objective

Reproduce the documented solution for Entropy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/5 snippets parsed; none executed.

## Indicators

- What We're Given
- Initial Recon
- The Vulnerability / Trick
- Building the Exploit

## Tools

netcat, python

## Phases

### analysis: What We're Given

Just a netcat service: And a flavor text that, in retrospect, was actually telling us the whole story: "Order is a fleeting delusion. The pattern is the cage. The cage is the pattern. Submit to the chaos or define it." That word "chaos" is doing real work there. The maze doesn't stay still. The "entropy" in the title isn't just aesthetic — the maze is literally changing state on you. Connecting with nc dumps a wall of terminal color codes to your screen. What renders visually is a 51x51 grid of

```bash
nc {target_ip} 1340
```

**Expected:** showing a two-character hex value (A3, 7F, 00, etc.

### recon: Initial Recon

First thing we did was connect manually and look at what the server was sending. The raw bytes look like: This is xterm-256 ANSI escape sequences — specifically \x1b[48;5;m which sets the background color to palette entry N. The two-character content after it is either a hex byte, the player ><, or the target ▓▓. Key observation: the background color N is what determines walls vs. floors. Dark palette entries are walls, light ones are floors. The hex values shown inside each cell? Decorative noi

**Expected:** \x1b[48;5;21m\x1b[30mAE\x1b[0m\x1b[48;5;228m\x1b[30m7F\x1b[0m...

### analysis: The Vulnerability / Trick

Here's where things got interesting. Watching the captured data across frames revealed something the challenge description was hinting at all along: Every ~13 server frames (~5 seconds of real time), two things happen simultaneously: 1. About 580 out of 2601 cells flip wall-to-floor or floor-to-wall — roughly 22% of the maze rearranges. 2. The player snaps back to (1, 1) no matter where they are. The server header even tells you this is coming: WARNING: TEXTURE MAP COLLAPSE IN 5s. It's not a war

Documented artifact:
frame 1:  player=(1,1)  initial
frame 10: player=(1,1)  MAZE CHANGED (591 cell flips)
frame 23: player=(1,1)  MAZE CHANGED (590 cell flips)
frame 37: player=(1,1)  MAZE CHANGED (587 cell flips)

**Expected:** revealed something the challenge description was hinting at all along: Every ~13 server frames (~5 seconds of real time), two things happen simultaneously: 1.

### exploitation: Building the Exploit

The winning script (solve3.py) has three main parts: a background reader thread, a frame parser, and the BFS + blast loop. Background reader thread — this is crucial. If you try to read-then-send-then-read in a loop, you're constantly fighting socket timeouts and missing frames. Instead, we spawn a thread that just hoovers bytes off the socket as fast as they arrive into a shared buffer: The main thread can snapshot the buffer at any time without blocking. This is what lets us parse "the most re

```python
def reader(s):
    s.settimeout(0.1)
    while running:
        try:
            ch = s.recv(65536)
            if not ch: break
            with buf_lock:
                buf_data += ch
                if len(buf_data) > 2_000_000:
                    buf_data = buf_data[-1_000_000:]  # don't let RAM balloon
        except socket.timeout:
            continue
```

**Expected:** returning the move sequence as a list of w/a/s/d characters.

### exploitation: Building the Exploit (command 2)

The winning script (solve3.py) has three main parts: a background reader thread, a frame parser, and the BFS + blast loop. Background reader thread — this is crucial. If you try to read-then-send-then-read in a loop, you're constantly fighting socket timeouts and missing frames. Instead, we spawn a thread that just hoovers bytes off the socket as fast as they arrive into a shared buffer: The main thread can snapshot the buffer at any time without blocking. This is what lets us parse "the most re

```python
def parse_latest_frame(buf):
    parts = buf.split(b'\x1b[H')
    for p in reversed(parts):
        if len(p) < 40000:
            continue
        cells = [(int(m.group(1)), m.group(2)) for m in CELL_RE.finditer(p)]
        if len(cells) < W*H:
            continue
        cells = cells[:W*H]
        # ... build grid, find player and target
```

**Expected:** returning the move sequence as a list of w/a/s/d characters.

### exploitation: Building the Exploit (command 3)

The winning script (solve3.py) has three main parts: a background reader thread, a frame parser, and the BFS + blast loop. Background reader thread — this is crucial. If you try to read-then-send-then-read in a loop, you're constantly fighting socket timeouts and missing frames. Instead, we spawn a thread that just hoovers bytes off the socket as fast as they arrive into a shared buffer: The main thread can snapshot the buffer at any time without blocking. This is what lets us parse "the most re

```python
def is_wall(c):
    return (17 <= c <= 24) or (52 <= c <= 60) or (232 <= c <= 240)
```

**Expected:** returning the move sequence as a list of w/a/s/d characters.

### analysis: Running It

96 keys, sent in one shot. Done. The flag name — "K4l31d05c0p3 M4z3 M4573r" (Kaleidoscope Maze Master) — makes sense in hindsight. A kaleidoscope keeps shifting but there's always a pattern if you're fast enough to read it.

```bash
python3 solve3.py
[*] connected
[attempt 1] player=(1, 1) target=(49, 49)
  path len 96, blasting keys
[FLAG] <REDACTED_FLAG>
```

## Lessons Learned

- Hex bytes along the BFS path: We sampled 20 cells across 6 frames — values like AE 79 23 50 69 F0 for a single cell across frames. Pure RNG. Concatenating path bytes gave gibberish.
- Wrong flag prefix: solve.py was searching for <REDACTED_FLAG>
- Slow per-step navigation with 80ms sleep: 176 steps × 80ms = ~14 seconds. Morph cycle is ~5 seconds. No amount of BFS optimization fixes a fundamental timing violation.

## Source

- Repository: `hax1ng/Incognito-7.0-Writeups`
- Path: `misc/Entropy/writeup.md`
- Commit: `a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c`
- URL: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/misc/Entropy/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
