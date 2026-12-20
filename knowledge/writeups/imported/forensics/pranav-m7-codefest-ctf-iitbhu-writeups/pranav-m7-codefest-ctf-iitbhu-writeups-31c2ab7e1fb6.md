# IIT BHU Codefest CTF - Spectral Deception Writeup (Steganography/Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BAC22087DCF74A67`
> Repository: Pranav-m7/Codefest-CTF-IITBHU-Writeups
> Original path: spectral-deception/README.md
> Source: https://github.com/Pranav-m7/Codefest-CTF-IITBHU-Writeups/blob/6a8da929b3db37a3708454156a5445ddf71548d4/spectral-deception/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

"We intercepted this strange file. Can you make any sense of it??" File: chall.npy The challenge provides a single NumPy array file, hinting at signal processing or data visualization techniques.

## Concept

The inspection revealed two critical clues that guided our approach:

## Objective

Reproduce the documented solution for IIT BHU Codefest CTF - Spectral Deception Writeup (Steganography/Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Inspect the Array
- Step 1: Inspect the Array (command 2)
- Step 2: Apply Inverse 2D FFT

## Tools

python, file

## Phases

### analysis: Step 1: Inspect the Array

First, we wrote a script to inspect the properties of the array (shape and data type) to understand what kind of data we were dealing with. Inspection Script: Output:

```python
import numpy as np

data = np.load('chall.npy')
print(f"Shape: {data.shape}")
print(f"Type:  {data.dtype}")
```

### analysis: Step 1: Inspect the Array (command 2)

First, we wrote a script to inspect the properties of the array (shape and data type) to understand what kind of data we were dealing with. Inspection Script: Output:

Documented artifact:
Shape: (574, 1366)
Type:  complex64

### analysis: Step 2: Apply Inverse 2D FFT

We wrote the following solver script using numpy and matplotlib: Solver Script (solve.py):

```python
import numpy as np
import matplotlib.pyplot as plt

# 1. Load the spectral data
data = np.load('chall.npy')

# 2. Perform the 2D Inverse Fast Fourier Transform
# This converts the frequency spectrum back into a spatial image.
decoded_matrix = np.fft.ifft2(data)

# 3. Process for Visualization
# The result of an IFFT is still complex numbers. To view it as an image,
# we calculate the magnitude (absolute value) of the signal.
image_data = np.abs(decoded_matrix)

# 4. Center the frequencies (Optional but good practice)
# Sometimes the zero-frequency component needs shifting, though often
# ifft2 output is viewable directly. We try the direct view first.

# 5. Plot the result
plt.figure(figsize=(10, 6))
plt.imshow(image_data, cmap='gray')
plt.title("Decoded Image (Spatial Domain)")
plt.axis('off')  # Hide axes for cleaner look
plt.show()
```

## Lessons Learned

- What We Learned:
- NumPy .npy files can store complex numerical data, including frequency domain representations.
- Complex numbers in image data typically indicate a Fourier Transform has been applied.
- The Inverse 2D FFT (np.fft.ifft2) converts frequency domain data back to spatial domain.
- Taking the magnitude (np.abs()) of complex IFFT results produces viewable grayscale images.
- Challenge titles often contain hints about the technique required (e.g., "Spectral" → Frequency Spectrum).

## Source

- Repository: `Pranav-m7/Codefest-CTF-IITBHU-Writeups`
- Path: `spectral-deception/README.md`
- Commit: `6a8da929b3db37a3708454156a5445ddf71548d4`
- URL: https://github.com/Pranav-m7/Codefest-CTF-IITBHU-Writeups/blob/6a8da929b3db37a3708454156a5445ddf71548d4/spectral-deception/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
