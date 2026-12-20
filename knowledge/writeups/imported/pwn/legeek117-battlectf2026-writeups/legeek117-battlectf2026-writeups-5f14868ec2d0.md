# PWN#Zeta — CHERI Purecap Vault Stack-Aliasing Privilege Escalation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B69E7F390C2C6C95`
> Repository: Legeek117/battlectf2026_writeups
> Original path: writeups/pwn/pwn-zeta.md
> Source: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/pwn/pwn-zeta.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

The service is a CHERI purecap (capabilities-everywhere) RISC-V binary running on CheriBSD. Every pointer is a 128-bit capability with bounds, permissions, and type tags. Out-of-bounds capability dereferences trap immediately — so classic stack buffer overflows are useless here. The bug is a logic/aliasing flaw that lets a legitimate in-bounds write clobber a credential the attacker shouldn't be able to edit.

## Concept

The service is a CHERI purecap (capabilities-everywhere) RISC-V binary running on CheriBSD. Every pointer is a 128-bit capability with bounds, permissions, and type tags. Out-of-bounds capability dereferences trap immediately — so classic stack buffer overflows are useless here. The bug is a logic/aliasing flaw that lets a legitimate in-bounds write clobber a credential the attacker shouldn't be able to edit.

## Objective

Reproduce the documented solution for PWN#Zeta — CHERI Purecap Vault Stack-Aliasing Privilege Escalation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Service behavior
- The aliasing bug
- rename_profile` (option 3)

## Tools

python

## Phases

### analysis: Service behavior

The service is a CHERI purecap (capabilities-everywhere) RISC-V binary running on CheriBSD. Every pointer is a 128-bit capability with bounds, permissions, and type tags. Out-of-bounds capability dereferences trap immediately — so classic stack buffer overflows are useless here. The bug is a logic/aliasing flaw that lets a legitimate in-bounds write clobber a credential the attacker shouldn't be able to edit.

**Expected:** =====================================
 BUG|PWN VAULT - CHERI purecap service
=====================================

--- profile (cosmetic account settings) ---
[1] create_profile 
[2] link_profile 
[3] rename_profile 
[4] destroy_profile 
--- vault ---
[5] vault_preview
[6] vault_scratch 
[7] vault_open 
[8] debug_dump_profile    (decoy - read-only, bounded)
[0] quit
>

### analysis: The aliasing bug

The per-iteration "scratch" credential buffer used by the vault menu lives on main's stack frame at sp + 0x1a0, with capability bounds 0x20 (32 bytes). The layout is: Two menu entries alias this same buffer:

Documented artifact:
sp + 0x1a0:  struct credential {
                uint64_t level;        // credential->level  (first 8 bytes)
                uint64_t magic;        // credential->magic
                cap_t    something;    // 16 bytes (capability)
             }

### analysis: `rename_profile` (option 3)

It reads 32 raw bytes straight into the very same sp + 0x1a0 buffer — the buffer that handle->cred points at. The first 8 bytes of those 32 become credential->level. CHERI does NOT stop this. The write is within the capability bounds (32 bytes into a 32-byte region). There is no spatial memory safety violation. It is a pure aliasing / logic bug: the same memory is used as both "scratch input buffer for rename" and "live credential struct referenced by an open vault handle."

Documented artifact:
rename_profile(profile_id):
    fread(buf = sp + 0x1a0, size = 1, count = 0x20, stdin)

## Lessons Learned

- CHERI purecap stops spatial memory errors (out-of-bounds reads /
- Here, vault_preview stored a capability to a stack scratch buffer
- The fix would be to either (a) use separate buffers for the rename
- CHERI raises the bar from "find a buffer overflow" to "find a logic

## Source

- Repository: `Legeek117/battlectf2026_writeups`
- Path: `writeups/pwn/pwn-zeta.md`
- Commit: `22ceb19d52c85bcfcd4bdc0c2395ebe352178bad`
- URL: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/pwn/pwn-zeta.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
