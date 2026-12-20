# CTF Reverse - Competition-Specific Patterns (Part 3) - Morse Code from Keyboard LEDs via ioctl (PlaidCTF 2013)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1BD0AC3379B575E4`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#morse-code-from-keyboard-leds-via-ioctl-plaidctf-2013
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Binary uses ioctl(fd, KDSETLED, value) to blink keyboard LEDs (Num/Caps/Scroll Lock). Timing patterns encode Morse code.

## Concept

Apply the documented Morse Code from Keyboard LEDs via ioctl (PlaidCTF 2013) technique when a challenge shows the same pattern.

## Objective

Apply the documented Morse Code from Keyboard LEDs via ioctl (PlaidCTF 2013) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Binary uses ioctl(fd, KDSETLED, value) to blink keyboard LEDs (Num/Caps/Scroll Lock). Timing patterns encode Morse code.
- Morse Code from Keyboard LEDs via ioctl (PlaidCTF 2013)

## Tools

python, strace

## Phases

### analysis: Recognize Morse Code from Keyboard LEDs via ioctl (PlaidCTF 2013)

Binary uses ioctl(fd, KDSETLED, value) to blink keyboard LEDs (Num/Caps/Scroll Lock). Timing patterns encode Morse code.

### exploitation: Morse Code from Keyboard LEDs via ioctl (PlaidCTF 2013)

Apply the documented morse code from keyboard leds via ioctl (plaidctf 2013) technique with challenge-specific parameters and inspect the result.

```bash
# Step 1: Bypass ptrace anti-debug
# Patch ptrace call at offset with NOP (0x90)
python3 -c "
data = open('binary','rb').read()
data = data[:0x72b] + b'\x90'*5 + data[0x730:]  # NOP the ptrace call
open('patched','wb').write(data)
"

# Step 2: Run under strace, capture ioctl calls
strace -e ioctl ./patched 2>&1 | grep KDSETLED > leds.txt

# Step 3: Decode timing patterns
# Short blink (250ms) = dit (.), long blink (750ms) = dah (-)
# Inter-character pause = 3x, inter-word pause = 7x
```

### analysis: Morse Code from Keyboard LEDs via ioctl (PlaidCTF 2013) (implementation 2)

Apply the documented morse code from keyboard leds via ioctl (plaidctf 2013) technique with challenge-specific parameters and inspect the result.

```python
# Parse strace output to extract Morse
import re
morse_map = {'.-':'A', '-...':'B', '-.-.':'C', '-..':'D', '.':'E',
             '..-.':'F', '--.':'G', '....':'H', '..':'I', '.---':'J',
             '-.-':'K', '.-..':'L', '--':'M', '-.':'N', '---':'O',
             '.--.':'P', '--.-':'Q', '.-.':'R', '...':'S', '-':'T',
             '..-':'U', '...-':'V', '.--':'W', '-..-':'X', '-.--':'Y',
             '--..':'Z', '-----':'0', '.----':'1'}
# Map LED on-durations to dots/dashes, group by pauses
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#morse-code-from-keyboard-leds-via-ioctl-plaidctf-2013

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
