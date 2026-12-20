# ShadowLabyrinth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC1A2692FFE8BC39`
> Repository: hackthebox/business-ctf-2025
> Original path: reversing/ShadowLabyrinth/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/reversing/ShadowLabyrinth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

ShadowLabyrinth 4th 10 24 Prepared By: clubby789 Challenge Author: Rafa10 Difficulty: Hard Classification: Official

## Concept

ShadowLabyrinth 4th 10 24 Prepared By: clubby789 Challenge Author: Rafa10 Difficulty: Hard Classification: Official

## Objective

Reproduce the documented solution for ShadowLabyrinth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Equation solving techniques like Babai CVP and matrix encodings.
- Use of Sagemath
- Understanding virtualized code
- Scripting and general problem solving capabilities

## Tools

python, pwntools, gdb, file, radare2, pycryptodome, z3, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
000016d5      do
000016c9          s_1[i] = our_flag[zx.q((&permutation_box)[i])]
000016cd          i = i + 1
000016d5      while (i != 0x30)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
000016d7      uint64_t* const i_1 = &results
000016de      uint64_t (* const coefs)[0x4] = &table_of_coheficcients
000016e5      uint8_t (* flag_after_permut)[0x30] = &s_1
00001722      do
000016f0          int64_t j = 0
000016f2          int64_t rcx_1 = 0
00001708          do
000016f8              int64_t rdx_4 = zx.q((*flag_after_permut)[j]) * (*coefs)[j]
000016fd              j = j + 1
00001701              rcx_1 = rcx_1 + rdx_4
00001708          while (j != 4)
0000170d          if (rcx_1 != *i_1)
000018f5              puts(str: "Flag is incorrect.")
0000190b              if (rax != *(fsbase + 0x28))
0000191d                  __stack_chk_fail()
0000191d                  noreturn
0000191c              return rax - *(fsbase + 0x28)
00001713          i_1 = &i_1[1]
00001717          coefs = &coefs[1]
0000171b          flag_after_permut = &(*flag_after_permut)[4]
00001722      while (&table_of_coheficcients != i_1)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** __builtin_memcpy(dest: &var_9c, src: &our_flag[0x30], n: 0x23)

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
00001788      FILE* fp = fopen(filename: "./file.bin", mode: &data_2013)
0000179a      fseek(fp, offset: 0, whence: 2)
000017a2      int64_t rax_1 = ftell(fp)
000017b1      fseek(fp, offset: 0, whence: 0)
000017bd      if (rax_1 u> 0x100000)
00001931          puts(str: "Does not fit!")
0000193b          exit(status: 1)
0000193b          noreturn
000017d1      fread(buf: &buf, size: 1, count: rax_1, fp)
000017d9      fclose(fp)
000017e1      if (rax_1 != 0)
000017e3          void* rdx_6 = &buf
000017e9          int32_t i_2 = 0
00001818          do
00001800              int32_t i_3 = i_2
00001802              i_2 = i_2 + 1
00001810              *rdx_6 = *rdx_6 ^ flag_after_permut_1[0x20 + zx.q(i_3 & 0xf)]
00001812              rdx_6 = rdx_6 + 1
00001818          while (i_2 != rax_1.d)
0000181d      int64_t rax_2 = malloc(bytes: rax_1)
00001825      int64_t rax_3 = EVP_CIPHER_CTX_new()
00001830      int32_t var_400170
00001830      if (rax_3 != 0 && EVP_DecryptInit_ex(rax_3, EVP_aes_256_cbc(), 0, &flag_after_permut_1, &data_40c0) == 1 && EVP_DecryptUpdate(rax_3, rax_2, &var_400170, &buf, zx.q(rax_1.d)) == 1 && EVP_DecryptFinal_ex(rax_3, sx.q(var_400170) + rax_2, &var_400170) == 1)
000

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** for config in equation_system:
    mat = [
        [config[0][0], 1, 0, 0, 0], # select exactly the variable per line
        [config[0][1], 0, 1, 0, 0],
        [config[0][2], 0, 0, 1, 0],
        [config[0][3], 0, 0, 0, 1],
        [2**64, 0, 0, 0, 0] # all the cohefficients of our polynomial are less than 2**64
    ]
    L = [config[1], 0, 0, 0, 0] # the values of the variables are `uint8_t`, so the lowerbound is 0
    U = [config[1], 256, 256, 256, 256] # and the upperbound is 256
    mat = Matrix(mat)
    _,_,res=solve(mat,L,U)
    key += bytes(res[:4])

key2 = bytes(list(key))

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
key2 = bytes(list(key))

with open("./file.bin", "rb") as f:
    dat = f.read()

dat = xor(dat, key2[32:])

iv = [0x8c, 0xa2, 0xca, 0xb2, 0x29, 0xdb, 0x61, 0x0a, 0xac, 0xdd, 0x9d, 0x43, 0x7c, 0x61, 0x7a, 0xf3]
cipher = AES.new(key2[:32], AES.MODE_CBC, bytes(iv))

get_vm_data = unpad(cipher.decrypt(dat), AES.block_size)

get_vm_data = decompress(get_vm_data)
```

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `reversing/ShadowLabyrinth/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/reversing/ShadowLabyrinth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
