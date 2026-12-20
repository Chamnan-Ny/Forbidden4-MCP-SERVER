# 1 wanna b3 a r0ck5tar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-59333187CF3CAF54`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/General_Skills/1_wanna_b3_a_r0ck5tar.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/1_wanna_b3_a_r0ck5tar.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/82

## Concept

Challenge link: https://learn.cylabacademy.org/library/82

## Objective

Reproduce the documented solution for 1 wanna b3 a r0ck5tar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/82

**Expected:** Level: Medium
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ALEX BUSHKIN

Description:
The Rockstar language has changed since this problem was released! 
Use this Wayback Machine URL to use an older version of Rockstar, here.

Hints:
(None)

### exploitation: Solution

This challenge is a continuation of the mus1c challenge. Let's start by checking the contents of the lyrics.txt file. If we try to run the program in the online emulator we get a popup window expecting input. Entering something like test doesn't produce any output at all. Time to study the language documentation to learn more. Going through the script line by line gave me the following understanding of what happens Then I removed unused code and cleaned up the script to a minimal version that lo

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/1_wanna_b3_a_r0ck5tar]
└─$ cat lyrics.txt
Rocknroll is right
Silence is wrong
A guitar is a six-string
Tommy's been down
Music is a billboard-burning razzmatazz!
Listen to the music
If the music is a guitar
Say "Keep on rocking!"
Listen to the rhythm
If the rhythm without Music is nothing
Tommy is rockin guitar
Shout Tommy!
Music is amazing sensation
Jamming is awesome presence
Scream Music!
Scream Jamming!
Tommy is playing rock
Scream Tommy!
They are dazzled audiences
Shout it!
Rock is electric heaven
Scream it!
Tommy is jukebox god
Say it!
Break it down
Shout "Bring on the rock!"
Else Whisper "That ain't it, Chief"
Break it down
```

**Expected:** Rocknroll is right                                      # Unnecessary,  variable not used later on    
Silence is wrong                                        # Unnecessary,  variable not used later on  
A guitar is a six-string                                # A guitar = 19 (unnecessary, never outputed)
Tommy's been down                                       # Tommy = 44 (unnecessary, never outputed)
Music is a billboard-burning razzmatazz!                # Music = ??? (unnecessary, never outputed)
Listen to the music                                     # Input to music variable (unnecessary)          
If the music is a guitar                                # Comparison (unnecessary)
Say "Keep on rocking!"                                  # Print "Keep on rocking!" (unnecessary)
Listen to the rhythm                                    # Input to rhythm variable (unnecessary)
If the rhythm without Music is nothing                  # Comparison (unnecessary)
Tommy is rockin guitar       
...
Tommy is rockin guitar
Shout Tommy
Music is amazing sensation
Jamming is awesome presence
Scream Music
Scream Jamming
Tommy is playing rock
Scream Tommy
Cajac is dazzled audiences
Shout Cajac 
Ro

### exploitation: Solution (command 2)

This challenge is a continuation of the mus1c challenge. Let's start by checking the contents of the lyrics.txt file. If we try to run the program in the online emulator we get a popup window expecting input. Entering something like test doesn't produce any output at all. Time to study the language documentation to learn more. Going through the script line by line gave me the following understanding of what happens Then I removed unused code and cleaned up the script to a minimal version that lo

```python
#!/usr/bin/python

ascii = [66, 79, 78, 74, 79, 86, 73]

print(f"<REDACTED_FLAG>''.join(map(chr, ascii))}}}")
```

**Expected:** Rocknroll is right                                      # Unnecessary,  variable not used later on    
Silence is wrong                                        # Unnecessary,  variable not used later on  
A guitar is a six-string                                # A guitar = 19 (unnecessary, never outputed)
Tommy's been down                                       # Tommy = 44 (unnecessary, never outputed)
Music is a billboard-burning razzmatazz!                # Music = ??? (unnecessary, never outputed)
Listen to the music                                     # Input to music variable (unnecessary)          
If the music is a guitar                                # Comparison (unnecessary)
Say "Keep on rocking!"                                  # Print "Keep on rocking!" (unnecessary)
Listen to the rhythm                                    # Input to rhythm variable (unnecessary)
If the rhythm without Music is nothing                  # Comparison (unnecessary)
Tommy is rockin guitar       
...
Tommy is rockin guitar
Shout Tommy
Music is amazing sensation
Jamming is awesome presence
Scream Music
Scream Jamming
Tommy is playing rock
Scream Tommy
Cajac is dazzled audiences
Shout Cajac 
Ro

### exploitation: Solution (command 3)

This challenge is a continuation of the mus1c challenge. Let's start by checking the contents of the lyrics.txt file. If we try to run the program in the online emulator we get a popup window expecting input. Entering something like test doesn't produce any output at all. Time to study the language documentation to learn more. Going through the script line by line gave me the following understanding of what happens Then I removed unused code and cleaned up the script to a minimal version that lo

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/1_wanna_b3_a_r0ck5tar]
└─$ ./decode.py
<REDACTED_FLAG>
```

**Expected:** Rocknroll is right                                      # Unnecessary,  variable not used later on    
Silence is wrong                                        # Unnecessary,  variable not used later on  
A guitar is a six-string                                # A guitar = 19 (unnecessary, never outputed)
Tommy's been down                                       # Tommy = 44 (unnecessary, never outputed)
Music is a billboard-burning razzmatazz!                # Music = ??? (unnecessary, never outputed)
Listen to the music                                     # Input to music variable (unnecessary)          
If the music is a guitar                                # Comparison (unnecessary)
Say "Keep on rocking!"                                  # Print "Keep on rocking!" (unnecessary)
Listen to the rhythm                                    # Input to rhythm variable (unnecessary)
If the rhythm without Music is nothing                  # Comparison (unnecessary)
Tommy is rockin guitar       
...
Tommy is rockin guitar
Shout Tommy
Music is amazing sensation
Jamming is awesome presence
Scream Music
Scream Jamming
Tommy is playing rock
Scream Tommy
Cajac is dazzled audiences
Shout Cajac 
Ro

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/General_Skills/1_wanna_b3_a_r0ck5tar.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/1_wanna_b3_a_r0ck5tar.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
