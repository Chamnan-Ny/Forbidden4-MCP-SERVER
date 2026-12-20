# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-19E27EDBFB25A231`
> Repository: acisoru/ctfcup2026-quals
> Original path: reverse/21st-century-man/solve/solve.py
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/21st-century-man/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

solve.py -- read the flag out of the iCE40 bitstream without running it.

    iceunpack g.bin g.asc
    icebox_vlog -s -n chip -p pins.pcf g.asc > g.v        # pcf: clk 35, uart_rxd 6, uart_txd 9
    python3 solve.py g.v flag.png                          # needs numpy, scipy, pillow
    python3 solve.py g.v flag.png --port /dev/ttyUSB0      # + pyserial: also the exact |g| 0, 1->8, 2->4, ...). The address order is kept.

All 26 BRAMs share the address and enable nets; a word's group is selected by
an output mux that ABC has rewritten beyond easy recognition, so which re-BRAM
goes with which im-BRAM is recovered from the data instead: the zeros lie on
the outline of the letters a few thousandths apart, so with the right pairing
most points have a very close neighbour, while a wrong pairing scatters 256
points over the strip. Pairs are chosen by hill climbing on the number of
points whose

## Concept

solve.py -- read the flag out of the iCE40 bitstream without running it.

    iceunpack g.bin g.asc
    icebox_vlog -s -n chip -p pins.pcf g.asc > g.v        # pcf: clk 35, uart_rxd 6, uart_txd 9
    python3 solve.py g.v flag.png                          # needs numpy, scipy, pillow
    python3 solve.py g.v flag.png --port /dev/ttyUSB0      # + pyserial: also the exact |g| 0, 1->8, 2->4, ...). The address order is kept.

All 26 BRAMs share the address and enable nets; a word's group is selected by
an output mux that ABC has rewritten beyond easy recognition, so which re-BRAM
goes with which im-BRAM is recovered from the data instead: the zeros lie on
the outline of the letters a few thousandths apart, so with the right pairing
most points have a very close neighbour, while a wrong pairing scatters 256
points over the strip. Pairs are chosen by hill climbing on the number of
points whose

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- reverse_engineering
- Python

## Tools

python, numpy

## Phases

### analysis: Review the documented script

solve.py -- read the flag out of the iCE40 bitstream without running it.

    iceunpack g.bin g.asc
    icebox_vlog -s -n chip -p pins.pcf g.asc > g.v        # pcf: clk 35, uart_rxd 6, uart_txd 9
    python3 solve.py g.v flag.png                          # needs numpy, scipy, pillow
    python3 solve.py g.v flag.png --port /dev/ttyUSB0      # + pyserial: also the exact |g| 0, 1->8, 2->4, ...). The address order is kept.

All 26 BRAMs share the address and enable nets; a word's group is selected by
an output mux that ABC has rewritten beyond easy recognition, so which re-BRAM
goes with which im-BRAM is recovered from the data instead: the zeros lie on
the outline of the letters a few thousandths apart, so with the right pairing
most points have a very close neighbour, while a wrong pairing scatters 256
points over the strip. Pairs are chosen by hill climbing on the number of
points whose

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""
solve.py -- read the flag out of the iCE40 bitstream without running it.

    iceunpack g.bin g.asc
    icebox_vlog -s -n chip -p pins.pcf g.asc > g.v        # pcf: clk 35, uart_rxd 6, uart_txd 9
    python3 solve.py g.v flag.png                          # needs numpy, scipy, pillow
    python3 solve.py g.v flag.png --port /dev/ttyUSB0      # + pyserial: also the exact |g| 0, 1->8, 2->4, ...). The address order is kept.

