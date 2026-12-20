# Breaking BlackHat 2025 Qualifiers Crypto Challenges with GPT: A Complete CTF Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B5EB3798D0DFFCC`
> Repository: Hope0351/CTF-collection
> Original path: 03-crypto/writeups/medium/breaking-blackhat-2025-crypto-challenges-with-gpt-a-complete-ctf-writeup-f651061.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/breaking-blackhat-2025-crypto-challenges-with-gpt-a-complete-ctf-writeup-f651061.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This exploit will give four possible flags in the output, and only one of them will be correct.

## Concept

Reproduce the documented solution for Breaking BlackHat 2025 Qualifiers Crypto Challenges with GPT: A Complete CTF Writeup and recover the flag.

## Objective

Reproduce the documented solution for Breaking BlackHat 2025 Qualifiers Crypto Challenges with GPT: A Complete CTF Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Hatagawa
- Hatagawa-II
- Whack A Scratch
- Whack A Scratch (command 2)

## Tools

python

## Phases

### analysis: Hatagawa

Perform the documented Hatagawa step.

```text
# Let's solve the user's instance from the 4 ciphertexts they pasted.
# We'll implement robust 2-adic bit-by-bit root finding for x^k ≡ A (mod 2^64)
# and enumerate the small ambiguity, then decrypt and pick the plausible flag.

from typing import List, Tuple
import binascii

MASK64 = (1 int:
if n == 0: return 64
return (n & -n).bit_length()-1

def first_block_u64(h: str) -> int:
b = bytes.fromhex(h)[:8]
return int.from_bytes(b, 'big')

def geom_series_mod_2n(a: int, k: int, nbits: int = 64) -> int:
mod = 1 int:
assert x & 1
inv = 1
m = 2
for _ in range(1, nbits):
m  List[int]:
"""Find all odd solutions a (mod 2^nbits) to a^k ≡ A, constrained to a ≡ 5 (mod 8).
We do bit-by-bit lifting by trying both choices at each new bit and keeping those that satisfy."""
roots = [5] # start with 5 mod 8
for bit in range(3, nbits):
M_next = 1 > v
d1 = diffs[idx+1] >> v
A_low = (d1 * inv_mod_2n_odd(d0, 64 - v)) % (1 > vk
Bprime = B >> vk
invSprime = inv_mod_2n_odd(Sprime, 64 - vk)
base_c = (Bprime * invSprime) % (1  int:
return int(bs.startswith(b'<REDACTED_FLAG>')) + sum(32 <= b <= 126 for b in bs)

best = None
if solutions:
best = max(solutions, key=lambda t: score(t[3]))

print("k_blocks:", k_blocks, "v2(diffs):", [v2(d) for d in diffs], "min v:", v)
print("A candidates:", [hex(A) for A in A_candidates])

if best:
A,a,c,pt = best
print("Chosen A,a,c:", hex(A), hex(a), hex(c))
print("Plaintext guess:", pt)
print("As ASCII:", pt.decode('ascii', errors='replace'))
else:
print("No candidates found (unexpected).")
```

### analysis: Hatagawa-II

This exploit will give four possible flags in the output, and only one of them will be correct.

