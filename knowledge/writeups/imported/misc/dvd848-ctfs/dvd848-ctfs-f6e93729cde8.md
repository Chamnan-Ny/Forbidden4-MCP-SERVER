# 1837

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98B49D50D1AFF9E4`
> Repository: Dvd848/CTFs
> Original path: 2023_GoogleCTF_BQ/1837.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_GoogleCTF_BQ/1837.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2023 GoogleCTF BQ
**Difficulty:** 

## Description

Messages were delivered across telegraph lines using Morse code, an encoding that replaced letters and numbers with combinations of brief signals (dots) and long signals (dashes). Initially these signals were meant to be transcribed by the telegraph receiver and decoded later, but over time operators got used to understanding the clacks of a telegraph sounder and translating it. “American” Morse code, the original variant of the encoding developed by Samuel Morse, was eventually replaced in much of the world by “International” Morse code, which was generally simpler and shorter. Although American Morse code was still often used in the U.S for internal wired telegrams, the country switched to

## Concept

Messages were delivered across telegraph lines using Morse code, an encoding that replaced letters and numbers with combinations of brief signals (dots) and long signals (dashes). Initially these signals were meant to be transcribed by the telegraph receiver and decoded later, but over time operators got used to understanding the clacks of a telegraph sounder and translating it. “American” Morse code, the original variant of the encoding developed by Samuel Morse, was eventually replaced in much of the world by “International” Morse code, which was generally simpler and shorter. Although American Morse code was still often used in the U.S for internal wired telegrams, the country switched to

## Objective

Reproduce the documented solution for 1837 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0
- Challenge 0 (command 2)
- Challenge 1
- Challenge 1 (command 2)

## Tools

file, dcode

## Phases

### analysis: Challenge 0

Operator, could you decode this telegram for us into plain English? We recently got this telegram from across the ocean in the United States and transcribed what we heard from the telegraph sounder, but we don't know what it means. HINT: Some of these letters don't mean anything in the Morse code we use here in Europe. Could they be in some American style encoding? So if we take this and feed it to an International Morse Code Translator, we get: And if we take it to an American Morse Code Transl

Documented artifact:
..-. .-. --- --/-.   .   .--/-.-- --- .-. -.-/.. .   ..   -   .. ../..- ... .-/-   . ./.-.. --- -. -.. --- -./..-   -.   ..   -   .   -../-.- .. -. --. -.. --- --/. ..   .   ..-.   ..-   .   ...   -/- ---/.   .-..   -   . ..   .-   .. .   -/..-. .-.. .- --./{-   . ..   ....-   -.   ---   ....-   -   ⸺   ....-   -.   -   ..   .. .}/--- -./. .   . ..   -..   .   . ../--- ..-./...   .   -.   -..   .   . ../--. --- --- --. .-.. ./.. .   -   .-.

**Expected:** FROM NEW YORK IEITII USA TEE LONDON UNITED KINGDOM EIEFUEST TO ELTEIAIET FLAG TEI4NO4T4NTIIE ON EEEIDEEI OF SENDEEI GOOGLE IETR
...
# NEW # CITY # TO # UNITED # REQUEST # EXTRACT # TR4N54TL4NTIC # ORDER # SENDER # CTF

### analysis: Challenge 0 (command 2)

Operator, could you decode this telegram for us into plain English? We recently got this telegram from across the ocean in the United States and transcribed what we heard from the telegraph sounder, but we don't know what it means. HINT: Some of these letters don't mean anything in the Morse code we use here in Europe. Could they be in some American style encoding? So if we take this and feed it to an International Morse Code Translator, we get: And if we take it to an American Morse Code Transl

Documented artifact:
FROM NEW YORK CITY USA TO LONDON UNITED KINGDOM REQUEST TO EXTRACT <REDACTED_FLAG> ON ORDER OF SENDER GOOGLE CTF

**Expected:** FROM NEW YORK IEITII USA TEE LONDON UNITED KINGDOM EIEFUEST TO ELTEIAIET FLAG TEI4NO4T4NTIIE ON EEEIDEEI OF SENDEEI GOOGLE IETR
...
# NEW # CITY # TO # UNITED # REQUEST # EXTRACT # TR4N54TL4NTIC # ORDER # SENDER # CTF

### analysis: Challenge 1

Operator, can you decode this telegram for me? The commander sent it from across enemy lines with my next orders, but it doesn't seem to be using any code book I know of and certainly isn't using any commencement word. Maybe you can figure it out? HINT: Pemberton was a Confederate general who use the Vigenère cipher. Using the American Morse Code Translator, we get: The words are all mixed up. We can try to reorder them to something like: As the hint tells us, General Pemberton was an American g

Documented artifact:
. ..   .   -   . ..   ..   .   ...-   . / ..-   ...   . / .- / .. .   . .   -..   . / .--   . / --.   .   -.   .   . ..   .-   ⸺   ... / -   . ..   ..-   . / . ..   .   ...   - / ...-   .   . ..   ...   ..   . .   -. / ..   - / ....   .-   ...-   . / .-   --   .   . ..   ..   .. .   .-   -. / .-.   ⸺   .-   --. / . .   .-. / . .   .-. / .-   .....   .....   .   .-   . ..   ... / ..   -.   -   .   . ..   .. .   .   .....   -   .   -.. / -   .   ⸺   .   --.   . ..   .-   .....   .... / ...   . .   ⸺   -..   ..   .   . .. / .   -.   .   --   .. .. / -...   . / .. .   ..   .....   ....   .   . .. / -   . . / -...   .-   .. .   . .   -. / -   ....   . / -   . . / .....   .   --   -...   .   . ..   -   . .   -. / --   .   ...   ...   .-   --.   . /{ .   . .   .. ..   .-.   .....   ..   -.-.   .....   ..   .. ..   -...   --.   .. ..   -.   ...   ...-   ...   -..   . ..   .....   -   --   ..   .. ..   -...   -.-.   .-..   ...   .   .. . }/ .-   ⸺   ⸺   ..   .   ...

**Expected:** RETRIEVE USE A CODE WE GENERALS TRUE REST VERSION IT HAVE AMERICAN FLAG OF OF APPEARS INTERCEPTED TELEGRAPH SOLDIER ENEMY BE CIPHER TO BACON THE TO PEMBERTON MESSAGE EOYFPIJPIYBGYNSVSDRPTMIYBJXSEC ALLIES

### analysis: Challenge 1 (command 2)

Operator, can you decode this telegram for me? The commander sent it from across enemy lines with my next orders, but it doesn't seem to be using any code book I know of and certainly isn't using any commencement word. Maybe you can figure it out? HINT: Pemberton was a Confederate general who use the Vigenère cipher. Using the American Morse Code Translator, we get: The words are all mixed up. We can try to reorder them to something like: As the hint tells us, General Pemberton was an American g

Documented artifact:
SOLDIER, WE HAVE INTERCEPTED THE ENEMY TELEGRAPH.
REST OF MESSAGE APPEARS TO BE A CIPHER.
USE AMERICAN GENERALS PEMBERTON ALLIES CODE TO RETRIEVE TRUE VERSION OF IT.
BACON!
<REDACTED_FLAG>

**Expected:** RETRIEVE USE A CODE WE GENERALS TRUE REST VERSION IT HAVE AMERICAN FLAG OF OF APPEARS INTERCEPTED TELEGRAPH SOLDIER ENEMY BE CIPHER TO BACON THE TO PEMBERTON MESSAGE EOYFPIJPIYBGYNSVSDRPTMIYBJXSEC ALLIES

### analysis: Challenge 2

Operator, can you decode this radio telegram for us? Your predecessor managed to figure out the last two telegrams we intercepted and recorded, but unfortunately they didn't leave us an explanation of what these messages are encrypted with. We think these messages might all be using the same code and keys, though. HINT: We have evidence that suggests that these messages were all written down in 7 columns when they were being encrypted. Could this be useful somehow? An MP3 file was attached. It t

Documented artifact:
Telegram 1
----------
Ciphertext:
GXAGGAVXGXAVDXFXVAFDFVGXVXGXDDFGXGDFGXFXFXGFDFDFDXVFXFGXVAGGVXGGFXDDAAGDDVVXVGVVXAADVDFXGGDGGVVVDXXVDVAFAXFXGADFGFFADAXFVAFFXDFFGGADGXAFVGVXDGAXFVDDGXAGXAXXXDGDXAFFAFVFAGVGAGGGAGAADGDFGFXXXXGVXDXGFAXXFAXAGDGDXVXDXVFAFAGAXXXGVGFGVGFDADXXVAAXFDFAFAAXGDVVFFGGAVVXGXFGFAAGXAGGAX

Plaintext:
FROM GENERAL STAFF OFFICE 12 MARCH 1918 REPEATING OUR INSTRUCTIONS ON 07031918
ABOUT PLAN VWXYZ DO NOT MAKE USE OF TRENCH CODE 456 TO TALK WITH JUNIOR
QUARTERMASTER

Telegram 2
----------
Ciphertext:
GXAGGAVXGXAVDXFXVAFDFVGXVXGXDDFFGAADGGDGXAGGAXXFXGFDFDFDXVFXFGXVAGGVXGGFXDDAAVXAXFDGDXGDFGXFVVXAADVDFXGGDGGVVVDXXVDVAFAXFXGFXFAXGAVAGXAXXXAXFVAFFXDFFGGADGXAFVGVXDGAXFVDDGFXAFAFXVGFDADXDGDXAFFAFVFAGVGAGGGAGAADGDFGFXXXDGGAGGXGDVVXVGFAXXFAXAGDGDXVXDXVFAFAGAXXXGVGFGXGFDAGVAGVXDXGXVAAXFDFAFAAXGDVVFFGGAVVXGXFGFAGVAFFXAADFGFFAD

Plaintext:
FROM GENERAL STAFF OFFICE 12 MARCH 1918 REPEATING OUR INSTRUCTIONS ON 07031918
ABOUT PLAN VWXYZ DO NOT MAKE USE OF TRENCH

**Expected:** G X A G G A D X G G F X X X F G D D G X A G F X F A V G F X D V A V A G F G X F X G F D F D F G V G F X G F X A V X V G X V A D X G V G X X X V G A V D X V V X A A D V D F X D D F V G X X D G X G G G F A X F X D D G D G D X G D A A X F V A F F X D F F G F A G X G X G G D F F X V A V X F G F X G X A V D G X D G D X A F F A F V V D D A X X V X V F V X D X D G X G V D X F F F G A V A F F A X X F A X A G D X F X D X V X F X G A D X V V G V X X F X G D G A A F A V X V A A X F F F A D D A A V D D A A X F F D D G D G V D D A G A F A F F D V
...
FROM GENERAL STAFF OFFICE KY MARCH KQKJ TRENCH CODE YXV IS NOW COMPROMISED DO NOT USE IN FURTHER COMMUNICATIONS NEW TRENCH CODE SHOULD BE FOUND AT FLAG PYNCHAHZLE
...
FROM GENERAL STAFF OFFICE 14 MARCH 1918 TRENCH CODE 456 IS NOW COMPROMISED DO NOT USE IN FURTHER COMMUNICATIONS 
NEW TRENCH CODE SHOULD BE FOUND AT FLAG P4NCHAH0LE

### analysis: Challenge 2 (command 2)

Operator, can you decode this radio telegram for us? Your predecessor managed to figure out the last two telegrams we intercepted and recorded, but unfortunately they didn't leave us an explanation of what these messages are encrypted with. We think these messages might all be using the same code and keys, though. HINT: We have evidence that suggests that these messages were all written down in 7 columns when they were being encrypted. Could this be useful somehow? An MP3 file was attached. It t

Documented artifact:
Ranking: 1
Score: 118076
Ic1: 5.09
Ic2: 0.49
TransKey: DFEBAGC
Plaintext: CLX3DR2RLA89VACCXCCGNROI3ALNJOSOKVLR2NJNXBRI4MG92X7NX3PLX3G9RBBX2XVU9RG2CULVJRLNX33U2GNAVGX292R7VLR2NJNXBR9JXU8BTRCXU2BAVC8ADPI2NJAJY8R

Rank: 1
Value: -13.45388 
Attack: H
Key: NMXWLSADFGIYHJRVCKPEQBUTOZ
Text: FROMGENERALSTAFFOFFICEKYMARCHKQKJTRENCHCODEYXVISNOWCOMPROMISEDDONOTUSEINFURTHERCOMMUNICATIONSNEWTRENCHCODESHOULDBEFOUNDATFLAGPYNCHAHZLE

**Expected:** G X A G G A D X G G F X X X F G D D G X A G F X F A V G F X D V A V A G F G X F X G F D F D F G V G F X G F X A V X V G X V A D X G V G X X X V G A V D X V V X A A D V D F X D D F V G X X D G X G G G F A X F X D D G D G D X G D A A X F V A F F X D F F G F A G X G X G G D F F X V A V X F G F X G X A V D G X D G D X A F F A F V V D D A X X V X V F V X D X D G X G V D X F F F G A V A F F A X X F A X A G D X F X D X V X F X G A D X V V G V X X F X G D G A A F A V X V A A X F F F A D D A A V D D A A X F F D D G D G V D D A G A F A F F D V
...
FROM GENERAL STAFF OFFICE KY MARCH KQKJ TRENCH CODE YXV IS NOW COMPROMISED DO NOT USE IN FURTHER COMMUNICATIONS NEW TRENCH CODE SHOULD BE FOUND AT FLAG PYNCHAHZLE
...
FROM GENERAL STAFF OFFICE 14 MARCH 1918 TRENCH CODE 456 IS NOW COMPROMISED DO NOT USE IN FURTHER COMMUNICATIONS 
NEW TRENCH CODE SHOULD BE FOUND AT FLAG P4NCHAH0LE

## Source

- Repository: `Dvd848/CTFs`
- Path: `2023_GoogleCTF_BQ/1837.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_GoogleCTF_BQ/1837.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
