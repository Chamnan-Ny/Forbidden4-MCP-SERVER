# my eyes burn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D5636CA63F8ACA2`
> Repository: hax1ng/SunshineCTF-2026
> Original path: forensics/my-eyes-burn/README.md
> Source: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/forensics/my-eyes-burn/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

anon hasn't been outside in years, so he put the sun in his keyboard. find the flag he types to bring it out. The only attachment is boardwriter.klc.

## Concept

Reproduce the documented solution for my eyes burn and recover the flag.

## Objective

Reproduce the documented solution for my eyes burn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Initial analysis
- Solving process
- Solving process (command 2)
- Flag

## Tools

python, file

## Phases

### analysis: Initial analysis

file isn't much help on a .klc, but the extension is the giveaway: it's a Microsoft Keyboard Layout Creator (MSKLC) source file. These are UTF-16LE text, so the first move is just to read it: The LAYOUT section is an ordinary US keyboard with one odd entry: That trailing @ marks the backtick key ( , U+0060) as a dead key — a key that doesn't emit a character on its own but modifies the next key you press (think of typing an accent before a vowel). Below the layout are 17 DEADKEY tables. Each one

```bash
iconv -f utf-16 -t utf-8 boardwriter.klc | less
```

**Expected:** 29	OEM_3	0	0060@

### analysis: Solving process

Rather than trace 17 tables by hand, solve.py parses every DEADKEY block into a state -> (input_char, next_state) dictionary and walks it starting from 0060 (the backtick), collecting each input character until a mapping produces a real character instead of another dead key: Running it walks the whole chain — all 17 tables are consumed, with no branches or decoys:

```python
import re
t = open('boardwriter.klc', 'rb').read().decode('utf-16')
dk = {}
for m in re.finditer(r'DEADKEY\t(\w+)\r?\n(\w+)\t(\w+@?)', t):
    dk[m.group(1)] = (m.group(2), m.group(3))

state, out = '0060', ''
while state in dk:
    k, r = dk[state]
    out += chr(int(k, 16))
    if not r.endswith('@'):          # reached a terminal character
        print('final char:', chr(int(r, 16)))
        break
    state = r[:-1]                   # strip the '@' to get the next state
print(out)
```

### analysis: Solving process (command 2)

Rather than trace 17 tables by hand, solve.py parses every DEADKEY block into a state -> (input_char, next_state) dictionary and walks it starting from 0060 (the backtick), collecting each input character until a mapping produces a real character instead of another dead key: Running it walks the whole chain — all 17 tables are consumed, with no branches or decoys:

Documented artifact:
dead 0060 + 's' -> 02d0@
dead 02d0 + 'u' -> 02ed@
...
dead 02e1 + 'n' -> 02b0@
dead 02b0 + '}' -> 2600
final char: ☀

### flag_recovery: Flag

Typing and then  on this layout really does end by emitting a ☀ — "bringing out the sun."

Documented artifact:

## Lessons Learned

- Know your file formats. .klc → MSKLC keyboard layout, UTF-16LE text. Recognising
- Dead keys chain. A layout full of single-entry dead-key tables is a state machine, and
- Read the flavour text literally — "put the sun in his keyboard" and "bring it out"

## Source

- Repository: `hax1ng/SunshineCTF-2026`
- Path: `forensics/my-eyes-burn/README.md`
- Commit: `f0ff67fee71c2224b2bd50ceef0e3c3a62e20620`
- URL: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/forensics/my-eyes-burn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
