# Programming

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B0EE1EC970F3377`
> Repository: Adamkadaban/CTFs
> Original path: 1.CTFs/BrixelCTF/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/BrixelCTF/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 1.CTFs
**Difficulty:** 

## Description

Upload the image to stegsolve Browse the bitplanes until you see the images have been changed They are 42,88,25,48 Thus sum of those is 203, which is the flag

## Concept

Upload the image to stegsolve Browse the bitplanes until you see the images have been changed They are 42,88,25,48 Thus sum of those is 203, which is the flag

## Objective

Reproduce the documented solution for Programming and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Goodbye old friend
- s̸͖̾̀͊͠h̸̜̒ï̷̧̲͙̭̤͛͒̋t̷̢̲͚͖̑͜

## Tools

dirb, curl, python, strings, file, exiftool, steghide, foremost, hashcat, dcode, jadx

## Phases

### analysis: Goodbye old friend

I found a flash disassembler on apt called flasm I ran flasm -d goodbye.swf, which showed me the movie:

```text
movie 'goodbye.swf' compressed // flash 8, total frames: 115, frame rate: 12 fps, 400x300 px

  defineMovieClip 3 // total frames: 1
  end // of defineMovieClip 3
  
  initMovieClip 3
    constants 'Goodbye flash old friend, you gave me loads of entertainment. The flag is <REDACTED_FLAG>'  
    push 'Goodbye flash old friend, you gave me loads of entertainment. The flag is <REDACTED_FLAG>'
    trace
  end // of initMovieClip 3

  defineMovieClip 6 // total frames: 26
  end // of defineMovieClip 6
end
```

### analysis: s̸͖̾̀͊͠h̸̜̒ï̷̧̲͙̭̤͛͒̋t̷̢̲͚͖̑͜

"64 parsecs from his base and the "=" at the end of the message tipped me off that this is base64 Here's my code: Here's the oneliner ;) python -c 'import base64; print("".join([chr(int(i,2)) for i in base64.b64decode("MDExMTAxMDAgMDExMDEwMDAgMDExMDAxMDEgMDAxMDAwMDAgMDExMDAxMTAgMDExMDExMDAgMDExMDAwMDEgMDExMDAxMTEgMDAxMDAwMDAgMDExMDEwMDEgMDExMTAwMTEgMDAxMDAwMDAgMDExMDAwMTAgMDExMTAwMTAgMDExMDEwMDEgMDExMTEwMDAgMDExMDAxMDEgMDExMDExMDAgMDEwMDAwMTEgMDEwMTAxMDAgMDEwMDAxMTAgMDExMTEwMTEgMDExMTAwMTAgMDExM

```python3
import base64

initString = "MDExMTAxMDAgMDExMDEwMDAgMDExMDAxMDEgMDAxMDAwMDAgMDExMDAxMTAgMDExMDExMDAgMDExMDAwMDEgMDExMDAxMTEgMDAxMDAwMDAgMDExMDEwMDEgMDExMTAwMTEgMDAxMDAwMDAgMDExMDAwMTAgMDExMTAwMTAgMDExMDEwMDEgMDExMTEwMDAgMDExMDAxMDEgMDExMDExMDAgMDEwMDAwMTEgMDEwMTAxMDAgMDEwMDAxMTAgMDExMTEwMTEgMDExMTAwMTAgMDExMDExMTEgMDExMDAwMTAgMDExMDExMTEgMDExMDAwMTEgMDExMDExMTEgMDExMTAwMDAgMDExMTExMDE="

unbased = base64.b64decode(initString) # this gives us a bunch of binary strings

nums = [int(i,2) for i in unbased.split()] # We can convert from int to digit

chrs = [chr(i) for i in nums] # We can convert those digits to ascii characters

flag = "".join(chrs) # join the characters

print(flag)
```

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `1.CTFs/BrixelCTF/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/BrixelCTF/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
