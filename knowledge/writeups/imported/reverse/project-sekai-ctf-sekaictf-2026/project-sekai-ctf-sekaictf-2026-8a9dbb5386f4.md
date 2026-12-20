# challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-290653454552429F`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: reverse/mikuprotect/challenge/main.c
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/mikuprotect/challenge/main.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

* Field note:
     *   drift debt = 0x19b083fd
     *
     * These four immediates are the drifted ROM calibration values.  The
     * program has no success branch: it always demodulates the same beacon,
     * and the output becomes useful only when each rotor is patched to
     * rotor - drift_debt.

## Concept

* Field note:
     *   drift debt = 0x19b083fd
     *
     * These four immediates are the drifted ROM calibration values.  The
     * program has no success branch: it always demodulates the same beacon,
     * and the output becomes useful only when each rotor is patched to
     * rotor - drift_debt.

## Objective

Use the documented challenge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- challenge
- reverse_engineering

## Phases

### analysis: Review the documented script

* Field note:
     *   drift debt = 0x19b083fd
     *
     * These four immediates are the drifted ROM calibration values.  The
     * program has no success branch: it always demodulates the same beacon,
     * and the output becomes useful only when each rotor is patched to
     * rotor - drift_debt.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```c
#include 
#include 

#define BYTE32(value, shift) (((value) >> ((shift) * 8u)) & 0xffu)
#define TAP(n) \
    ((uint8_t)(BYTE32(rotor_a, ((n) & 3u)) ^ \
               BYTE32(rotor_b, (((n) + 1u) & 3u)) ^ \
               BYTE32(rotor_c, (((n) + 2u) & 3u)) ^ \
               BYTE32(rotor_d, (((n) + 3u) & 3u)) ^ \
               ((0x5du + ((uint32_t)(n) * 0x27u)) & 0xffu)))
#define EMIT(n, encoded) putchar((int)((uint8_t)((encoded) ^ TAP(n))))

int main(void)
{
    /*
     * Field note:
     *   drift debt = 0x19b083fd
     *
     * These four immediates are the drifted ROM calibration values.  The
     * program has no success branch: it always demodulates the same beacon,
     * and the output becomes useful only when each rotor is patched to
     * rotor - drift_debt.
     */
    volatile uint32_t rotor_a = 0x8db4cbbfu;
    volatile uint32_t rotor_b = 0x3bb7e401u;
    volatile uint32_t rotor_c = 0x8a508236u;
    volatile uint32_t rotor_d = 0x3bbedbffu;

    EMIT(0u, 0x0fu);
    EMIT(1u, 0xdfu);
    EMIT(2u, 0x87u);
    EMIT(3u, 0x27u);
    EMIT(4u, 0xcau);
    EMIT(5u, 0x32u);
    EMIT(6u, 0x4du);
    EMIT(7u, 0x87u);
    EMIT(8u, 0xe1u);
    EMIT(9u, 0xfbu);
    EMIT(10u, 0x88u);
    EMIT(11u, 0xaau);
    EMIT(12u, 0x57u);
    EMIT(13u, 0x05u);
    EMIT(14u, 0x4du);
    EMIT(15u, 0x06u);
    EMIT(16u, 0xb1u);
    EMIT(17u, 0xa7u);
    EMIT(18u, 0x32u);
    EMIT(19u, 0xe2u);
    EMIT(20u, 0x15u);
    EMIT(21u, 0xc3u);
    EMIT(22u, 0x9cu);
    EMIT(23u, 0x32u);
    EMIT(24u, 0x3au);
    EMIT(25u, 0x73u);
    EMIT(26u, 0x71u);
    EMIT(27u, 0xdau);
    EMIT(28u, 0xf3u);
    EMIT(29u, 0x93u);
    EMIT(30u, 0xc3u);
    EMIT(31u, 0xe3u);
    putchar('\n');

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `reverse/mikuprotect/challenge/main.c`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/mikuprotect/challenge/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
