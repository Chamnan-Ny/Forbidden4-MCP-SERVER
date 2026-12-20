# r3reach Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D74A4B2D11503D6`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: misc/r3reach.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/misc/r3reach.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt was: We all know the classic Minecraft "Reach" hack. For this challenge, we've locked down the server and disabled any form of Reach modifications. Your objective is to interact with the Flag from a distance that should be impossible. At first this sounds like a Minecraft reach-bypass challenge: maybe send weird interact packets, fake distance, or attack the entity from too far away. But after reversing the plugin, it turned out to be more of a server-physics and timing challenge.

## Concept

The prompt was: We all know the classic Minecraft "Reach" hack. For this challenge, we've locked down the server and disabled any form of Reach modifications. Your objective is to interact with the Flag from a distance that should be impossible. At first this sounds like a Minecraft reach-bypass challenge: maybe send weird interact packets, fake distance, or attack the entity from too far away. But after reversing the plugin, it turned out to be more of a server-physics and timing challenge.

## Objective

Reproduce the documented solution for r3reach Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TL;DR
- Important Plugin Behavior
- Important Plugin Behavior (command 2)
- The Weird `/magic` Command

## Tools

python

## Phases

### analysis: TL;DR

The challenge says “reach the flag from far away,” but the trick is that we do not need to actually click the flag with extended reach. The server gives us a /magic command that converts downward falling speed into speed in the direction we are looking. So the solve is: 1. Stand far enough away from the flag to satisfy the challenge check. 2. Silently move ourselves just off the platform so gravity builds a lot of downward velocity. 3. Look toward the flag. 4. Run /magic, turning the downward ve

**Expected:** <REDACTED_FLAG>

### analysis: Important Plugin Behavior

The challenge plugin spawns a villager named Flag at: The player starts at roughly: The important distance rule is: In plain English: the player must stay more than 3 blocks away from the flag. The plugin also sets the player's normal interaction range to zero, so ordinary clicking is not useful. The win condition is effectively: So the goal is not really “click the villager from far away.” The real goal is: Move the villager while the server's distance check still says we stayed far away.

```java
player.location.distanceSquared(flag.location) > 9.0
```

**Expected:** (0.5, -59, 0.5)
...
(3.5, -59, 3.5)

### analysis: Important Plugin Behavior (command 2)

The challenge plugin spawns a villager named Flag at: The player starts at roughly: The important distance rule is: In plain English: the player must stay more than 3 blocks away from the flag. The plugin also sets the player's normal interaction range to zero, so ordinary clicking is not useful. The win condition is effectively: So the goal is not really “click the villager from far away.” The real goal is: Move the villager while the server's distance check still says we stayed far away.

```java
if (distanceValid && flag moved) {
    give flag;
}
```

**Expected:** (0.5, -59, 0.5)
...
(3.5, -59, 3.5)

### analysis: The Weird `/magic` Command

The challenge gives a custom command called /magic. The command does this: That is a bit technical, but the simple version is: If you are falling downward, your Y velocity is negative. /magic takes that falling speed. Then it applies that speed in whatever direction you are looking. So if we build up falling speed and look toward the flag, /magic turns us into a horizontal projectile.

```java
oldVel = player.getVelocity();
d = -oldVel.getY();
player.setVelocity(player.getLocation().getDirection().multiply(d));
runTaskLater(2, () -> player.setVelocity(oldVel));
```

### analysis: The Working Idea

The useful position was: This position is important because: It is more than 3 blocks away from the flag, so the distance check passes. It is just off the side of the platform, so gravity can build downward velocity. If we look west, /magic shoots us toward the flag. The plan became: 1. Tell the proxy to drop normal client movement. 2. Inject a fake player movement packet to place us at (4.35, -58.9, 0.5). 3. Wait about 4.8 seconds while gravity builds falling velocity. 4. Teleport the client vi

**Expected:** (4.35, -58.9, 0.5)

### exploitation: Local Exploit Sequence

The proxy had helper commands for injecting movement packets. The core sequence looked like this: The timing was slightly flaky, so I made a retry script that tried several delays between /magic and releasing movement. Locally, the clean container eventually printed:

```python
ctl('comp 1')
ctl('dropmove 1')
ctl('appendpos off')
ctl('reset')
time.sleep(1.0)

# Put player far away but off the platform.
ctl('posrotid 31 4.35 -58.9 0.5 90 0 0')
time.sleep(4.8)

# When the client sends close movement, append a far-away packet.
ctl('appendposxlt -4.35 -58.9 0.5 1.3 2')

# Sync the client and trigger the magic shove.
ctl('cteleid 9900000')
ctl('ctele 4.35 -58.9 0.5 90 0', 0.010)
ctl('cmd magic', 0.050)
ctl('dropmove 0', 0.005)
```

**Expected:** [Verifier] GOTFLAG <REDACTED_FLAG>

### exploitation: Remote Solve

For remote, I pointed the same proxy at: Then I ran the same timing attack. The first remote attempt with a 0.050s /magic release delay worked. The client received the flag through the title/text packet, and the proxy log captured it:

**Expected:** challenge.ctf2026.r3kapig.com:30402
...
<REDACTED_FLAG>

## Failed Approaches / Negative Results

- Before finding the working path, I tried several more obvious ideas.

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `misc/r3reach.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/misc/r3reach.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
