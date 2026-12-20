# rev/cogwartslang

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-804854F83B56E56B`
> Repository: CloudTronUSA/codegate2026-writeups
> Original path: rev/cogwartslang.md
> Source: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/rev/cogwartslang.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge gives us a custom language compiler (grimc) and a runtime (harness). The compiler will compile a Grimoire into something that can be ran by the runtime. The harness will run our function and check the oracle host status. If the oracle reports success, the harness reads flag and prints it. The solve path is to reverse the oracle host logic, understand which commands flip its success bits, and then submit a Grimoire that drives the system into the success state.

## Concept

This challenge gives us a custom language compiler (grimc) and a runtime (harness). The compiler will compile a Grimoire into something that can be ran by the runtime. The harness will run our function and check the oracle host status. If the oracle reports success, the harness reads flag and prints it. The solve path is to reverse the oracle host logic, understand which commands flip its success bits, and then submit a Grimoire that drives the system into the success state.

## Objective

Reproduce the documented solution for rev/cogwartslang and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Final Solve
- Final Solve (command 2)

## Tools

python, strings, file

## Phases

### exploitation: Final Solve

Run it with:

```python
#!/usr/bin/env python3
import re
import socket
import sys

HOST = "{target_ip}"
PORT = 20266

def build_payload() -> str:
    lines = [
        'Scroll "main".',
        'Incantation solve[x] Alohomora',
    ]
    lines.extend('oracle["seed"].' for _ in range(61))
    lines.extend(
        [
            'oracle["checkpoint", 0, 984171264].',
            'oracle["checkpoint", 1, 2916723419].',
            'oracle["checkpoint", 2, 652393318].',
            'oracle["ticket", 369791075].',
            'oracle["witness", 1265400292].',
            "Colloportus.",
        ]
    )
    return "\n".join(lines) + "\n"

def recv_all(sock: socket.socket) -> bytes:
    chunks = []
    while True:
        data = sock.recv(4096)
        if not data:
            break
        chunks.append(data)
    return b"".join(chunks)

def main() -> int:
    host = sys.argv[1] if len(sys.argv) > 1 else HOST
    port = int(sys.argv[2]) if len(sys.argv) > 2 else PORT
    payload = build_payload().encode()

    with socket.create_connection((host, port), timeout=10) as sock:
        sock.sendall(payload)
        sock.shutdown(socket.SHUT_WR)
        output = recv_all(sock).decode("utf-8", errors="replace")

    print(output, end="")

    match = re.search(r"codegate2026\{[^}]+\}", output)
    if match:
        print("\nflag:", match.group(0))
        return 0

    print("\nflag not found", file=sys.stderr)
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
```

### exploitation: Final Solve (command 2)

Run it with:

```bash
python3 solve.py
```

## Source

- Repository: `CloudTronUSA/codegate2026-writeups`
- Path: `rev/cogwartslang.md`
- Commit: `03a808133c21b217d4b56d02616ff70ae5d966ab`
- URL: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/rev/cogwartslang.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
