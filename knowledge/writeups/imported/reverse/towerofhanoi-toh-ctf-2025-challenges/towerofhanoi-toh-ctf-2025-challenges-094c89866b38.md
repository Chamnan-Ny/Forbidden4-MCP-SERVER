# rev hardware assisted pdf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B38B50CDCB5B2B48`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: rev/rev-hardware-assisted-pdf/writeup.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/rev/rev-hardware-assisted-pdf/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

So, PDFs are Turing complete and can run Doom. In fact, they can even run Linux. I was thinking that we could make them check flags too. The checker might freeze sometimes, but it's not a bug, it's a feature, otherwise how could you get it printed?

## Concept

So, PDFs are Turing complete and can run Doom. In fact, they can even run Linux. I was thinking that we could make them check flags too. The checker might freeze sometimes, but it's not a bug, it's a feature, otherwise how could you get it printed?

## Objective

Reproduce the documented solution for rev hardware assisted pdf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Walkthrough
- Walkthrough (command 2)
- Walkthrough (command 3)

## Tools

file, pycryptodome

## Phases

### exploitation: Walkthrough

Note: the challenge was based on linuxpdf, specifically on the commit 9d6ff291a3c1f157b22ae6d196c9a3841a3de289, which is the last commit at the time of writing. The challenge does not rely on a specific version of linuxpdf, and the RISC-V emulator it contains should not change between versions, but the patch we give may not apply cleanly to future or past versions. The challenge presents itself as a PDF file. When opened on a Chromium-based browser, it will run a RISC-V emulator that executes a

```bash
➜  chall file checker
checker: ELF 32-bit LSB executable, UCB RISC-V, RVC, double-float ABI, version 1 (SYSV), statically linked, stripped
```

**Expected:** uint32 gpr1, gpr2, gpr3;

[...]

case 91: // INIT_GPRS
    gpr2 = 37;
    gpr1 = 0;
    break;

case 107: // INC_GPR1
    gpr1 += 1;
    break;

case 123: // RAND
    if (rd) {
      Regs[rd] = gpr2;
      gpr2 = (gpr2 + 37) % 53;
    }
    break;

case 11: // MOV_GPR
    if (!rd) {
      if (funct3 == 2) gpr3 = Regs[rs1];
    } else {
      Regs[rd] = gpr1;
    }
    break;

case 43: // COLLATZ
    if (rd) {
      Regs[rd] = 0;
      int n = Regs[rs1];
      int m = Regs[rs2];
      while (n != 1) {
        if (n % 2 == 0) {
          n /= 2;
        } else {
          n = (m * n) + 1;
        }
        Regs[rd]++;
      }
    }
    break;

case 63: // MODEXP
    if (rd) {
      Regs[rd] = 1;
      int base = Regs[rs1];
      int exp = Regs[rs2];
      while (exp > 0) {
        if (exp % 2 == 1) {
          Regs[rd] = (Regs[rd] * base) % gpr3;
        }
        base = (base * base) % gpr3;
        exp /= 2;
      }
    }
    break;

case 87: // MATMUL
    // Matrix multiplication C =

### exploitation: Walkthrough (command 2)

Note: the challenge was based on linuxpdf, specifically on the commit 9d6ff291a3c1f157b22ae6d196c9a3841a3de289, which is the last commit at the time of writing. The challenge does not rely on a specific version of linuxpdf, and the RISC-V emulator it contains should not change between versions, but the patch we give may not apply cleanly to future or past versions. The challenge presents itself as a PDF file. When opened on a Chromium-based browser, it will run a RISC-V emulator that executes a

```c
int sub_103E6()
{
  int v0; // a0
  int v1; // a0
  int v2; // a0
  int v4; // [sp+8h] [-28h]
  int n; // [sp+Ch] [-24h]
  int m; // [sp+10h] [-20h]
  int k; // [sp+14h] [-1Ch]
  int j; // [sp+18h] [-18h]
  int i; // [sp+1Ch] [-14h]

  ((void (*)(void))loc_101DE)();
  for ( i = 0; i <= 63; ++i )
    dword_135D4[i] = 0;
  sub_10A46("Welcome to PROVOLA-FS");
  sub_10A46("PDF-based Responsive Online Virtual Optimized Linux-running Assistant for Flag Storage");
  sub_10A46("Let's see if you remember the flag:");
  sub_1080A(off_13528);
  sub_108FC(byte_13594, 64, off_13524);
  byte_13594[sub_10FE0(byte_13594, "\n")] = 0;
  v4 = sub_11078(byte_13594);
  for ( j = 0; j < v4; ++j )
    ((void (__fastcall *)(_DWORD, _DWORD))loc_101B0)(dword_13000[j], byte_13594[j]);
  sub_10A46("It might be right, let's check it some more...");
  for ( k = 0; k <= 31; ++k )
  {
    v0 = sub_107C8();
    ((void (__fastcall *)(int))loc_102F6)(v0);
  }
  sub_103A6(1);
  for ( m = 0; m < v4; ++m )
  {
    v1 = ((int (__fastcall *)(_DWORD))loc_10250)(dword_13100[m]);
    v2 = ((int (__fastcall *)(int))loc_101F4)(v1);
    dword_135D4[m] = ((int (__fastcall *)(_DWORD, int))loc_10216)(byte_13594[v2], dword_13530);
  }
  sub_10A46("We're almost done, I swear...");
  sub_103A6(1);
  sub_1031C(77824, dword_135D4, &unk_13200);
  for ( n = 0; n <= 63; ++n )
    ((void (*)(void))loc_10390)();
  if ( ((int (__fastcall *)(int, void *))loc_10356)(77824, &unk_13300) )
    sub_10A46("That's the flag I remember, GG!");
  else
    sub_10A46("Nope. Have you tried the Konami code yet?");
  sub_103A6(1);
  return 0;
}
```

