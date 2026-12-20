# ASIS Cyber Security Contest Finals 2014: Satellite reloaded

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4F14B8C515660AE`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/satellite-reloaded/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/satellite-reloaded/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc sat unxz sat Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc sat unxz sat Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Satellite reloaded and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)
- The Dirty Work

## Tools

python, gdb, file

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc sat unxz sat Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

```bash
file 2satreloaded_465509d872885f2a92656e29d3881ad6
2satreloaded_465509d872885f2a92656e29d3881ad6: xz compressed data
```

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc sat unxz sat Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

```bash
7z x 2satreloaded_465509d872885f2a92656e29d3881ad6
```

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc sat unxz sat Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

```bash
file sat
sat: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.26, stripped
```

### analysis: The Dirty Work

Let's run the program After trying some arguments, we still get "Try harder!". Time to fire up IDA and reverse the binary. The first thing we notice is that on start-up it decrypts some global variable. Let's inspect this variable once it's decrypted: Why that's a very large 2-SAT formula! Right after decrypting the 2-SAT formula, the program checks whether argv[1] is present, and whether it consists only of 0's and 1's. Additionally the argument must have a length of 295. Notice that in the 2-S

```bash
./2satreloaded
Try harder!
```

### analysis: The Dirty Work (command 2)

Let's run the program After trying some arguments, we still get "Try harder!". Time to fire up IDA and reverse the binary. The first thing we notice is that on start-up it decrypts some global variable. Let's inspect this variable once it's decrypted: Why that's a very large 2-SAT formula! Right after decrypting the 2-SAT formula, the program checks whether argv[1] is present, and whether it consists only of 0's and 1's. Additionally the argument must have a length of 295. Notice that in the 2-S

```bash
(gdb) b *0x401004
Breakpoint 1 at 0x401004
(gdb) r
Starting program: ./2satreloaded

