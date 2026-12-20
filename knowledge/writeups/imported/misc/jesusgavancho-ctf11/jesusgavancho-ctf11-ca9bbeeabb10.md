# Watch Tower

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5C65C82C9DC0A81`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Challenges/Hardware/Watch Tower/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Hardware/Watch%20Tower/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

Public ctf 11 write-up for Watch Tower.

## Concept

Reproduce the documented solution for Watch Tower and recover the flag.

## Objective

Reproduce the documented solution for Watch Tower and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

tshark

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
┌──(randark㉿kali)-[~/tmp]
└─$ tshark -r tower_logs.pcapng -T fields -Y "(ip.src == {target_ip}) && (modbus.func_code == 16)" -e modbus.reference_num | awk '{for(i=1;i<=NF;i++) printf("%c", $i); print ""}' | tr -d "\n"
4LR0P3Un8F-<REDACTED_FLAG>-r6ZJa0
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Challenges/Hardware/Watch Tower/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Hardware/Watch%20Tower/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
