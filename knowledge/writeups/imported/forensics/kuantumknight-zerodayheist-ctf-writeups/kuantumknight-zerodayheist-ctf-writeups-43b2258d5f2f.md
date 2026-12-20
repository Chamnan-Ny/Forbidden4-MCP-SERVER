# 09 — Last Radio Signal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A15856C49BEB521`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 09-last-radio-signal.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/09-last-radio-signal.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** hard

## Description

A radio transmission was intercepted during the operation. The signal was encoded before transmission. A Windows memory dump was captured during the event. Find the flag. The highest-point forensics challenge in the CTF. A Windows memory dump containing a hidden, encoded radio transmission. The description's phrase "encoded before transmission" is the key hint.

## Concept

A radio transmission was intercepted during the operation. The signal was encoded before transmission. A Windows memory dump was captured during the event. Find the flag. The highest-point forensics challenge in the CTF. A Windows memory dump containing a hidden, encoded radio transmission. The description's phrase "encoded before transmission" is the key hint.

## Objective

Reproduce the documented solution for 09 — Last Radio Signal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Initial Triage of the Memory Dump
- Step 2 — Context Search Around the Process
- Step 4 — Decode Base64
- Full Volatility Workflow (for completeness)

## Tools

python, strings, file, volatility

## Phases

### exfiltration: Step 1 — Initial Triage of the Memory Dump

For any memory dump challenge, the fastest first step is strings. Volatility is powerful, but strings is instantaneous and often reveals the flag without further analysis. These searches help locate the area of the dump where the relevant process or data lives. Finding: Process name radio_service.exe with PID 2048 was identified in the strings output.

```bash
# Quick scan for radio/transmission references
strings memory.raw | grep -i "radio"
strings memory.raw | grep -i "transmission"
strings memory.raw | grep -i "TX"

# Check for known flag format prefixes
strings memory.raw | grep -i "0Day\|ZeroDayHeist\|Heist\|<REDACTED_FLAG>"
```

**Expected:** reveals the flag without further analysis.

### analysis: Step 2 — Context Search Around the Process

Located encoded transmission labelled TX9981: This string was associated with the radio_service process context.

```bash
strings memory.raw | grep -A 10 -B 10 "radio_service"
```

**Expected:** TX9981: MERheS1IZWlzdHt0cmFuc21pc3Npb25faW50ZXJjZXB0ZWR9

### exploitation: Step 4 — Decode Base64

Clean decode, no garbage bytes, valid flag format. Done.

```bash
echo "MERheS1IZWlzdHt0cmFuc21pc3Npb25faW50ZXJjZXB0ZWR9" | base64 -d
0Day-<REDACTED_FLAG>
```

### analysis: Full Volatility Workflow (for completeness)

The challenge was solvable with just strings, but here's how you'd approach it with Volatility3 for a more thorough analysis:

```bash
# 1. Identify OS and profile
vol3 -f memory.raw windows.info

# 2. List running processes
vol3 -f memory.raw windows.pslist

# 3. Find radio_service.exe (PID 2048)
vol3 -f memory.raw windows.pslist | grep radio

# 4. Dump the process memory
vol3 -f memory.raw windows.memmap --pid 2048 --dump

# 5. Search dumped memory for encoded strings
strings pid.2048.dmp | grep -E "^[A-Za-z0-9+/]{40,}={0,2}$"

# 6. Decode
echo "[base64_string]" | base64 -d
```

### analysis: Base64 Verification

You can verify the encoding manually:

```python
import base64

encoded = "MERheS1IZWlzdHt0cmFuc21pc3Npb25faW50ZXJjZXB0ZWR9"
decoded = base64.b64decode(encoded).decode('utf-8')
print(decoded)
# 0Day-<REDACTED_FLAG>

# Verify by re-encoding
print(base64.b64encode(decoded.encode()).decode())
# MERheS1IZWlzdHt0cmFuc21pc3Npb25faW50ZXJjZXB0ZWR9
```

## Lessons Learned

- strings is underrated for memory forensics — in CTFs, the flag is often extractable with just strings | grep.
- Run it first before firing up Volatility.
- Challenge descriptions contain encoding hints — "encoded before transmission" = Base64.
- Know your encoding signatures — Base64's character set and length-divisibility-by-4 rule make it instantly recognisable.
- 800 points ≠ complicated solution — the difficulty here was knowing where to look (memory forensics context), not the decoding step itself.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `09-last-radio-signal.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/09-last-radio-signal.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
