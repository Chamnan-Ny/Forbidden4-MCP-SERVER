# md5(coll)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E34A65ACE27F8AA2`
> Repository: Dvd848/CTFs
> Original path: 2022_IntentCTF/md5(coll).md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_IntentCTF/md5(coll).md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2022 IntentCTF
**Difficulty:** 

## Description

A picture is worth a thousand words, and a flag too.

## Concept

A picture is worth a thousand words, and a flag too.

## Objective

Reproduce the documented solution for md5(coll) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

curl, python

## Phases

### exploitation: Solution

This was a cool challenge related to MD5 collisions. The attached script specifies exactly what we need to do in order to get the flag - provide a GIF that: Displays the string "INTENT, give me the flag" in the image itself Contains the string "INTENT, give me the flag" in its binary (lowercase allowed) Displays its own MD5 hash Wait, what? DISPLAYS ITS OWN MD5 HASH? Well, thankfully someone has already provided a PoC for a GIF displaying its own hash. The very interesting writeup can be found h

```python
print('Bruteforcing final md5...')
        generated_gif_copy = generated_gif[:]
        res = []
        generated_gifs = []

        for garbage in range(1  5000:
                break
                
        else:
            raise ValueError('Did not find a GIF matching the md5 mask')
            
        for generated_gif in generated_gifs:
            # replace colls to show md5
            print('Target md5:', md5(generated_gif).hexdigest())
            for char_pos, char in enumerate(md5(generated_gif).hexdigest()):
                if self.md5_mask[char_pos] != ' ':
                    continue
                coll_pos, coll = alternatives[char_pos, int(char, 16)]
                generated_gif = (
                    generated_gif[:coll_pos] + coll +
                    generated_gif[coll_pos + len(coll):]
                )
            print('Final md5: ', md5(generated_gif).hexdigest())
            res.append(generated_gif)
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/intent/md5(coll)]
└─$ curl 'https://intent-md5coll.chals.io/?imgurl=https%3A%2F%2Fraw.githubusercontent.com%2FDvd848%2FCTFs%2Fmaster%2F2022_IntentCTF%2Fimages%2Fhashquine.gif' -s | grep INTENT -B 1 -A 2
                        Run result:
                        [-] Got 185149 bytes for image type 'GIF' with MD5 hash: 1b03dd29be235e4df115476bc3c76f01OK take it!: <REDACTED_FLAG>
                        
                        OCR SAYS: INTENT, give me the flag
1b03dd29be235e4df115476bc3c76f01

## Source

- Repository: `Dvd848/CTFs`
- Path: `2022_IntentCTF/md5(coll).md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_IntentCTF/md5(coll).md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
