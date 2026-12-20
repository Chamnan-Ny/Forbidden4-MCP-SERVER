# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1D99FDA1F20610E`
> Repository: Nautilus-Institute/quals-2024
> Original path: pass-it-on/solver/solver.py
> Source: https://github.com/Nautilus-Institute/quals-2024/blob/5e15c5e1a2cb100f86c22e759536327e23af5bf8/pass-it-on/solver/solver.py
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2024
**Difficulty:** 

## Description

# start: # 	    nop                   ; padding so the assembler is happy # 	    nop # 	    nop # 	    nop # 	    wait 0 gpio 1         ; Stall until start bit is asserted # 	    set x, 15 [4]         ; Preload bit counter, then delay until halfway through # 	bitloop:                  ; the first data bit (12 cycles incl wait, set). # 	    wait 1 gpio 1

## Concept

# start: # 	    nop                   ; padding so the assembler is happy # 	    nop # 	    nop # 	    nop # 	    wait 0 gpio 1         ; Stall until start bit is asserted # 	    set x, 15 [4]         ; Preload bit counter, then delay until halfway through # 	bitloop:                  ; the first data bit (12 cycles incl wait, set). # 	    wait 1 gpio 1

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous

## Tools

pwntools

## Phases

### analysis: Review the documented script

# start: # 	    nop                   ; padding so the assembler is happy # 	    nop # 	    nop # 	    nop # 	    wait 0 gpio 1         ; Stall until start bit is asserted # 	    set x, 15 [4]         ; Preload bit counter, then delay until halfway through # 	bitloop:                  ; the first data bit (12 cycles incl wait, set). # 	    wait 1 gpio 1

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
import os
import sys
import time
import json

HOST = os.environ["HOST"]
PORT = int(os.environ["PORT"])
TICKET = os.environ.get("TICKET")

from pwn import *

context.log_level = "DEBUG"
sock = remote(HOST, PORT)

if TICKET:
    sock.readuntil('Ticket please: ')
    sock.sendline(TICKET.encode("latin-1"))
    
time.sleep(1)

payload = {
	# start:
	# 	    nop                   ; padding so the assembler is happy
	# 	    nop
	# 	    nop
	# 	    nop
	# 	    wait 0 gpio 1         ; Stall until start bit is asserted
	# 	    set x, 15 [4]         ; Preload bit counter, then delay until halfway through
	# 	bitloop:                  ; the first data bit (12 cycles incl wait, set).
	# 	    wait 1 gpio 1
	# 	    nop [3]               ; wait until one cycle before the end. this way we can determine landed or not
	# 	    wait 1 gpio 0 side 1  ; wait on data pin. this either returns immediately or delays up to 6 cycles
	# 	    in pins, 1            ; Shift data bit into ISR
	# 	    jmp x-- bitloop
	# 	done:
	# 	    wait 1 gpio 1         ; wait until start bit is high
	"i": [0x01, 0x20, 0x2f, 0xe4, 0x81, 0x20, 0x42, 0xa3, 0x80, 0x38, 0x01, 0x40, 0x46, 0x00, 0x81, 0x20],

	# in base
	"ib": 1,

	# sideset base
	"sb": 0,

	# sideset en
	"se": 1,

	# sideset count
	"sc": 1,

	# input shiftdir
	"isd": 1,

	# autopush
	"as": 1,

	# push thresh
	"ps": 16,
}

sock.sendline(json.dumps(payload))
sock.recvuntil(b"res: ")
flag = sock.recvline().strip().decode("latin-1")
print(flag)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2024`
- Path: `pass-it-on/solver/solver.py`
- Commit: `5e15c5e1a2cb100f86c22e759536327e23af5bf8`
- URL: https://github.com/Nautilus-Institute/quals-2024/blob/5e15c5e1a2cb100f86c22e759536327e23af5bf8/pass-it-on/solver/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
