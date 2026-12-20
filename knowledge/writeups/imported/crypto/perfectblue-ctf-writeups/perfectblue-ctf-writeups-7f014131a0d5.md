# Krakme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E38736AD96B3671B`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/csaw-quals-2020/krakme/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/csaw-quals-2020/krakme/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2020
**Difficulty:** 

## Description

Public 2020 write-up for Krakme.

## Concept

Reproduce the documented solution for Krakme and recover the flag.

## Objective

Reproduce the documented solution for Krakme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
.global .align 1 .b8 $strCorrect[18] = {67, 79, 82, 82, 69, 67, 84, 32, 80, 65, 83, 83, 87, 79, 82, 68, 33, 0};
.global .align 1 .b8 $str1WrongPassword[27] = {87, 82, 79, 78, 71, 32, 80, 65, 83, 83, 87, 79, 82, 68, 44, 32, 84, 82, 89, 32, 65, 71, 65, 73, 78, 33, 0};

-- build flag on the stack xor against flag index then check

.visible .entry _Z11checkKernelPKcPKiPi(
	.param .u64 _Z11checkKernelPKcPKiPi_param_0,
	.param .u64 _Z11checkKernelPKcPKiPi_param_1,
	.param .u64 _Z11checkKernelPKcPKiPi_param_2
)
{
	.local .align 1 .b8 __local_depot6[31];
	.reg .b64 %SP;
	.reg .b64 %SPL;
	.reg .pred %p;
	.reg .b16 %rs;
	.reg .b32 %r;
	.reg .b64 %rd;

	.loc 1 11 1
	func_begin6:
	.loc	1 0 0

	.loc 1 11 1

	mov.u64 %SPL, __local_depot6;
	cvta.local.u64 %SP, %SPL;
	ld.param.u64 %rd1, [_Z11checkKernelPKcPKiPi_param_0];
	ld.param.u64 %rd2, [_Z11checkKernelPKcPKiPi_param_1];
	ld.param.u64 %rd3, [_Z11checkKernelPKcPKiPi_param_2];
	tmp12:
	func_exec_begin6:
	.loc	1 13 13
	mov.u32 %r8, 0;
	mov.b32 %r1, %r8;
	tmp13:
	mov.u16 %rs1, 99;
	.loc	1 14 18
	st.u8 [%SP+30], %rs1;
	mov.u16 %rs2, 103;
	st.u8 [%SP+29], %rs2;
	mov.u16 %rs3, 104;
	st.u8 [%SP+28], %rs3;
	mov.u16 %rs4, 122;
	st.u8 [

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
sice = [102, 109, 99, 100, 127, 104, 53, 52, 124, 86, 103, 56, 83, 100, 96, 80, 114, 125, 123, 99, 103, 74, 120, 72, 123, 113, 41, 122, 104, 103, 99, 0]
buf = ''
for i , c in enumerate(sice):
	buf += chr(c ^ i)
print(buf)
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/csaw-quals-2020/krakme/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/csaw-quals-2020/krakme/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
