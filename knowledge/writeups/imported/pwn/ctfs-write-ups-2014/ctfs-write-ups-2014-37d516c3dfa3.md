# Ghost in the Shellcode 2014: Ad Subtract

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3C76A287DFEF9EC`
> Repository: ctfs/write-ups-2014
> Original path: ghost-in-the-shellcode-2014/ad-subtract/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2014/ad-subtract/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Ghost In The Shellcode 2014
**Difficulty:** 

## Description

The challenge (as explained by an in-game NPC) was to get rid of the ad diplayed in the Game Menu. Traffic sniffing showed that after starting the game, a request was made to the domain dontpanicsoftware.com which delivered the ad images. Let’s route such requests to localhost, so we can serve a transparent PNG image instead: After restarting the game, the ads are now transparent/invisible. This reveals the underlying text: AdBlockedHaveASillyMooseAnyway.

## Concept

The challenge (as explained by an in-game NPC) was to get rid of the ad diplayed in the Game Menu. Traffic sniffing showed that after starting the game, a request was made to the domain dontpanicsoftware.com which delivered the ad images. Let’s route such requests to localhost, so we can serve a transparent PNG image instead: After restarting the game, the ads are now transparent/invisible. This reveals the underlying text: AdBlockedHaveASillyMooseAnyway.

## Objective

Reproduce the documented solution for Ghost in the Shellcode 2014: Ad Subtract and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

The challenge (as explained by an in-game NPC) was to get rid of the ad diplayed in the Game Menu. Traffic sniffing showed that after starting the game, a request was made to the domain dontpanicsoftware.com which delivered the ad images. Let’s route such requests to localhost, so we can serve a transparent PNG image instead: After restarting the game, the ads are now transparent/invisible. This reveals the underlying text: AdBlockedHaveASillyMooseAnyway.

```bash
echo '127.0.0.1 dontpanicsoftware.com # GitS2014: Ad Subtract' | sudo tee -a /etc/hosts

dscacheutil -flushcache && killall -HUP mDNSResponder
```

**Expected:** showed that after starting the game, a request was made to the domain dontpanicsoftware.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `ghost-in-the-shellcode-2014/ad-subtract/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2014/ad-subtract/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