**Expected:** uint32 gpr1, gpr2, gpr3;

[...]

case 91: // INIT_GPRS
    gpr2 = 37;
    gpr1 = 0;
    break;

case 107: // INC_GPR1
    gpr1 += 1;
    break;

case 123: // RAND
    if (rd) {
      Regs[rd] = gpr2;
      gpr2 = (gpr2 + 37) % 53;
    }
    break;

case 11: // MOV_GPR
    if (!rd) {
      if (funct3 == 2) gpr3 = Regs[rs1];
    } else {
      Regs[rd] = gpr1;
    }
    break;

case 43: // COLLATZ
    if (rd) {
      Regs[rd] = 0;
      int n = Regs[rs1];
      int m = Regs[rs2];
      while (n != 1) {
        if (n % 2 == 0) {
          n /= 2;
        } else {
          n = (m * n) + 1;
        }
        Regs[rd]++;
      }
    }
    break;

case 63: // MODEXP
    if (rd) {
      Regs[rd] = 1;
      int base = Regs[rs1];
      int exp = Regs[rs2];
      while (exp > 0) {
        if (exp % 2 == 1) {
          Regs[rd] = (Regs[rd] * base) % gpr3;
        }
        base = (base * base) % gpr3;
        exp /= 2;
      }
    }
    break;

case 87: // MATMUL
    // Matrix multiplication C =

### exploitation: Walkthrough (command 3)

Note: the challenge was based on linuxpdf, specifically on the commit 9d6ff291a3c1f157b22ae6d196c9a3841a3de289, which is the last commit at the time of writing. The challenge does not rely on a specific version of linuxpdf, and the RISC-V emulator it contains should not change between versions, but the patch we give may not apply cleanly to future or past versions. The challenge presents itself as a PDF file. When opened on a Chromium-based browser, it will run a RISC-V emulator that executes a

Documented artifact:
.text:000101DE loc_101DE:                              # CODE XREF: sub_103E6+8↓p
.text:000101DE # __unwind {
.text:000101DE                 addi            sp, sp, -10h
.text:000101E0                 sw              ra, 0Ch(sp)
.text:000101E2                 sw              s0, 8(sp)
.text:000101E4                 addi            s0, sp, 10h
.text:000101E4 # ---------------------------------------------------------------------------
.text:000101E6                 .half 0DBh
.text:000101E8                 .word dword_10000
.text:000101EC # ---------------------------------------------------------------------------
.text:000101EC                 lw              ra, 0Ch(sp)
.text:000101EE                 lw              s0, 8(sp)
.text:000101F0                 addi            sp, sp, 10h
.text:000101F2                 ret
.text:000101F2 # } // starts at 101DE

**Expected:** uint32 gpr1, gpr2, gpr3;

[...]

case 91: // INIT_GPRS
    gpr2 = 37;
    gpr1 = 0;
    break;

case 107: // INC_GPR1
    gpr1 += 1;
    break;

case 123: // RAND
    if (rd) {
      Regs[rd] = gpr2;
      gpr2 = (gpr2 + 37) % 53;
    }
    break;

case 11: // MOV_GPR
    if (!rd) {
      if (funct3 == 2) gpr3 = Regs[rs1];
    } else {
      Regs[rd] = gpr1;
    }
    break;

case 43: // COLLATZ
    if (rd) {
      Regs[rd] = 0;
      int n = Regs[rs1];
      int m = Regs[rs2];
      while (n != 1) {
        if (n % 2 == 0) {
          n /= 2;
        } else {
          n = (m * n) + 1;
        }
        Regs[rd]++;
      }
    }
    break;

case 63: // MODEXP
    if (rd) {
      Regs[rd] = 1;
      int base = Regs[rs1];
      int exp = Regs[rs2];
      while (exp > 0) {
        if (exp % 2 == 1) {
          Regs[rd] = (Regs[rd] * base) % gpr3;
        }
        base = (base * base) % gpr3;
        exp /= 2;
      }
    }
    break;

case 87: // MATMUL
    // Matrix multiplication C =

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `rev/rev-hardware-assisted-pdf/writeup.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/rev/rev-hardware-assisted-pdf/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
