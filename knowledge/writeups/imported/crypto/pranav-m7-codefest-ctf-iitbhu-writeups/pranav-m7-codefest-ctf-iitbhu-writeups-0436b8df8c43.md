# IIT BHU Codefest CTF - Tweaked DAC Writeup (Hardware/Crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE50233D4455CA91`
> Repository: Pranav-m7/Codefest-CTF-IITBHU-Writeups
> Original path: tweaked-dac/README.md
> Source: https://github.com/Pranav-m7/Codefest-CTF-IITBHU-Writeups/blob/6a8da929b3db37a3708454156a5445ddf71548d4/tweaked-dac/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

"We just learned about 8 bit DACs in class and my friend thinks he can encrypt the flag using it. Well he tweaked some values and now thinks it is secure." Attached: .csv file containing voltage values The challenge combines hardware concepts (Digital-to-Analog Converters) with cryptographic analysis, requiring understanding of both domains to solve.

## Concept

We are provided with a .csv file containing a single column of floating-point numbers.

## Objective

Reproduce the documented solution for IIT BHU Codefest CTF - Tweaked DAC Writeup (Hardware/Crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Linear Regression can reverse-engineer unknown transformation parameters
- Using multiple known points (11 characters) provides robust calibration
- The attack requires only basic statistics, not brute force

## Tools

python, file

## Phases

### analysis: 📈 The Data

Opening the CSV, we see values like:

Documented artifact:
1800.55
2950.12
2923.45
1778.89
...

### exploitation: The Solver Script

We wrote a Python script to automatically calculate the calibration using the known string CodefestCTF. Solver Script (solver.py):

```python
import csv
import statistics

FILENAME = "values.csv"
KNOWN_PREFIX = "CodefestCTF" 

def solve():
    # 1. Load Data
    with open(FILENAME, 'r') as f:
        voltages = [float(row[0]) for row in csv.reader(f) if row]

    # 2. Map Known Plaintext (Linear Regression)
    known_ascii = [ord(c) for c in KNOWN_PREFIX]
    known_volts = voltages[:len(known_ascii)]

    # Calculate Slope (m) and Intercept (c)
    # m = Cov(x,y) / Var(x)
    m_x = statistics.mean(known_ascii)
    m_y = statistics.mean(known_volts)
    
    numerator = sum((known_ascii[i] - m_x) * (known_volts[i] - m_y) 
                    for i in range(len(known_ascii)))
    denominator = sum((known_ascii[i] - m_x) ** 2 
                      for i in range(len(known_ascii)))
    
    slope = numerator / denominator
    intercept = m_y - (slope * m_x)

    print(f"[+] Calculated Slope: {slope}")
    print(f"[+] Calculated Intercept: {intercept}")

    # 3. Decrypt Full Flag
    flag = ""
    for v in voltages:
        ascii_val = int(round((v - intercept) / slope))
        flag += chr(ascii_val)

    print(f"[+] Flag: {flag}")

if __name__ == "__main__":
    solve()
```

## Lessons Learned

- What We Learned:

## Source

- Repository: `Pranav-m7/Codefest-CTF-IITBHU-Writeups`
- Path: `tweaked-dac/README.md`
- Commit: `6a8da929b3db37a3708454156a5445ddf71548d4`
- URL: https://github.com/Pranav-m7/Codefest-CTF-IITBHU-Writeups/blob/6a8da929b3db37a3708454156a5445ddf71548d4/tweaked-dac/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
