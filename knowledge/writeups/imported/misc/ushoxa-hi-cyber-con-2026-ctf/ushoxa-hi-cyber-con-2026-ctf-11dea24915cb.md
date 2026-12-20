# Labyrinth — hiCTF 2026 (Misc)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F8D5BCE04408D86`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Miscellaneous/Labyrinth/Labyrinth.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Miscellaneous/Labyrinth/Labyrinth.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Somewhere on this port a server is talking in a language no tool has ever heard of. It has no manual and no patience for strangers, but it does answer, and every answer tells you a little more. Listen closely, learn to speak its tongue, and find your way out of the labyrinth behind it. Not every door that glows is an exit.

## Concept

Somewhere on this port a server is talking in a language no tool has ever heard of. It has no manual and no patience for strangers, but it does answer, and every answer tells you a little more. Listen closely, learn to speak its tongue, and find your way out of the labyrinth behind it. Not every door that glows is an exit.

## Objective

Reproduce the documented solution for Labyrinth — hiCTF 2026 (Misc) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Discovering the framing
- 1. Discovering the framing (command 2)
- 3. Nonce handshake
- 4. Reverse-engineering T(x)

## Tools

python

## Phases

### recon: 1. Discovering the framing

Connect using ncat --ssl 1337. The server's first bytes are: Decoded: Raw HELP/ping lines did not work. Sending a length-prefixed text string (without magic) returned: bad magic; frames start with my banner's first 4 bytes. All subsequent requests must be framed as:

Documented artifact:
magic     = b'LBY\x7f'     # 4 bytes
opcode    = 0x80           # 1 byte
length    = 0x0024         # 2 bytes, big-endian
payload   = 01 + b'LABYRINTH speaks in frames. listen.'

**Expected:** 4c 42 59 7f 80 00 24 01 4c 41 42 59 52 49 4e 54 48 ...

### recon: 1. Discovering the framing (command 2)

Connect using ncat --ssl 1337. The server's first bytes are: Decoded: Raw HELP/ping lines did not work. Sending a length-prefixed text string (without magic) returned: bad magic; frames start with my banner's first 4 bytes. All subsequent requests must be framed as:

```python
def frame(op, payload=b''):
    return b'LBY\x7f' + bytes([op]) + len(payload).to_bytes(2, 'big') + payload
```

**Expected:** 4c 42 59 7f 80 00 24 01 4c 41 42 59 52 49 4e 54 48 ...

### analysis: 3. Nonce handshake

Send 0x01 with the one-byte payload 01. The 0x81 response begins with a stage byte followed by an 8-byte nonce: Send those eight nonce bytes *unchanged* using request opcode 0x10. The server then responds with opcode 0x90 and binary known-answer examples. Use the nonce from the same connection. It changes between sessions.

Documented artifact:
0x81: 01 |  | "PROBE the nonce"

### analysis: 4. Reverse-engineering T(x)

After a successful nonce probe, the 0x90 payload contains: One captured session included: These pairs satisfy: For that example: Send 0x30 with exactly four answer bytes. In a new session, derive the mask dynamically from the first pair (mask = reverse(input_0) XOR output_0) and validate against the other two. A successful response returns an 0xA0 room at the maze entrance.

Documented artifact:
03 | input_0(4) | output_0(4)
   | input_1(4) | output_1(4)
   | input_2(4) | output_2(4)
   | challenge(4) | "ANSWER T(challenge)"

**Expected:** output_0) and validate against the other two.

### analysis: 4. Reverse-engineering T(x) (command 2)

After a successful nonce probe, the 0x90 payload contains: One captured session included: These pairs satisfy: For that example: Send 0x30 with exactly four answer bytes. In a new session, derive the mask dynamically from the first pair (mask = reverse(input_0) XOR output_0) and validate against the other two. A successful response returns an 0xA0 room at the maze entrance.

Documented artifact:
00000000 -> dcdcdcdc
01020304 -> d8dfdedd
de629761 -> bd4bbe02
challenge = 87424ebb

**Expected:** output_0) and validate against the other two.