```text
# Compute all candidate flags for Hatagawa II instance using 5 ciphertext lines.
from typing import List, Tuple, Set

hex_lines = [
"a25f483211ad62d0",
"02682304c61cfe41",
"903dbbc1bd9661f2",
"06f5ea558511deeb",
"b9017794e283b7a4",
]

def split_pairs(hexes: List[str]) -> List[Tuple[int,int]]:
pairs = []
for h in hexes:
b = bytes.fromhex(h)
u = int.from_bytes(b[:8], 'big')
v = int.from_bytes(b[8:], 'big')
pairs.append((u, v))
return pairs

pairs = split_pairs(hex_lines)

def lift_solve_with_all_constraints(pairs: List[Tuple[int,int]]):
# Lift unknowns a,c,P0,P1 modulo 2^{i+1} from i=0..63
states: Set[Tuple[int,int,int,int]] = set()
# init for i=0 (mod 2): a0=1, c0=1; try p0_0,p1_0 in {0,1}
for p0b in (0,1):
for p1b in (0,1):
a_low=1; c_low=1; p0_low=p0b; p1_low=p1b
ok=True
for idx,(u,v) in enumerate(pairs):
if ((v ^ p1_low) - (a_low*(u ^ p0_low) + c_low)) & 1: ok=False;break
if idx+1  20000 and i < 40:
states = set(list(states)[:20000])
return states

sol = lift_solve_with_all_constraints(pairs)
if not sol:
print("No solutions — add 1–2 more lines and retry.")
else:
candidates = []
for (a,c,p0,p1) in sol:
pt = p0.to_bytes(8,'big') + p1.to_bytes(8,'big')
candidates.append("<REDACTED_FLAG>")
# de-dup same plaintext
uniq = sorted(set(candidates))
print("Possible flags ({}):".format(len(uniq)))
for f in uniq:
print(f)
```

**Expected:** output, and only one of them will be correct.

### analysis: Whack A Scratch

This was one of the harder challenges, and solving it was tough even with GPT. It required careful prompt engineering and well-structured commands. After about five hours of intense prompting, the solution finally worked on the third code attempt. Run scripts with these arguments:

```bash
python3    - start-batch 256 - max-batch 16192 - timeout 120
```

### analysis: Whack A Scratch (command 2)

This was one of the harder challenges, and solving it was tough even with GPT. It required careful prompt engineering and well-structured commands. After about five hours of intense prompting, the solution finally worked on the third code attempt. Run scripts with these arguments:

