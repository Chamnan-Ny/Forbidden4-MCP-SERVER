# Look at the Time!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E7F34B5271D5FAC`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: misc/misc-look-at-the-time/writeup/writeup.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/misc/misc-look-at-the-time/writeup/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

You are given an audio file called summer.m4a. The task is to determine the date and time of the recording based on the content of the audio. The audio was recorded in a car from the radio. It plays music that is a periodic interlude for Rai Radio 1, the top Italian public radio channel. The music is a jingle that plays every hour, and it is followed by a time signal that tells the current time in a coded format. For international players who may not be familiar with this, it was sufficient to realize that what was playing was a time signal and hear the words "Rai Radio 1", which can be heard at the start of the clip. By simply searching things like "Rai Time Signal" on Google, it is possible to find a variety of links detailing the structure of the time signal and how to decode it. Other examples of such transmission can be found on YouTube, such as this one:

## Concept

You are given an audio file called summer.m4a. The task is to determine the date and time of the recording based on the content of the audio. The audio was recorded in a car from the radio. It plays music that is a periodic interlude for Rai Radio 1, the top Italian public radio channel. The music is a jingle that plays every hour, and it is followed by a time signal that tells the current time in a coded format. For international players who may not be familiar with this, it was sufficient to realize that what was playing was a time signal and hear the words "Rai Radio 1", which can be heard at the start of the clip. By simply searching things like "Rai Time Signal" on Google, it is possible to find a variety of links detailing the structure of the time signal and how to decode it. Other examples of such transmission can be found on YouTube, such as this one:

## Objective

Reproduce the documented solution for Look at the Time! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Time Signal Structure
- Time Signal Structure (command 2)

## Tools

python, file

## Phases

### analysis: Time Signal Structure

The following is a diagram that I remastered and translated to English from the original source. If the signal was clean, it would be straightforward to decode the content. However, the audio has been recorded on the road and there are even sounds of the car's turning signals. Luckily, we know the information in the time signal frames is encoded with Frequency Shift Keying (FSK). That is, the signal is modulated by two different frequencies, one for the "0" bit and one for the "1" bit. 0 corresp

```py
plt.figure(figsize=(6,4))
plt.semilogx(w, 20*np.log10(np.abs(h)))
plt.title(f'{filter_order}-pole band-pass {f1-bw/2:.0f}–{f1+bw/2:.0f} Hz')
plt.xlabel('Frequency (Hz)'); plt.ylabel('Magnitude (dB)')
plt.grid(True, which='both', ls=':')
plt.tight_layout()
plt.show()

# ------------------------------------------------------------------
# time-domain plot (first few seconds)
# ------------------------------------------------------------------
time = np.arange(len(signal)) / fs

fig, axs = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

axs[0].plot(time[:samples_to_show], signal[:samples_to_show],
            color='0.6', lw=0.7, label='Original')
axs[0].plot(time[:samples_to_show], filtered1[:samples_to_show],
            label=f'Filtered {f1-bw/2:.0f}-{f1+bw/2:.0f} Hz')
axs[0].set_ylabel('Amplitude')
axs[0].set_title('Band-pass around {:.0f} Hz'.format(f1))
axs[0].legend()

axs[1].plot(time[:samples_to_show], signal[:samples_to_show],
            color='0.6', lw=0.7, label='Original')
axs[1].plot(time[:samples_to_show], filtered2[:samples_to_show],
            label=f'Filtered {f2-bw/2:.0f}-{f2+bw/2:.0f} Hz')
axs[1].set_ylabel('Amplitude')
axs[1].set_xlabel('Time (s)')
axs[1].set_title('Band-pass around {:.0f} Hz'.format(f2))
axs[1].legend()

plt.tight_layout()
plt.show()
```

**Expected:** import numpy as np
import matplotlib.pyplot as plt
import wave
from scipy.signal import butter, sosfiltfilt, sosfreqz

# ------------------------------------------------------------------
# 1. parameters you may want to tweak
# ------------------------------------------------------------------
wav_path   = "./signal.wav"      # path to your file
f1, f2     = 2000, 2500          # centre frequencies (Hz)
bw         = 200                 # full bandwidth (Hz)  ⇢  ±bw/2 either side
filter_order = 8                 # 8-pole Butterworth
samples_to_show = 44100 * 5      # 5 s of waveform in the plot
# ------------------------------------------------------------------

def bandpass(signal, centre, bw, fs, order=8):
    """
    Zero-phase Butterworth band-pass using second-order sections.
    centre : centre frequency in Hz
    bw     : full bandwidth in Hz   (pass-band = centre ± bw/2)
    """
    low  = centre - bw/2
    high = centre + bw/2
    sos  = butter(order, [low, high], btype='bandp

### analysis: Time Signal Structure (command 2)

The following is a diagram that I remastered and translated to English from the original source. If the signal was clean, it would be straightforward to decode the content. However, the audio has been recorded on the road and there are even sounds of the car's turning signals. Luckily, we know the information in the time signal frames is encoded with Frequency Shift Keying (FSK). That is, the signal is modulated by two different frequencies, one for the "0" bit and one for the "1" bit. 0 corresp

```py
# Show the first 2 seconds of both filtered signals together
samples_to_show = 44100 * 2  # 2 seconds
grid_interval_ms = 30  # 30ms grid lines
grid_interval_samples = int(grid_interval_ms / 1000 * fs)
grid_start_ms = 10  # Start position of first grid line (in ms)

plt.figure(figsize=(14, 6))
time = np.arange(samples_to_show) / fs  # time in seconds for x-axis

# Plot both filtered signals
plt.plot(time, filtered1[:samples_to_show], 
         color='blue', lw=1.2, alpha=0.8, 
         label=f'Band-pass {f1-bw/2:.0f}-{f1+bw/2:.0f} Hz')
plt.plot(time, filtered2[:samples_to_show], 
         color='green', lw=1.2, alpha=0.8, 
         label=f'Band-pass {f2-bw/2:.0f}-{f2+bw/2:.0f} Hz')

# Add vertical grid lines every 30ms, starting from grid_start_ms
grid_positions = np.arange(grid_start_ms/1000, time[-1], grid_interval_ms/1000)
for pos in grid_positions:
    plt.axvline(x=pos, color='red', linestyle=':', alpha=0.5, linewidth=0.8)

# Add labels and legend
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.title('Comparison of Band-pass Filtered Signals (2 seconds)')
plt.legend(loc='upper right')
plt.grid(True, which='major', axis='y', alpha=0.3)
plt.tight_layout()
plt.show()
```

**Expected:** import numpy as np
import matplotlib.pyplot as plt
import wave
from scipy.signal import butter, sosfiltfilt, sosfreqz

# ------------------------------------------------------------------
# 1. parameters you may want to tweak
# ------------------------------------------------------------------
wav_path   = "./signal.wav"      # path to your file
f1, f2     = 2000, 2500          # centre frequencies (Hz)
bw         = 200                 # full bandwidth (Hz)  ⇢  ±bw/2 either side
filter_order = 8                 # 8-pole Butterworth
samples_to_show = 44100 * 5      # 5 s of waveform in the plot
# ------------------------------------------------------------------

def bandpass(signal, centre, bw, fs, order=8):
    """
    Zero-phase Butterworth band-pass using second-order sections.
    centre : centre frequency in Hz
    bw     : full bandwidth in Hz   (pass-band = centre ± bw/2)
    """
    low  = centre - bw/2
    high = centre + bw/2
    sos  = butter(order, [low, high], btype='bandp

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `misc/misc-look-at-the-time/writeup/writeup.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/misc/misc-look-at-the-time/writeup/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
