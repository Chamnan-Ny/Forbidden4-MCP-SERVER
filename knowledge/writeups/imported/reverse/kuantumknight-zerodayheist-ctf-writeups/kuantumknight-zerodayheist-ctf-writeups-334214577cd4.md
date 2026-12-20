# 16 — Lisbon's Backup Plan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD88C49C19D13702`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 16-lisbons-backup-plan.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/16-lisbons-backup-plan.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** medium

## Description

Lisbon maintained a backup escape route. Authorities recovered a suspicious executable from a damaged laptop. The binary was protected to resist reverse engineering.

## Concept

Lisbon maintained a backup escape route. Authorities recovered a suspicious executable from a damaged laptop. The binary was protected to resist reverse engineering.

## Objective

Reproduce the documented solution for 16 — Lisbon's Backup Plan and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Detect and Unpack UPX
- Step 2 — Enumerate Functions with radare2
- Step 3 — Analyze main() — Confirm the Dead Code
- Step 4 — Analyze backup_protocol() — XOR-Obfuscated Flag

## Tools

python, strings, file, ghidra, radare2

## Phases

### analysis: Step 1 — Detect and Unpack UPX

Running file or strings on the binary reveals UPX magic bytes. Always test before unpacking: Now we have a clean, uncompressed PE to analyze.

Documented artifact:
$ upx -t lisbon_backup.exe
testing lisbon_backup.exe [OK]

$ upx -d lisbon_backup.exe -o lisbon_unpacked.exe
                       Ultimate Packer for eXecutables
                          Copyright (C) 1996 - 2024
...
Unpacked 1 file.

**Expected:** reveals UPX magic bytes.

### enumeration: Step 2 — Enumerate Functions with radare2

backup_protocol stands out immediately. The naming convention is too on-the-nose to ignore.

```bash
r2 -Aqc 'afl' lisbon_unpacked.exe

0x140001000  sym.main
0x140001080  sym.backup_protocol    ← interesting name
0x1400010f0  sym.__main
...
```

### analysis: Step 3 — Analyze main() — Confirm the Dead Code

Disassembling main(): main() never calls backup_protocol(). It only prints two lines and exits. The real payload is in the unreferenced function.

**Expected:** [main]
  call puts("Backup Plan Activated")
  call puts("Route verification pending...")
  xor eax, eax
  ret

### flag_recovery: Step 4 — Analyze backup_protocol() — XOR-Obfuscated Flag

Inside backup_protocol(), encoded bytes are loaded into a stack buffer via a series of mov instructions. A loop then XOR-decodes them: Replicating in Python: Note the intentional double-r in secrret — this is the flag as-is.

```c
// Pseudocode from Ghidra decompilation
void backup_protocol() {
    char buf[] = { 0x1a, 'n', 'K', 'S', 0x07, 'b', 'O', 'C',
                   'Y', '^', 'Q', 'F', 'C', 'Y', 'H', 'E',
                   'D', 'u', 'L', 'E', '_', 'D', 'N', 'u',
                   '^', 'B', 'O', 'u', 'Y', 'O', 'I', 'X',
                   'X', 'O', '^', 'W' };

    for (int i = 0; i < sizeof(buf); i++)
        putchar(buf[i] ^ 0x2A);
}
```

### flag_recovery: Step 4 — Analyze backup_protocol() — XOR-Obfuscated Flag (command 2)

Inside backup_protocol(), encoded bytes are loaded into a stack buffer via a series of mov instructions. A loop then XOR-decodes them: Replicating in Python: Note the intentional double-r in secrret — this is the flag as-is.

```python
s = b'\x1anKS\x07bOCY^QFCYHEDuLE_DNu^BOuYOIXXO^W'
print(''.join(chr(c ^ 0x2a) for c in s))
# → 0Day-<REDACTED_FLAG>
```

## Lessons Learned

- Always unpack before analyzing — disassembling a UPX stub wastes time.
- afl (analyze function list) is essential — it surfaces interesting function names like backup_protocol that immediately demand attention.
- Dead code is CTF gold — if a function exists but nothing calls it, that's almost always where the flag lives.
- XOR 0x2A appeared in challenges 15, 16, and 17 — a deliberate pattern by the challenge author.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `16-lisbons-backup-plan.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/16-lisbons-backup-plan.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