All 26 BRAMs share the address and enable nets; a word's group is selected by
an output mux that ABC has rewritten beyond easy recognition, so which re-BRAM
goes with which im-BRAM is recovered from the data instead: the zeros lie on
the outline of the letters a few thousandths apart, so with the right pairing
most points have a very close neighbour, while a wrong pairing scatters 256
points over the strip. Pairs are chosen by hill climbing on the number of
points whose nearest neighbour is closer than ~1/60 of the strip height.
(re and im are told apart by size: |im|  list of (name, read_mode, [256 x 16-bit words], rdata nets msb..lsb)"""
    out = []
    for params, name, conn in re.findall(r'SB_RAM40_4K\s*#\((.*?)\)\s*(\w+)\s*\((.*?)\);', verilog, re.S):
        rm = int(re.search(r'READ_MODE\((\d)\)', params).group(1))
        init = {int(k, 16): int(v, 16) for k, v in re.findall(r"INIT_([0-9A-F])\(256'h([0-9a-fA-F]+)\)", params)}
        bits = 0
        for k in range(16):
            bits |= init.get(k, 0) > (16 * i)) & 0xFFFF for i in range(256)]
        words = [sum(((w >> REV4[p]) & 1)  2 else "flag.png")
    roms = [(n, w) for n, rm, w, _ in parse_brams(open(src).read()) if rm == 0 and any(w)]
    print(f"{len(roms)} ROM block RAMs")

    def is_im(words):
        return sum(all(((w >> k) & 1) == ((w >> 15) & 1) for k in range(10, 15)) for w in words) > 0.9 * len(words)
    ims = [r for r in roms if is_im(r[1])]
    res = [r for r in roms if not is_im(r[1])]
    print(f"  {len(res)} hold re, {len(ims)} hold im")
    assert len(ims) == len(res)
    R = np.array([[s16(w) / 4096.0 for w in r[1]] for r in res])
    I = np.array([[s16(w) / 4096.0 for w in r[1]] for r in ims])
    close = (I.max() - I.min()) / 60

    def points(perm):
        pts = np.stack([R.ravel(), I[perm].ravel()], 1)
        return pts[np.all(pts != 0, axis=1)]           # the unused tail of the last group

    def cost(perm):
        pts = points(perm)
        d, _ = cKDTree(pts).query(pts, k=2)
        return -int((d[:, 1] 12} (re) + {ims[best_p[a]][0]: 3 * close)[0]          # poles are isolated; zeros mostly are not
    print(f"asking the device at the {len(cand)} isolated points to tell poles from zeros ...")
    kind = np.ones(len(pts), int)                       # +1: zero
    for n, i in enumerate(cand):
        f = dev.query(*pts[i])["flags"]
        if f & 0x02:
            kind[i] = -1
        elif not f & 0x04:
            print(f"  point {i} {pts[i]} is neither a zero nor a pole?! flags {f:#x}")
        if n % 50 == 49:
            print(f"  {n + 1}/{len(cand)}, {int((kind == -1).sum())} poles so far")
    poles = np.where(kind == -1)[0]
    zeros = np.where(kind == 1)[0]
    print(f"  {len(zeros)} zeros, {len(poles)} poles")

    # log|g(z)| = sum log|z - a_j| - sum m_k log|z - b_k| - log c  ->  least squares for m_k, log c
    n = len(poles) + 60
    rng = np.random.default_rng(1)
    q = np.stack([rng.uniform(pts[:, 0].min(), pts[:, 0].max(), n), rng.uniform(pts[:, 1].min(), pts[:, 1].max(), n)], 1)
    print(f"asking the device at {n} random points for the pole orders and the level ...")
    rows, rhs = [], []
    for i, (x, y) in enumerate(q):
        r = dev.query(x, y)
        if not np.isfinite(r["log2abs"]):
            continue
        z = complex(x, y)
        za = np.log(np.abs(z - (pts[zeros, 0] + 1j * pts[zeros, 1]))).sum()
        zb = np.log(np.abs(z - (pts[poles, 0] + 1j * pts[poles, 1])))
        rows.append(np.r_[-zb, -1.0])
        rhs.append(r["log2abs"] * np.log(2) - za)
        if i % 50 == 49:
            print(f"  {i + 1}/{n}")
    sol, *_ = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)
    orders = np.rint(sol[:-1]).astype(int)
    print(f"  pole orders {orders.min()}..{orders.max()} (max rounding error {np.abs(sol[:-1] - orders).max():.3f}), "
          f"log c = {sol[-1]:.3f}")
    res = np.array(rhs) - np.array(rows) @ np.r_[orders, sol[-1]]
    log_c = sol[-1] + res.mean()

    a = pts[zeros, 0] + 1j * pts[zeros, 1]
    b = pts[poles, 0] + 1j * pts[poles, 1]
    ink = np.empty((H, W), bool)
    for i, y in enumerate(ys):
        z = xs + 1j * y
        la = np.log(np.abs(z[:, None] - a[None, :])).sum(1) - (orders * np.log(np.abs(z[:, None] - b[None, :]))).sum(1) - log_c
        ink[i] = la  5A re im e flags xor"""

    def __init__(self, port, baud=921600, timeout=60):
        import serial
        self.ser = serial.Serial(port, baud, timeout=timeout)

    def query(self, x, y):
        import math
        import struct
        payload = struct.pack("<ff", x, y)
        chk = 0
        for c in payload:
            chk ^= c
        self.ser.write(bytes([0xA5]) + payload + bytes([chk]))
        while True:
            h = self.ser.read(1)
            if not h:
                raise TimeoutError("no reply")
            if h[0] == 0x5A:
                break
        body = self.ser.read(14)
        re_, im, e, flags = struct.unpack("<ffiB", body[:13])
        if flags & 0x06 or not (math.isfinite(re_) and math.isfinite(im)):
            l2 = math.inf if flags & 0x02 else -math.inf
        else:
            l2 = e + 0.5 * math.log2(re_ * re_ + im * im)
        return dict(flags=flags, log2abs=l2)

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `reverse/21st-century-man/solve/solve.py`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/21st-century-man/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
