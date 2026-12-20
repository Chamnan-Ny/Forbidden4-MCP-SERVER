# MeowvelousShop | ConnorChang

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61D08A8FBF00291C`
> Repository: scriptCTF/scriptCTF2026-OfficialWriteups
> Original path: Rev/MeowvelousShop/README.md
> Source: https://github.com/scriptCTF/scriptCTF2026-OfficialWriteups/blob/1116819e74a78912a74a73a4dbbcfcf89be4ce05/Rev/MeowvelousShop/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for MeowvelousShop | ConnorChang.

## Concept

Public write-up for MeowvelousShop | ConnorChang.

## Objective

Reproduce the documented solution for MeowvelousShop | ConnorChang and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

objdump

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
u8  step_id
u8  opcode
u16 reserved
u32 reserved
u64 imm
u64 target      // always 0

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
step_keystream(id) = rol64(DK, (id*19+7) & 63) ^ (kMask * (id+1))
decode_imm(0) = raw[0] ^ step_keystream(0)
decode_imm(id>0) = (raw[id] ^ step_keystream(id)) ^ rol64(raw[partner[id]] ^ step_keystream(partner[id]), rot[id])

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
acc    = rol64(acc ^ (b + 0x11), 7) + imm
final1 = acc ^ imm
final2 = chk ^ subkey(step_id=0)
target1 = 0xeb46142b00d93bd1
target2 = 0xdbe43b2ca91a04d7

## Source

- Repository: `scriptCTF/scriptCTF2026-OfficialWriteups`
- Path: `Rev/MeowvelousShop/README.md`
- Commit: `1116819e74a78912a74a73a4dbbcfcf89be4ce05`
- URL: https://github.com/scriptCTF/scriptCTF2026-OfficialWriteups/blob/1116819e74a78912a74a73a4dbbcfcf89be4ce05/Rev/MeowvelousShop/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
