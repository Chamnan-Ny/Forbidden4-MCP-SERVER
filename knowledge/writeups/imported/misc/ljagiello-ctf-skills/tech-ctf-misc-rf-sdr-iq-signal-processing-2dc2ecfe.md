# CTF Misc - RF / SDR / IQ Signal Processing - QAM-16 Demodulation with Carrier + Timing Recovery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-75B26AE0EB7FABD9`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/rf-sdr.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/rf-sdr.md
> License: see source
> Validation: unverified
> Verification: imported
> Category: misc

**Category:** `misc`
**Subcategory:** `hardware`
**Platform:** ctf-skills
**Difficulty:** 

## Description

# CTF Misc - RF / SDR / IQ Signal Processing

Techniques for Software-Defined Radio (SDR) signal processing using In-phase/Quadrature (IQ) data.

## IQ File Formats
- **cf32** (complex float 32): GNU Radio standard, `np.fromfile(path, dtype=np.complex64)`
- **cs16** (complex signed 16-bit): `np.fromfile(path, dtype=np.int16).reshape(-1,2)`, then `I + jQ`
- **cu8** (complex unsigned 8-bit): RTL-SDR raw format

## Analysis Pipeline

## QAM-16 Demodulation with Carrier + Timing Recovery
QAM-16 (Quadrature Amplitude Modulation) — the key challenge is carrier frequency offset causing constellation rotation (circles instead of points).

**Decision-directed carrier recovery + Mueller-Muller timing:**

**Mueller-Muller timing error detector:**

## Key Insights for RF CTF Challenges
- **Circles in constellation** = constant frequency offset (points rotate at fixed rate, forming a ring)
- **Spirals** = frequency offset that drifts over time (ring radius changes as amplitude/AGC also drifts). If

## Concept

# CTF Misc - RF / SDR / IQ Signal Processing

Techniques for Software-Defined Radio (SDR) signal processing using In-phase/Quadrature (IQ) data.

## IQ File Formats
- **cf32** (complex float 32): GNU Radio standard, `np.fromfile(path, dtype=np.complex64)`
- **cs16** (complex signed 16-bit): `np.fromfile(path, dtype=np.int16).reshape(-1,2)`, then `I + jQ`
- **cu8** (complex unsigned 8-bit): RTL-SDR raw format

## Analysis Pipeline

## QAM-16 Demodulation with Carrier + Timing Recovery
QAM-16 (Quadrature Amplitude Modulation) — the key challenge is carrier frequency offset causing constellation rotation (circles instead of points).

**Decision-directed carrier recovery + Mueller-Muller timing:**

**Mueller-Muller timing error detector:**

## Key Insights for RF CTF Challenges
- **Circles in constellation** = constant frequency offset (points rotate at fixed rate, forming a ring)
- **Spiral

## Objective

Apply the documented QAM-16 Demodulation with Carrier + Timing Recovery technique when a challenge shows the same pattern.

## Validation Notes

Converted from public write-up; not executed. https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/rf-sdr.md

## Indicators

- CTF Misc - RF / SDR / IQ Signal Processing
- hardware
- QAM-16 (Quadrature Amplitude Modulation) — the key challenge is carrier frequency offset causing constellation rotation (circles instead of points).
- QAM-16 Demodulation with Carrier + Timing Recovery

## Tools

Python, python

## Phases

### analysis: Recognize QAM-16 Demodulation with Carrier + Timing Recovery

QAM-16 (Quadrature Amplitude Modulation) — the key challenge is carrier frequency offset causing constellation rotation (circles instead of points).

### exploitation: QAM-16 Demodulation with Carrier + Timing Recovery

Apply the documented qam-16 demodulation with carrier + timing recovery technique with challenge-specific parameters and inspect the result.

```python
# Loop parameters (2nd order PLL)
carrier_bw = 0.02  # wider BW = faster tracking, more noise
damping = 1.0
theta_n = carrier_bw / (damping + 1/(4*damping))
Kp = 2 * damping * theta_n      # proportional gain
Ki = theta_n ** 2                # integral gain

carrier_phase = 0.0
carrier_freq = 0.0

for each symbol sample:
    # De-rotate by current phase estimate
    symbol = raw_sample * np.exp(-1j * carrier_phase)

    # Find nearest constellation point (decision)
    nearest = min(constellation, key=lambda p: abs(symbol - p))

    # Phase error (decision-directed)
    error = np.imag(symbol * np.conj(nearest)) / (abs(nearest)**2 + 0.1)

    # Update 2nd order loop
    carrier_freq += Ki * error
    carrier_phase += Kp * error + carrier_freq
```

### analysis: QAM-16 Demodulation with Carrier + Timing Recovery (implementation 2)

Apply the documented qam-16 demodulation with carrier + timing recovery technique with challenge-specific parameters and inspect the result.

```python
timing_error = (Re(y[n]-y[n-1]) * Re(d[n-1]) - Re(d[n]-d[n-1]) * Re(y[n-1]))
             + (Im(y[n]-y[n-1]) * Im(d[n-1]) - Im(d[n]-d[n-1]) * Im(y[n-1]))
# y = received symbol, d = decision (nearest constellation point)
```

## Lessons Learned

- Identify the challenge class before choosing a tool.
- Document the exact command/script that produced the answer.

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/rf-sdr.md`
- Commit: ``
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/rf-sdr.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/rf-sdr.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/rf-sdr.md#qam-16-demodulation-with-carrier-timing-recovery

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
