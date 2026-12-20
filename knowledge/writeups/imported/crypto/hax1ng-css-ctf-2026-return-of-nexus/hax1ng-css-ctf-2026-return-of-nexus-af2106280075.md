# Chimera Vault

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98B876ED45509FDE`
> Repository: hax1ng/css-ctf-2026-return-of-nexus
> Original path: crypto/chimera-vault/README.md
> Source: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/crypto/chimera-vault/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A networked service with a downloadable source bundle: The prompt is a three-part recipe, and so is the service (server.py). You must clear all three phases in one 45-second connection to get the flag: 1. Acoustic carrier synchronization — decode a session token from a PCM audio burst. 2. Non-commutative matrix drift telemetry — observe a sequence of 3×3 matrices. 3. Resonant knapsack intercept — recover the exact 48-bit solution to a Merkle–Hellman knapsack.

## Concept

Reproduce the documented solution for Chimera Vault and recover the flag.

## Objective

Reproduce the documented solution for Chimera Vault and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/6 snippets parsed; none executed.

## Indicators

- Phase 1 — the carrier
- Phase 2 — the matrix drift
- Phase 2 — the matrix drift (command 2)
- Phase 3 — the knapsack

## Tools

netcat, python

## Phases

### analysis: Phase 1 — the carrier

The session token (0x1000 .. 0xEFFF) is split into two bytes, each modulating one tone. The low byte sets a tone in [440, 1715] Hz, the high byte one in [1200, 2475] Hz, both in 5 Hz steps. With 6400 samples over 0.8 s the FFT bin width is 8000/6400 = 1.25 Hz, so the 5 Hz tone spacing is cleanly resolvable — an exact demodulation, no guessing.

```python
f1 = 440 + (token & 0xFF) * 5
f2 = 1200 + ((token >> 8) & 0xFF) * 5
# 8000 Hz mono PCM, duration 0.8 s, two sine tones + light Gaussian noise
```

### analysis: Phase 2 — the matrix drift

The service prints M_0 … M_3. Because the diagonal drift matrix D has trace exactly W mod N, each step increases trace(M_k) by W. So the "invariant" the prompt mentions is: recoverable from the public matrices, and cross-checked against the other two transitions.

```python
d3 = (W - d1 - d2) % N
self.D = [[d1,0,0],[0,d2,0],[0,0,d3]]      # trace(D) = d1+d2+d3 = W (mod N)
...
def evolve_matrix(self):                    # M_{k+1} = M_k + D
    ...
```

### analysis: Phase 2 — the matrix drift (command 2)

The service prints M_0 … M_3. Because the diagonal drift matrix D has trace exactly W mod N, each step increases trace(M_k) by W. So the "invariant" the prompt mentions is: recoverable from the public matrices, and cross-checked against the other two transitions.

Documented artifact:
W = (trace(M_1) - trace(M_0)) mod N

### analysis: Phase 3 — the knapsack

This is a textbook Merkle–Hellman knapsack: public weights s are the superincreasing private weights r scaled by the modular multiplier W (mod M_mod). Normally breaking it requires recovering W. Here phase 2 *hands you W* — the exact same value is reused as the knapsack multiplier.

```python
self.r = [...]                      # superincreasing sequence, private
self.s = [(W * ri) % self.M_mod for ri in self.r]   # public weights
self.target_sum = sum(b*w for b,w in zip(self.target_bits, self.s))
```

### exploitation: Exploitation

The full client is solve.py; run it as python3 solve.py REMOTE_HOST 7334. It drives all three phases over one socket. Demodulate the carrier. Base64-decode the PCM, take the real FFT, and read off the two strongest bins, mapping each candidate tone frequency back to its byte: If a carrier were ever intrinsically ambiguous the client reconnects rather than guess, but in practice the two tones pin the token uniquely. Trace the invariant and invert the resonance. Parse N, M_mod, the four matrices,

```python
pcm = np.frombuffer(base64.b64decode(carrier_b64), dtype=" spectrum[freq_bins[peaks[0]]]/10}
# token =  + lo such that {440+5*lo, 1200+5*hi} == observed
```

### exploitation: Exploitation (command 2)

The full client is solve.py; run it as python3 solve.py REMOTE_HOST 7334. It drives all three phases over one socket. Demodulate the carrier. Base64-decode the PCM, take the real FFT, and read off the two strongest bins, mapping each candidate tone frequency back to its byte: If a carrier were ever intrinsically ambiguous the client reconnects rather than guess, but in practice the two tones pin the token uniquely. Trace the invariant and invert the resonance. Parse N, M_mod, the four matrices,

```python
traces = [sum(matrices[i][j][j] for j in range(3)) % n for i in range(4)]
w = (traces[1] - traces[0]) % n
assert all((traces[i+1] - traces[i]) % n == w for i in range(3))   # invariant holds

inverse = pow(w, -1, modulus)
private = [weight * inverse % modulus for weight in weights]        # superincreasing r
assert all(private[i] > sum(private[:i]) for i in range(48))

residue = target * inverse % modulus
bits = [0]*48
for i in reversed(range(48)):          # greedy largest-first decode
    if residue >= private[i]:
        bits[i] = 1
        residue -= private[i]
assert residue == 0
assert sum(b*w for b, w in zip(bits, weights)) == target            # re-check against public sum
```

### exploitation: Exploitation (command 3)

The full client is solve.py; run it as python3 solve.py REMOTE_HOST 7334. It drives all three phases over one socket. Demodulate the carrier. Base64-decode the PCM, take the real FFT, and read off the two strongest bins, mapping each candidate tone frequency back to its byte: If a carrier were ever intrinsically ambiguous the client reconnects rather than guess, but in practice the two tones pin the token uniquely. Trace the invariant and invert the resonance. Parse N, M_mod, the four matrices,

```bash
python3 solve.py REMOTE_HOST 7334
Attempt 1: frequencies [...], token candidates ['0x....']
Recovered W=..., vector=0110...01
...
[+] RESONANCE EQUILIBRIUM ACHIEVED. OVERWRITING MASTER KEY...
[+] Flag:
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- Reusing one secret across two sub-systems collapses both. The matrix trace increment and the Merkle–Hellman multiplier were the same W; observing the "harmless" matrix telemetry leaks the knapsack's private key.
- Merkle–Hellman knapsacks are only as strong as the secrecy of the modular multiplier — recover it and a superincreasing knapsack decodes greedily in linear time.
- FFT demodulation is exact when the signal is engineered for it: 0.8 s at 8 kHz gives 1.25 Hz bins, so 5 Hz-spaced tones recover the token byte-for-byte without brute force.
- The flag name itself spells out the intended path: *trace invariance* + *acoustic spectra*.

## Source

- Repository: `hax1ng/css-ctf-2026-return-of-nexus`
- Path: `crypto/chimera-vault/README.md`
- Commit: `7cbcbb44022c3743af5d20968d431f7a55caf583`
- URL: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/crypto/chimera-vault/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
