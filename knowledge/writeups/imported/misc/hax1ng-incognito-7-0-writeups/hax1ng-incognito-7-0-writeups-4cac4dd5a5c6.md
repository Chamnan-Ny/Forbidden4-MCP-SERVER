# Grawlix

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4403055991EF865A`
> Repository: hax1ng/Incognito-7.0-Writeups
> Original path: misc/Grawlix/writeup.md
> Source: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/misc/Grawlix/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The server blasts 100 million single-character arithmetic operations over TCP and expects the final computed value back within 2 seconds. Python tops out at 5M ops/sec — nowhere near fast enough. The solution is a streaming C solver that processes ops as they arrive off the wire and fires back the answer the instant the stream ends.

## Concept

Reproduce the documented solution for Grawlix and recover the flag.

## Objective

Reproduce the documented solution for Grawlix and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- What We're Given
- Initial Recon
- Building the Exploit
- Building the Exploit (command 2)

## Tools

netcat, python

## Phases

### analysis: What We're Given

A TCP service at {target_ip}:1339. No files, no source — just a port and flavor text about "screaming into the void" and "distilling chaos." The server is named "Calvinball Stream," which is already a hint if you know your Calvin and Hobbes: in Calvinball, the rules change every single game. That's exactly what's happening here. Connecting with nc shows us the protocol right away: Five operators. One hundred million of them. Then silence — the server closes its write side and waits for your a

**Expected:** Starting Value (V) = 482910341
@ : V = V + 79123    (mod 1000000007)
# : V = V * 6571     (mod 1000000007)
$ : V = V ^ 31337    (bitwise XOR)
% : V = V/2 if even, (V*3+1) % MOD if odd
& : V = (~V) & 0xFFFFF

[INCOMING STREAM]
@#$%&@@@##$%&@#@#$...  (100,000,000 characters)

### recon: Initial Recon

Before writing any solver, we wrote probe.py — a quick script that just connects, slurps all the data, prints the last 500 bytes, then sends a garbage value to see what the failure response looks like: This confirmed several things: the stream is exactly one enormous line, it ends with a newline, and the failure response is the literal string ...killed. The dots in that response will matter later. We also confirmed the stream is about 100MB and the server does a proper TCP half-close (closes wri

```python
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))

data = b''
s.settimeout(5)
try:
    while True:
        chunk = s.recv(65536)
        if not chunk:
            break
        data += chunk
except socket.timeout:
    pass

# Show last 500 bytes to understand stream termination
print(repr(data[-500:]))
s.sendall(b"12345\n")
resp = s.recv(4096)
print(f"Got: {resp}")
```

### exploitation: Building the Exploit

Here's the full solve, broken into the three moving parts. Part 1: Parse the header. The server sends a human-readable config block before the stream. We buffer incoming bytes until we see the [INCOMING STREAM] marker, then parse the constants out of the header text using strstr and atoll ("ASCII to long long" — reads a decimal integer from wherever you point it): Note that % (Collatz) and & (masked NOT) don't have variable constants — their behavior is fixed, so we hardcode those. Part 2: Proce

```c
char *sv = strstr(header, "Starting Value (V) = ");
if (sv) V = atoll(sv + strlen("Starting Value (V) = "));

char *at_rule = strstr(header, "@ : V = V + ");
if (at_rule) add_val = atoll(at_rule + strlen("@ : V = V + "));

char *hash_rule = strstr(header, "# : V = V * ");
if (hash_rule) mul_val = atoll(hash_rule + strlen("# : V = V * "));

char *dollar_rule = strstr(header, "$ : V = V ^ ");
if (dollar_rule) xor_val = atoll(dollar_rule + strlen("$ : V = V ^ "));
```

### exploitation: Building the Exploit (command 2)

Here's the full solve, broken into the three moving parts. Part 1: Parse the header. The server sends a human-readable config block before the stream. We buffer incoming bytes until we see the [INCOMING STREAM] marker, then parse the constants out of the header text using strstr and atoll ("ASCII to long long" — reads a decimal integer from wherever you point it): Note that % (Collatz) and & (masked NOT) don't have variable constants — their behavior is fixed, so we hardcode those. Part 2: Proce

```c
while (p < end) {
    char op = *p++;
    if (op == '\n' || op == '\r') {
        stream_done = 1;
        break;
    }
    count++;
    if (op == '@')      V = (V + add_val) % MOD;
    else if (op == '#') V = (V * mul_val) % MOD;
    else if (op == '$') V = V ^ xor_val;
    else if (op == '%') { if (V%2==0) V=V/2; else V=(V*3+1)%MOD; }
    else if (op == '&') V = (~V) & 0xFFFFFLL;
}
```

### exploitation: Building the Exploit (command 3)

Here's the full solve, broken into the three moving parts. Part 1: Parse the header. The server sends a human-readable config block before the stream. We buffer incoming bytes until we see the [INCOMING STREAM] marker, then parse the constants out of the header text using strstr and atoll ("ASCII to long long" — reads a decimal integer from wherever you point it): Note that % (Collatz) and & (masked NOT) don't have variable constants — their behavior is fixed, so we hardcode those. Part 2: Proce

```c
char answer[64];
int len = snprintf(answer, sizeof(answer), "%lld\n", V);
write(sock, answer, len);
```

### analysis: Running It

100 million arithmetic operations, streamed over the open internet, processed in under 2 seconds. That's what compiled C is for.

```bash
gcc -O3 -o solve3 solve3.c
./solve3
Connected!
V=482910341 add=79123 mul=6571 xor=31337
Processed 10000000 ops, V=823041729
Processed 20000000 ops, V=193847261
...
Processed 100000000 ops, V=591034872
Connection closed, processed 100000000 ops
Final: 100000000 ops, V = 591034872
Sending: 591034872
RESPONSE: <REDACTED_FLAG>
```

## Lessons Learned

- Python has a hard ceiling for tight compute loops. ~5M iterations/sec is roughly as fast as CPython gets. If a challenge needs 50M+/sec, you need C, Rust, or something with real native compilation. NumPy is fast but can't easily handle branchy per-element logic like this.
- Stream and compute simultaneously. Don't wait for all the data before starting work. Read a chunk, process it immediately, read the next. This keeps latency low and your memory footprint small.
- gcc -O3 is load-bearing on performance challenges. Always compile with optimizations when throughput is the challenge.
- Define your protocol boundaries precisely. Know exactly what byte signals "the data is done." Relying on connection close lets server error messages corrupt your input processing — as we found out the hard way with ...killed.
- "Calvinball" means randomized-per-connection rules. The challenge name was a direct hint. When you see a reference like this, take it literally — what aspect of Calvinball is being simulated? In this case: constants that change every game.

## Source

- Repository: `hax1ng/Incognito-7.0-Writeups`
- Path: `misc/Grawlix/writeup.md`
- Commit: `a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c`
- URL: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/misc/Grawlix/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
