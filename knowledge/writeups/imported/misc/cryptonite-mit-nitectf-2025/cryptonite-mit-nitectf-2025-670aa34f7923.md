# Powerless Solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-365F23284A9DCE1D`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: hardware/powerless/solution/powerless_solve.ipynb
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/hardware/powerless/solution/powerless_solve.ipynb
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

Public nitectf 2025 write-up for Powerless Solve.

## Concept

Public nitectf 2025 write-up for Powerless Solve.

## Objective

Reproduce the documented solution for Powerless Solve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import median_filter
from tqdm import tqdm
import os
import re

TRACE_DIR = 'powerless_traces'
THRESHOLD = 0.1825
OPERATION_WIDTH = 370
MIN_GAP = 100
NUM_BYTES = 12
SEARCH_WINDOW = 400
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def calculate_moving_variance(trace, window_size=50):
    variance = np.array([np.var(trace[i:i+window_size])
                         for i in range(len(trace)-window_size)])
    variance = np.pad(variance, (0, window_size), mode='edge')
    return variance

def normalize_array(arr):
    return (arr - np.min(arr)) / (np.max(arr) - np.min(arr))

HW = [bin(n).count("1") for n in range(256)]

def xor_internal(mask, key_guess):
    return (mask-key_guess)%256

def align_trace_window(reference_window, trace, ref_start, search_window=200):
    window_len = len(reference_window)
    search_start = max(0, ref_start - search_window)
    search_end = min(len(trace) - window_len, ref_start + search_window)
    min_sad = float('inf')
    aligned_start = ref_start
    
    for pos in range(search_start, search_end + 1):
        trace_window = trace[pos:pos + window_len]
        if len(trace_window) == window_len:
            sad = np.sum(np.abs(reference_window - trace_window))
            if sad < min_sad:
                min_sad = sad
                aligned_start = pos
    
    return aligned_start, min_sad

def mean(X):
    return np.sum(X, axis=0) / len(X)

def std_dev(X, X_bar):
    return np.sqrt(np.sum((X - X_bar)**2, axis=0))

def cov(X, X_bar, Y, Y_bar):
    return np.sum((X - X_bar) * (Y - Y_bar), axis=0)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def identify_byte_windows(trace, num_bytes=12, operation_width=310,
                          threshold=0.164, min_gap=100, plot=True):
    trace = np.array(trace)

    window_size = 50
    variance = calculate_moving_variance(trace, window_size)
    variance_norm = normalize_array(variance)
    variance_smooth = median_filter(variance_norm, size=10)

    high_activity = variance_smooth > threshold
    first_window_end = operation_width

    transitions = np.diff(high_activity.astype(int))
    all_operation_starts = np.where(transitions == 1)[0] + 1

    subsequent_starts = [s for s in all_operation_starts if s >= first_window_end]

    filtered_starts = [0]
    last_start = 0

    for start in subsequent_starts:
        if start - last_start >= min_gap:
            filtered_starts.append(start)
            last_start = start
            if len(filtered_starts) >= num_bytes:
                break

    final_windows = []
    for i, start in enumerate(filtered_starts[:num_bytes]):
        end = min(len(trace), start + operation_width)
        final_windows.append((start, end))

    if len(final_windows)  0:
            gap = start - final_windows[i-1][1]
            period = start - final_windows[i-1][0]
            print(f"  Byte {i}: [{start:5d}, {end:5d}] - width={width:3d} - gap={gap:3d} - period={period:3d}")
        else:
            print(f"  Byte {i}: [{start:5d}, {end:5d}] - width={width:3d}")

    if plot:
        fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(18, 12))

        ax1.plot(trace, linewidth=0.5, alpha=0.8)
        ax1.set_title('Reference Power Trace (trace0)', fontsize=14)
        ax1.set_ylabel('Power', fontsize=12)
        ax1.grid(True, alpha=0.3)

        ax2.plot(variance_smooth, linewidth=1, color='blue')
        ax2.axhline(y=threshold, color='r', linestyle='--',
                   label=f'Threshold={threshold:.4f}', linewidth=2)
        for start in filtered_starts[:num_bytes]:
            ax2.axvline(x=start, color='green', linestyle=':', alpha=0.7, linewidth=1.5)
        ax2.set_title(f'Moving Variance (threshold={threshold:.4f}, min_gap={min_gap})',
                     fontsize=14)
        ax2.set_ylabel('Normalized Variance', fontsize=12)
        ax2.legend(fontsize=10)
        ax2.grid(True, alpha=0.3)

        ax3.plot(trace, linewidth=0.5, alpha=0.6, color='black')
        colors = plt.cm.tab10(np.linspace(0, 1, num_bytes))
        for i, (start, end) in enumerate(final_windows):
            ax3.axvspan(start, end, alpha=0.3, color=colors[i],
                       label=f'Byte {i}')
        ax3.set_title(f'Reference Trace with {len(final_windows)} Identified Byte Windows',
                     fontsize=14)
        ax3.set_xlabel('Sample', fontsize=12)
        ax3.set_ylabel('Power', fontsize=12)
        ax3.legend(bbox_to_anchor=(1.02, 1), loc='upper left', fontsize=9)
        ax3.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig('identified_windows.png', dpi=150, bbox_inches='tight')
        plt.show()
        print("\nWindow identification plot saved")

    return np.array(final_windows)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
print("Loading traces...")

all_files = sorted([f for f in os.listdir(TRACE_DIR) if f.endswith('.npy')])

