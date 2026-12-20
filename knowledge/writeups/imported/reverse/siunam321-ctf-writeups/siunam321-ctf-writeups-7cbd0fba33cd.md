# Ready Gladiator 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7EAD7B3345DB6735`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/Reverse-Engineering/Ready-Gladiator-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Ready Gladiator 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

netcat, file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file and able to connect the instance machine via nc: In the previous challenge (Ready Gladiator 1), we've learned what is CoreWars and how it works. In "Redcode" assembly language, there's a JMP instruction, which jumps to a value. Hmm... What if we control the target address of the "Imp" opponent MOV instruction after it has been copied over? That being said, can we use the JMP instruction to jump back behind so that "Imp" can't move forward, which will the

```bash
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-2)-[2023.03.28|23:12:01(HKT)]
└> cat imp.red
;redcode
;name Imp Ex
;assert 1
mov 0, 1
end
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-2)-[2023.03.28|23:12:13(HKT)]
└> nc saturn.picoctf.net 56794 < imp.red
;redcode
;name Imp Ex
;assert 1
mov 0, 1
end
Submit your warrior: (enter 'end' when done)

Warrior1:
;redcode
;name Imp Ex
;assert 1
mov 0, 1
end

Rounds: 100
Warrior 1 wins: 0
Warrior 2 wins: 0
Ties: 100
Try again. Your warrior (warrior 1) must win 100 times.
```

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file and able to connect the instance machine via nc: In the previous challenge (Ready Gladiator 1), we've learned what is CoreWars and how it works. In "Redcode" assembly language, there's a JMP instruction, which jumps to a value. Hmm... What if we control the target address of the "Imp" opponent MOV instruction after it has been copied over? That being said, can we use the JMP instruction to jump back behind so that "Imp" can't move forward, which will the

```asm
;redcode
;name Imp Ex
;assert 1
jmp 0,<-2
end
```

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file and able to connect the instance machine via nc: In the previous challenge (Ready Gladiator 1), we've learned what is CoreWars and how it works. In "Redcode" assembly language, there's a JMP instruction, which jumps to a value. Hmm... What if we control the target address of the "Imp" opponent MOV instruction after it has been copied over? That being said, can we use the JMP instruction to jump back behind so that "Imp" can't move forward, which will the

```bash
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-2)-[2023.03.28|23:13:24(HKT)]
└> nc saturn.picoctf.net 56794 < imp.red
;redcode
;name Imp Ex
;assert 1
jmp 0,<-2
end
Submit your warrior: (enter 'end' when done)

Warrior1:
;redcode
;name Imp Ex
;assert 1
jmp 0,<-2
end

Rounds: 100
Warrior 1 wins: 100
Warrior 2 wins: 0
Ties: 0
You did it!
<REDACTED_FLAG>
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/Reverse-Engineering/Ready-Gladiator-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
