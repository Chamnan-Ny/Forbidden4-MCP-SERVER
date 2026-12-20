# Second Shift

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73E2CA800F8693BE`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/crypto/second-shift.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/crypto/second-shift.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Files were recovered from a DEADFACE relay server. One "heartbeat" message was captured in both its original (plaintext) form and its encrypted ("processed") form. A second message, a "tasking" instruction, was only recovered in encrypted form. The task is to recover its contents.

## Concept

Files were recovered from a DEADFACE relay server. One "heartbeat" message was captured in both its original (plaintext) form and its encrypted ("processed") form. A second message, a "tasking" instruction, was only recovered in encrypted form. The task is to recover its contents.

## Objective

Reproduce the documented solution for Second Shift and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Step 2: Recover the key stream
- Step 3: Reuse the key stream on the second message
- Step 3: Reuse the key stream on the second message (command 2)
- Flag

## Tools

python

## Phases

### exploitation: Step 2: Recover the key stream

A stream cipher encrypts by XOR-ing the plaintext with a pseudo-random key stream, byte by byte: ciphertext = plaintext XOR keystream. This also means: keystream = ciphertext XOR plaintext. Since both the plaintext and the ciphertext for the heartbeat message are available, the exact key stream used can be recovered:

```python
data_enc = open('relay-heartbeat.enc', 'rb').read()
data_json = open('relay-heartbeat.json', 'rb').read()[:-1]  # drop trailing newline
keystream = bytes(a ^ b for a, b in zip(data_enc, data_json))
print(len(keystream), 'keystream bytes recovered')
```

### analysis: Step 3: Reuse the key stream on the second message

If the relay made the classic mistake of reusing the same key stream for every message it sent (instead of generating a fresh one each time), then XOR-ing the tasking ciphertext with this same recovered key stream should reveal its plaintext too: This immediately printed a readable JSON object: The attack worked on the first try, confirming the relay really did reuse its key stream between messages, exactly the vulnerability the challenge title ("Second Shift", i.e. a second message reusing the

```python
data_enc = open('relay-heartbeat.enc', 'rb').read()
data_json = open('relay-heartbeat.json', 'rb').read()[:-1]
keystream = bytes(a ^ b for a, b in zip(data_enc, data_json))

tasking = open('relay-tasking.enc', 'rb').read()
plaintext = bytes(a ^ b for a, b in zip(tasking, keystream))
print(plaintext)
```

**Expected:** reveal its plaintext too: This immediately printed a readable JSON object: The attack worked on the first try, confirming the relay really did reuse its key stream between messages, exactly the vulnerability the challenge title ("Second Shift", i.

### analysis: Step 3: Reuse the key stream on the second message (command 2)

If the relay made the classic mistake of reusing the same key stream for every message it sent (instead of generating a fresh one each time), then XOR-ing the tasking ciphertext with this same recovered key stream should reveal its plaintext too: This immediately printed a readable JSON object: The attack worked on the first try, confirming the relay really did reuse its key stream between messages, exactly the vulnerability the challenge title ("Second Shift", i.e. a second message reusing the

Documented artifact:
{"type":"tasking","target":"aurora-vpn","action":"stage-access",
 "window":"00:30Z","operator":"mort1cia",
 "note":"Use the backup tunnel. Archive bundle under
 <REDACTED_FLAG> before exfil."}

**Expected:** reveal its plaintext too: This immediately printed a readable JSON object: The attack worked on the first try, confirming the relay really did reuse its key stream between messages, exactly the vulnerability the challenge title ("Second Shift", i.

### flag_recovery: Flag

← Back to index

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/crypto/second-shift.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/crypto/second-shift.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
