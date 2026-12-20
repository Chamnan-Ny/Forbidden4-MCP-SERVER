# 08 — Mint Breach Logs -- Gokul A

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-287A0C534A1DB006`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 08-mint-breach-logs.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/08-mint-breach-logs.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

The Royal Mint's Security Operations Center collected logs throughout the heist. Thousands of events were recorded, including employee activity, authentication attempts, and web requests. Investigators believe the attackers left behind a hidden clue inside the logs. A log analysis challenge — thousands of lines of noise, one hidden signal.

## Concept

The Royal Mint's Security Operations Center collected logs throughout the heist. Thousands of events were recorded, including employee activity, authentication attempts, and web requests. Investigators believe the attackers left behind a hidden clue inside the logs. A log analysis challenge — thousands of lines of noise, one hidden signal.

## Objective

Reproduce the documented solution for 08 — Mint Breach Logs -- Gokul A and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Understand the Log Structure
- Step 2 — Filter for Anomalies
- Step 2 — Filter for Anomalies (command 2)
- Step 3 — First Hex Decode

## Tools

python, file

## Phases

### analysis: Step 1 — Understand the Log Structure

Opening the log file reveals thousands of entries in this format: The vast majority are routine INFO level employee authentication events — pure noise. Manually reviewing every line would take hours.

Documented artifact:
2025-10-31 INFO User employee1 authenticated successfully
2025-10-31 INFO User employee2 authenticated successfully
2025-10-31 INFO User employee3 authenticated successfully
...

**Expected:** reveals thousands of entries in this format: The vast majority are routine INFO level employee authentication events — pure noise.

### analysis: Step 2 — Filter for Anomalies

Instead of reviewing everything, use smart filtering: The tail command reveals a suspicious final entry: This stands out immediately: It's a WARNING (all others were INFO) It hits /admin-backup — a sensitive endpoint The token parameter is a long hex string

```bash
# Look for non-INFO entries
grep -v "INFO" security.log

# Specifically look for WARNING or ERROR
grep -E "WARNING|ERROR|CRITICAL" security.log

# Check the end of the file (attackers often append)
tail -50 security.log

# Count unique event types
awk '{print $2}' security.log | sort | uniq -c
```

### analysis: Step 2 — Filter for Anomalies (command 2)

Instead of reviewing everything, use smart filtering: The tail command reveals a suspicious final entry: This stands out immediately: It's a WARNING (all others were INFO) It hits /admin-backup — a sensitive endpoint The token parameter is a long hex string

Documented artifact:
2025-10-31 WARNING Suspicious Request GET /admin-backup?token=<REDACTED_SECRET>

### exploitation: Step 3 — First Hex Decode

Extract the token and decode from hex: The output is still hex — double encoding confirmed.

```bash
echo "3664363936653734356636633666363737333566373236353736363536313663356637343732373537343638" | xxd -r -p
6d696e745f6c6f67735f72657665616c5f7472757468
```

**Expected:** output is still hex — double encoding confirmed.

### exploitation: Step 4 — Second Hex Decode

Plaintext revealed: mint_logs_reveal_truth

```bash
echo "6d696e745f6c6f67735f72657665616c5f7472757468" | xxd -r -p
mint_logs_reveal_truth
```

### exploitation: One-liner Solution

Once you spot the token, the entire decode chain can run as a pipeline: Or in Python:

```bash
echo "3664363936653734356636633666363737333566373236353736363536313663356637343732373537343638" \
  | xxd -r -p \
  | xxd -r -p
mint_logs_reveal_truth
```

### exploitation: One-liner Solution (command 2)

Once you spot the token, the entire decode chain can run as a pipeline: Or in Python:

```python
token = <REDACTED_SECRET>"
layer1 = bytes.fromhex(token).decode()   # → hex string
layer2 = bytes.fromhex(layer1).decode()  # → plaintext
print(layer2)  # mint_logs_reveal_truth
```

## Lessons Learned

- tail before grep — in CTF log challenges, the interesting entry is almost always at the end of the file.
- Double encoding is common — always try a second decode pass if the first output still looks encoded.
- WARNING/ERROR level entries are always worth investigating — if a log is mostly INFO, any deviation is intentional signal.
- HTTP query parameters in logs are goldmines — ?token=, ?data=, ?payload= are classic CTF hiding spots.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `08-mint-breach-logs.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/08-mint-breach-logs.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
