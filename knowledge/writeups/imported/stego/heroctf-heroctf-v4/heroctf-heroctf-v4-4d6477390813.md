# ItAlsoExistsOnAudioFIles

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-658A1D0B4643F952`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Steganography/ItAlsoExistsOnAudioFiles/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Steganography/ItAlsoExistsOnAudioFiles/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

Did you know that wave files are composed of frames?? It opens the field of possibilities! Format : Hero{} Author : Thib

## Concept

Did you know that wave files are composed of frames?? It opens the field of possibilities! Format : Hero{} Author : Thib

## Objective

Reproduce the documented solution for ItAlsoExistsOnAudioFIles and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Tools

python, file

## Phases

### analysis: Write up

Looking at the title, one can guess that a steganography method normally used for images must be used. Moreover the statement of the challenge speaks to us about frames. We can easily make the link between the pixels of an image and the frames of a .wav file! So let's use our dear LSB. 1. By doing some research, we realize that wave files can be decomposed into "frames" which can be decomposed into a sequence of bits. So we can modify the LSB of each frame to hide an image! 2. Python has a perfe

```python
def decodeLSBInWave(song):

    print("Decoding...")

    song = wave.open(song, mode='rb')
    #print("Reading file: "+song.getparams()[0])

    # Convert audio to byte array
    frame_bytes = bytearray(list(song.readframes(song.getnframes())))

    # Extract the LSB of each byte
    extracted = [frame_bytes[i] & 1 for i in range(len(frame_bytes))]
    #print("Extracted bits: "+str(extracted))

    # Convert byte array back to string
    string = "".join(chr(int("".join(map(str,extracted[i:i+8])),2)) for i in range(0,len(extracted),8))
    
    # Cut off at the filler characters
    decoded = string.split("###")[0]

    # Print the extracted text
    print("Sucessfully decoded: "+decoded)
    song.close()
```

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Steganography/ItAlsoExistsOnAudioFiles/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Steganography/ItAlsoExistsOnAudioFiles/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
