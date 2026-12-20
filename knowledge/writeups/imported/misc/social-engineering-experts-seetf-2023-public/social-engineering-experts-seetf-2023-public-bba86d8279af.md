# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-405ABFC24128B13D`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/misc/Dig your ears/solve/solve.py
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/Dig%20your%20ears/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Open the .wav file # Get the sample rate and number of channels # Read the entire audio file into a numpy array # Split the audio data into 10 millisecond chunks # Create a list to store the bits # Loop through each audio chunk # Apply a window function to the audio chunk # Perform the FFT on the windowed audio chunk # Get the dominant frequency

## Concept

Open the .wav file # Get the sample rate and number of channels # Read the entire audio file into a numpy array # Split the audio data into 10 millisecond chunks # Create a list to store the bits # Loop through each audio chunk # Apply a window function to the audio chunk # Perform the FFT on the windowed audio chunk # Get the dominant frequency

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- miscellaneous

## Tools

file, numpy

## Phases

### analysis: Review the documented script

Open the .wav file # Get the sample rate and number of channels # Read the entire audio file into a numpy array # Split the audio data into 10 millisecond chunks # Create a list to store the bits # Loop through each audio chunk # Apply a window function to the audio chunk # Perform the FFT on the windowed audio chunk # Get the dominant frequency

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
import wave
import numpy as np

# Open the .wav file
with wave.open("sample.wav", "rb") as wave_file:

    # Get the sample rate and number of channels
    sample_rate = wave_file.getframerate()
    num_channels = wave_file.getnchannels()

    # Read the entire audio file into a numpy array
    audio_data = np.frombuffer(wave_file.readframes(-1), dtype=np.int16)

    # Split the audio data into 10 millisecond chunks
    chunk_size = int(0.01 * sample_rate)
    audio_chunks = [audio_data[i:i+chunk_size*num_channels] for i in range(0, len(audio_data), chunk_size*num_channels)]

    # Create a list to store the bits
    bits = []

    # Loop through each audio chunk
    for chunk in audio_chunks:

        # Apply a window function to the audio chunk
        windowed_chunk = chunk * np.hanning(len(chunk))

        # Perform the FFT on the windowed audio chunk
        fft_data = np.fft.rfft(windowed_chunk)

        # Get the dominant frequency
        freqs = np.fft.rfftfreq(len(chunk), d=1/sample_rate)
        dominant_freq = freqs[np.argmax(np.abs(fft_data))]

        # Determine the bit based on the dominant frequency
        if dominant_freq == 1200:
            bits.append(0)
        elif dominant_freq == 2400:
            bits.append(1)

    # Convert the bits into ASCII characters to get the flag
    binary_str = "".join([str(bit) for bit in bits])
    flag = "".join([chr(int(binary_str[i:i+8], 2)) for i in range(0, len(binary_str), 8)])
    print(binary_str)
    print(flag)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/misc/Dig your ears/solve/solve.py`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/Dig%20your%20ears/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