Breakpoint 1, 0x0000000000401004 in ?? ()
(gdb) set print elements 0
(gdb) x/s 0x604320
0x604320:	"( a[253] | ! a[218] ) & ( ! a[92] | ! a[46] ) & ( ! a[2] | ! a[285] ) & ( ! a[275] | ! a[256] ) & ( ! a[118] | ! a[141] ) & ( a[118] | ! ! a[141] ) & ( a[19] | ! a[154] ) & ( a[272] | ! a[208] ) & ( a[249] | ! a[171] ) & ( a[84] | ! a[196] ) & ( ! a[119] | ! ! a[216] ) & ( ! a[33] | ! a[277] ) & ( a[45] | a[73] ) & ( ! a[238] | a[225] ) & ( ! a[292] | ! a[206] ) & ( a[165] | ! a[217] ) & ( ! a[102] | ! a[271] ) & ( ! a[7] | ! ! a[111] ) & ( ! a[71] | ! a[91] ) & ( ! a[29] | ! a[274] ) & ( a[29] | ! ! a[274] ) & ( a[260] | ! a[6] ) & ( ! a[49] | ! a[239] ) & ( ! a[107] | a[209] ) & ( a[150] | ! ! a[120] ) & ( ! a[155] | ! a[243] ) & ( ! a[267] | ! ! a[207] ) & ( a[169] | ! a[203] ) & ( a[69] | ! a[276] ) & ( ! ! a[9] | ! a[287] ) & ( a[42] | a[221] ) & ( ! ! a[11] | a[112] ) & ( ! ! a[148] | ! a[3] ) & ( a[262] | ! a[188] ) & ( ! a[280] | ! a[55] ) & ( ! a[150] | ! a[120] ) & ( ! a[11] | a[112] ) & ( a[109] | ! a[139] ) & ( ! a[260] | a[6] ) & ( ! a[126] | ! a[279] ) & ( a[286] | ! a[106] ) & ( ! ! a[20] | a[30] ) & ( a[123] | ! ! a[82] ) & ( ! a[174] | a[66] ) & ( a[249] | ! ! a[171] ) & ( ! a[33] | a[277] ) & ( ! a[246] | a[97] ) & ( a[201] | ! a[110] ) & ( ! ! a[143] | ! a[83] ) & ( ! ! a[7] | ! a[111] ) & ( ! ! a[47] | ! a[79] ) & ( a[172] | ! a[291] ) & ( ! a[164] | ! a[204] ) & ( a[144] | ! a[48] ) & ( ! a[47] | ! ! a[79] ) & ( ! a[20] | ! a[30] ) & ( a[50] | a[153] ) & ( ! a[242] | a[74] ) & ( a[113] | a[37] ) & ( ! ! a[191] | ! a[93] ) & ( ! a[160] | ! a[159] ) & ( ! a[98] | a[8] ) & ( a[132] | ! a[138] ) & ( ! a[247] | ! a[158] ) & ( ! a[238] | ! a[225] ) & ( ! a[2] | a[285] ) & ( a[122] | ! ! a[215] ) & ( ! a[113] | a[37] ) & ( ! a[261] | ! ! a[17] ) & ( ! a[231] | ! ! a[31] ) & ( ! ! a[147] | a[177] ) & ( a[174] | ! a[66] ) & ( ! a[245] | a[117] ) & ( a[29] | ! a[274] ) & ( a[129] |---Type  to continue, or q  to quit---
 ! a[251] ) & ( ! a[143] | ! ! a[83] ) & ( a[57] | ! a[173] ) & ( ! a[253] | a[218] ) & ( ! a[259] | a[142] ) & ( ! a[96] | ! ! a[162] ) & ( a[130] | ! ! a[88] ) & ( a[129] | ! ! a[251] ) & ( ! a[265] | ! a[192] ) & ( ! ! a[292] | ! a[206] ) & ( ! a[257] | a[266] ) & ( a[90] | ! a[75] ) & ( a[194] | ! ! a[244] ) & ( a[253] | a[218] ) & ( a[240] | a[190] ) & ( ! a[144] | ! a[48] ) & ( ! a[0] | a[100] ) & ( ! a[71] | a[91] ) & ( ! ! a[275] | ! a[256] ) & ( a[122] | ! a[215] ) & ( ! a[94] | a[241] ) & ( a[42] | ! a[221] ) & ( ! ! a[175] | a[200] ) & ( ! ! a[232] | a[198] ) & ( ! ! a[127] | ! a[15] ) & ( ! ! a[152] | ! a[25] ) & ( ! a[67] | ! a[18] ) & ( ! a[288] | a[176] ) & ( a[286] | a[106] ) & ( ! a[96] | ! a[162] ) & ( ! a[61] | ! ! a[64] ) & ( a[262] | a[188] ) & ( a[102] | ! ! a[271] ) & ( ! a[212] | ! a[63] ) & ( ! a[57] | ! a[173] ) & ( ! a[28] | a[41] ) & ( ! a[247] | ! ! a[158] ) & ( a[32] | ! a[185] ) & ( ! a[130] |
```

### analysis: The Dirty Work (command 3)

Let's run the program After trying some arguments, we still get "Try harder!". Time to fire up IDA and reverse the binary. The first thing we notice is that on start-up it decrypts some global variable. Let's inspect this variable once it's decrypted: Why that's a very large 2-SAT formula! Right after decrypting the 2-SAT formula, the program checks whether argv[1] is present, and whether it consists only of 0's and 1's. Additionally the argument must have a length of 295. Notice that in the 2-S

```python
import re, pycosat

formula = "( a[253] | ! a[218] ) & [.. see gdb output ..]"
re_index = re.compile(r'a\[(\d+)\]')

def parse_literal(literal):
    negs = 1 if literal.count("!") % 2 == 0 else -1
    num = int(re_index.search(literal).group(1)) + 1
    return negs * num

def parse_clause(clause):
    literals = clause.split(" | ")
    return [parse_literal(l) for l in literals]

def parse_formula(formula):
    clauses = [clause[2:-2] for clause in formula.split(" & ")]
    return [parse_clause(clause) for clause in clauses]

cnf = parse_formula(formula)
solution = pycosat.solve(cnf)
print "Solution:", "".join(['1' if x > 0 else '0' for x in solution])
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/satellite-reloaded/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/satellite-reloaded/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