```text
#!/usr/bin/env python3
# Whack-A-Scratch solver (stream-safe burst pipelining + checkpoint/resume + progress + cashbox retry)

import argparse, json, os, queue, re, signal, socket, sys, threading, time

# -------------------- CLI --------------------
def parse_args():
p = argparse.ArgumentParser(description="Whack-A-Scratch solver (stream-safe burst/parallel/resumable)")
p.add_argument("host")
p.add_argument("port", type=int)
p.add_argument("--start-batch", type=int, default=256, help="initial burst per write")
p.add_argument("--max-batch", type=int, default=4096, help="max burst per write")
p.add_argument("--timeout", type=float, default=20.0, help="socket read timeout seconds")
p.add_argument("--status-interval", type=float, default=2.0, help="progress update interval seconds")
p.add_argument("--retry", type=int, default=20, help="cashbox open retries")
p.add_argument("--retry-delay", type=float, default=1.0, help="delay between cashbox retries (s)")
p.add_argument("--redo", action="store_true", help="ignore checkpoint-done flags and recompute all diagonals")
return p.parse_args()

args = parse_args()
HOST, PORT = args.host, args.port
START_BATCH, MAX_BATCH, TIMEOUT = args.start_batch, args.max_batch, args.timeout
STATUS_INTERVAL = args.status_interval
RETRY_N, RETRY_D = args.retry, args.retry_delay
REDO = args.redo

# -------------------- constants --------------------
INT_MOD = (1  12 targets

# -------------------- regex prompts --------------------
PROMPT_MENU = re.compile(r"\|\s+Menu\s*\(", re.S | re.I)
ASK_OPEN = re.compile(r"The cash box requires a key", re.I)
RETRIEVE = re.compile(r"You retrieve (\d+) credits\.", re.I)

# per-line tokens (we parse line-by-line to avoid split-line misses)
SUB_OK = "you whacked the ticket machine"
SUB_BROKE = "YOU BROKE MY TICKET MACHINE?!"

# -------------------- checkpoint --------------------
CKPT = f"_{PORT}.json"
ckpt_lock = threading.Lock()

def default_state():
return {
"work0": [0]*DIM, "work1": [0]*DIM, # whack counts per diagonal (kept even after done)
"val0": [0]*DIM, "val1": [0]*DIM, # recovered diagonal values
"done0": [False]*DIM, "done1": [False]*DIM,
}

def load_ckpt():
if not os.path.exists(CKPT):
return default_state()
try:
with open(CKPT, "r") as f:
st = json.load(f)
base = default_state()
for k in base:
if k in st and isinstance(st[k], list) and len(st[k]) == len(base[k]):
base[k] = st[k]
return base
except Exception:
return default_state()

def save_ckpt(state):
tmp = CKPT + ".tmp"
with open(tmp, "w") as f:
json.dump(state, f)
os.replace(tmp, CKPT)

STATE = load_ckpt()

# allow redo: recompute all diagonals fresh
if REDO:
with ckpt_lock:
STATE["done0"] = [False]*DIM
STATE["done1"] = [False]*DIM
STATE["val0"] = [0]*DIM
STATE["val1"] = [0]*DIM
save_ckpt(STATE)

# current burst sizes (for status)
BATCH0 = [0]*DIM
BATCH1 = [0]*DIM

# -------------------- socket helpers --------------------
def recv_until(sock, patterns, timeout=TIMEOUT):
"""Read until ANY regex pattern matches; return accumulated text (may include extra)."""
sock.settimeout(timeout)
buf = b""
while True:
txt = buf.decode(errors="ignore")
if any(p.search(txt) for p in patterns):
return txt
try:
chunk = sock.recv(65536)
if not chunk:
return txt # EOF
buf += chunk
except (TimeoutError, socket.timeout):
return txt

def resync_to_menu(sock):
"""Nudge and read until Menu appears."""
try:
sock.sendall(b"\n")
except Exception:
pass
txt = recv_until(sock, [PROMPT_MENU], timeout=TIMEOUT)
return PROMPT_MENU.search(txt) is not None

def connect():
s = socket.create_connection((HOST, PORT), timeout=20.0)
try:
s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
except Exception:
pass
resync_to_menu(s)
return s

# -------------------- burst whacking (stream-safe) --------------------
def send_burst(sock, i, j, k, n):
"""Send 'w' + '(i,j,k)' exactly n times without waiting."""
payload = ("w\n" + f"({i},{j},{k})\n") * n
sock.sendall(payload.encode())

def whack_diag_worker(mat_idx, diag_idx, out_q):
# skip if already done
with ckpt_lock:
if STATE[f""][diag_idx]:
out_q.put((mat_idx, diag_idx, STATE[f""][diag_idx]))
return
count = int(STATE[f""][diag_idx])

def ensure_conn():
while True:
try:
s_ = connect()
return s_
except Exception:
time.sleep(0.2)

s = ensure_conn()
batch = START_BATCH
carry = "" # line-buffer carry across recv() calls
last_save = time.time()

while True:
try:
with ckpt_lock:
(BATCH0 if mat_idx==0 else BATCH1)[diag_idx] = batch

if not resync_to_menu(s):
s.close(); s = ensure_conn()

send_burst(s, mat_idx, diag_idx, diag_idx, batch)

ok_seen = 0
broke_seen = False
s.settimeout(TIMEOUT)

# stream-safe line parsing
while ok_seen < batch and not broke_seen:
chunk = s.recv(65536).decode(errors="ignore")
if not chunk:
s.close(); s = ensure_conn(); break

carry += chunk
while True:
nl = carry.find("\n")
if nl == -1:
break
line = carry[:nl]
carry = carry[nl+1:]
```

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `03-crypto/writeups/medium/breaking-blackhat-2025-crypto-challenges-with-gpt-a-complete-ctf-writeup-f651061.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/breaking-blackhat-2025-crypto-challenges-with-gpt-a-complete-ctf-writeup-f651061.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