### analysis: 4. Reverse-engineering T(x) (command 3)

After a successful nonce probe, the 0x90 payload contains: One captured session included: These pairs satisfy: For that example: Send 0x30 with exactly four answer bytes. In a new session, derive the mask dynamically from the first pair (mask = reverse(input_0) XOR output_0) and validate against the other two. A successful response returns an 0xA0 room at the maze entrance.

Documented artifact:
T(x) = reverse_bytes(x) XOR mask
mask = dcdcdcdc          # THIS SESSION ONLY

**Expected:** output_0) and validate against the other two.

### analysis: 5. Parsing rooms and moving

The payload of a room frame 0xA0 consists of: Example: This describes room (0,0), door bitmask 0x04 (South), flags 0, and movement token fe0e. Direction encoding is: Make a move with request opcode 0x20 and three payload bytes: For the sample entrance: 02 fe 0e requests a move South. Successful moves return a new room frame and a new token; always replace the old token. Moving through walls returns wall. token unchanged. Reusing a stale token can reset the session. The maze is session-specific,

Documented artifact:
 +

**Expected:** x(1) | y(1) | door_mask(1) | flags(1) | token(2) | optional text
...
00 00 04 00 fe 0e | "entrance. MOVE dir+token"

### analysis: 6. Lights are not the true exit

Some rooms are marked with flags = 0x02 and a description such as a light!. Exploring them can cause the server to return: Opcode 0x40 can also return that same string. Do not submit it; the challenge explicitly warns that glowing doors are not necessarily exits.

Documented artifact:
0xf0: <REDACTED_FLAG>

**Expected:** return: Opcode 0x40 can also return that same string.

### analysis: 7. The sealed gate and shortest route

A separate response, opcode 0xA1, was observed when entering a sealed gate: The first two bytes encode the destination gate coordinates, not the position you just left. The server transitions into a state that expects ANSWER with the shortest route from the entrance. Further MOVE commands fail with a state error. The exploration algorithm should: 1. Map rooms and legal edges from the door masks while staying in one authenticated TLS session. 2. Record all movements using the fresh token from eac

```python
DIRECTION_BYTE = {'N': 0, 'E': 1, 'S': 2, 'W': 3}
route = 'SESESSENNNENWWS'             # illustration from winning screenshot
payload = bytes(DIRECTION_BYTE[d] for d in route)
sock.sendall(frame(0x30, payload))    # on the already-authenticated TLS connection
```

**Expected:** 03 00 02 01 f2 a1 | "a sealed gate. it asks how you came, by the shortest way"
...
0xee: gate: wrong length route; staying at gate
...
SESESSENNNENWWS
...
02 01 02 01 02 02 01 00 00 00 01 00 03 03 02
...
<REDACTED_FLAG>

### exploitation: 8. Local solver and usage

The accompanying labyrinth_gate_solver.py automates the nonce, reverse/XOR transformation, maze exploration and BFS gate-route candidates. Point it at the current challenge instance: The screenshot shows labyrinth_gate_solver.py recovered the flag from a fresh instance. For reliability, confirm that the instance is still reachable and let the script discover the maze and tokens live. The winning response was op=0xf0 after ANSWER [raw direction bytes].

```bash
python3 labyrinth_gate_solver.py \
  --host labyrinth-079a44b78574.chall.hiddeninvestigations.net \
  --port 1337 --sessions 20
```

**Expected:** shows labyrinth_gate_solver.

## Lessons Learned

- Extract protocol structure from raw bytes and error messages, not from assumptions about text commands.
- Distinguish request opcodes from server-side state numbers.
- Validate reverse-engineered transforms using all provided input/output examples.
- Keep stateful nonce and token interactions on one connection.
- Treat visible flags as possible decoys.
- Follow the *gate* coordinates when building the graph; compute BFS only after adding the gate edge.
- Encode the BFS route as raw direction bytes, not human-readable N/E/S/W text.

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Miscellaneous/Labyrinth/Labyrinth.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Miscellaneous/Labyrinth/Labyrinth.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