indices = []
plaintext_arrays = []

for f in all_files:
    match = re.match(r'trace(\d+)_passwd_sent(-?\d+(?:--?\d+)*).npy', f)
    if match:
        indices.append(int(match.group(1)))
        byte_str = match.group(2)
        bytes_list = [int(b) for b in byte_str.split('-') if b]
        plaintext_arrays.append(bytes_list)

sorted_tuples = sorted(zip(indices, all_files, plaintext_arrays))
sorted_files = [t[1] for t in sorted_tuples]
sorted_plaintexts = [t[2] for t in sorted_tuples]

traces = np.array([np.load(os.path.join(TRACE_DIR, f)) for f in sorted_files])

max_bytes = max(len(p) for p in sorted_plaintexts)
plaintexts_array = np.zeros((len(sorted_plaintexts), max_bytes), dtype=np.uint8)

for i, pt in enumerate(sorted_plaintexts):
    for j, byte_val in enumerate(pt):
        plaintexts_array[i, j] = byte_val if byte_val >= 0 else (256 + byte_val)

print(f"Loaded {traces.shape[0]} traces, {traces.shape[1]} samples each")
print(f"Number of bytes per plaintext: {plaintexts_array.shape[1]}")
print(f"First 5 plaintexts:")
for i in range(min(5, len(plaintexts_array))):
    print(f"  Trace {i}: {' '.join(f'{int(b):3d}' for b in plaintexts_array[i])}")
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
print("\nIdentifying byte operation windows...")
ref_trace = traces[0]

windows = identify_byte_windows(
    ref_trace,
    num_bytes=NUM_BYTES,
    operation_width=OPERATION_WIDTH,
    threshold=THRESHOLD,
    min_gap=MIN_GAP,
    plot=True
)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
print("\nAligning traces and performing CPA attack...")
print("Model: correct &= (data[i] == password[i])")

num_bytes = len(windows)
num_traces = traces.shape[0]
bestguess = [0] * num_bytes
cparefs = [0] * num_bytes
all_correlations = []
alignment_info = []

for bnum, (ref_start, ref_end) in enumerate(windows):
    print(f"\nProcessing Byte {bnum} [reference window: {ref_start}:{ref_end}]")

    window_len = ref_end - ref_start

    if bnum == 0:
        print("  Byte 0: No alignment needed")
        aligned_windows = traces[:, ref_start:ref_end]
        aligned_starts = [ref_start] * num_traces
    else:
        print(f"  Aligning {num_traces} traces using SAD...")
        reference_window = ref_trace[ref_start:ref_end]
        aligned_windows = []
        aligned_starts = []

        for trace_idx in tqdm(range(num_traces), desc=f"  Aligning Byte {bnum}"):
            aligned_start, min_sad = align_trace_window(
                reference_window,
                traces[trace_idx],
                ref_start,
                search_window=SEARCH_WINDOW
            )
            aligned_starts.append(aligned_start)
            aligned_window = traces[trace_idx][aligned_start:aligned_start + window_len]
            aligned_windows.append(aligned_window)

        aligned_windows = np.array(aligned_windows)

        offsets = np.array(aligned_starts) - ref_start
        print(f"  Alignment stats: mean_offset={np.mean(offsets):.1f}, "
            f"std_offset={np.std(offsets):.1f}, "
            f"range=[{np.min(offsets)}, {np.max(offsets)}]")

    alignment_info.append(aligned_starts)

    plaintext_byte = plaintexts_array[:, bnum]

    

    print(f"  Performing CPA...")
    t_bar = mean(aligned_windows)
    o_t = std_dev(aligned_windows, t_bar)

    maxcpa = [0] * 256
    correlations_per_key = np.zeros((256, window_len))

    for kguess in range(256):
        hws = np.array([[HW[xor_internal(mask, kguess)] for mask in plaintexts_array[:, bnum]]]).transpose()
        hws_bar = mean(hws)
        o_hws = std_dev(hws, hws_bar)
        correlation = cov(aligned_windows, t_bar, hws, hws_bar)
        cpaoutput = correlation / (o_t * o_hws)
        maxcpa[kguess] = max(cpaoutput)
        correlations_per_key[kguess, :] = cpaoutput

    bestguess[bnum] = (np.argsort(maxcpa)[-2] if np.argmax(maxcpa) == 0x00 else np.argmax(maxcpa))
    cparefs[bnum] = maxcpa[bestguess[bnum]]

    top3_indices = [k for k in np.argsort(maxcpa)[::-1] if k != 0x00][:3]

    print(f"  Top 3 key guesses:")
    for rank, key in enumerate(top3_indices, 1):
        corr = maxcpa[key]
        peak_sample = np.argmax(np.abs(correlations_per_key[key]))
        print(f"    {rank}. Key: <REDACTED_FLAG> ({key:3d}) | Max |Corr|: {corr:.6f} | Peak at sample: {peak_sample}")

    all_correlations.append(correlations_per_key)

print("\nAttack Results:")
print("Best Key Guess: ", " ".join(f"{b:02x}" for b in bestguess))
print("Correlations:   ", " ".join(f"{c:.4f}" for c in cparefs))
print("\nRecovered Password (ASCII): " + "".join(chr(b) if 32 <= b < 127 else '.' for b in bestguess))
```

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `hardware/powerless/solution/powerless_solve.ipynb`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/hardware/powerless/solution/powerless_solve.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
