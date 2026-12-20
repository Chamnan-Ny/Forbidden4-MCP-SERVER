# HITCON CTF 2014: maze

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77D1F80ADA6A4D92`
> Repository: ctfs/write-ups-2014
> Original path: hitcon-ctf-2014/maze/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/maze/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hitcon CTF 2014
**Difficulty:** 

## Description

Once the game has finished loading, it prints: The o character in the center marks your current location. @ are walls, and . are ‘walkable’ areas. You can move around using the arrow keys. After mapping the (huge) area completely, it turns out the maze represents a QR code: Decoding this results in an ASCII art version of the flag: The flag is <REDACTED_FLAG>.

## Concept

Once the game has finished loading, it prints: The o character in the center marks your current location. @ are walls, and . are ‘walkable’ areas. You can move around using the arrow keys. After mapping the (huge) area completely, it turns out the maze represents a QR code: Decoding this results in an ASCII art version of the flag: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for HITCON CTF 2014: maze and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Phases

### analysis: Write-up

Once the game has finished loading, it prints: The o character in the center marks your current location. @ are walls, and . are ‘walkable’ areas. You can move around using the arrow keys. After mapping the (huge) area completely, it turns out the maze represents a QR code: Decoding this results in an ASCII art version of the flag: The flag is <REDACTED_FLAG>.

```bash
telnet {target_ip} 8473
Trying {target_ip}...
Connected to 210-71-253-213.hinet-ip.hinet.net.
Escape character is '^]'.

You have 10 minutes to capture the flag :)
Loading...
```

### analysis: Write-up (command 2)

Once the game has finished loading, it prints: The o character in the center marks your current location. @ are walls, and . are ‘walkable’ areas. You can move around using the arrow keys. After mapping the (huge) area completely, it turns out the maze represents a QR code: Decoding this results in an ASCII art version of the flag: The flag is <REDACTED_FLAG>.

Documented artifact:
.@..@....
@..@..@..
@....@@.@
@@...@@@@
@..@o....
.@@...@.@
..@.@..@.
@.....@@@
..@@.@.@@

### analysis: Write-up (command 3)

Once the game has finished loading, it prints: The o character in the center marks your current location. @ are walls, and . are ‘walkable’ areas. You can move around using the arrow keys. After mapping the (huge) area completely, it turns out the maze represents a QR code: Decoding this results in an ASCII art version of the flag: The flag is <REDACTED_FLAG>.

Documented artifact:
.  . , ,---.  ,-.  ,-.  .  . ,-  ,-.   ,-.  .   ,  ,.  ,---, ,--.   ,  ,-.     ,-.  ,-.   ,-.  ,    . -.
|  | |   |   /    /   \ |\ | \  /   \  |  ) |\ /| /  \    /  |      | (   `   /    /   \ /   \ |    |  /
|--| |   |   |    |   | | \| 
|  | |   |   \    \   / |  | /  \   X  |  \ |   | |  |  /    |      | .   )   \    \   / \   / |       \
'  ' '   '    `-'  `-'  '  ' `-  `-' ` '  ' '   ' '  ' '---' `--'   '  `-'     `-'  `-'   `-'  `--' o -'

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hitcon-ctf-2014/maze/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/maze/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
