# 0byte — PE downloader and pext/pdep emulation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6ECAB27BEC692833`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: 0BYTE.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/0BYTE.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

A 50-point task in the "out context" group on ctf.bugpwn.com, flag format <REDACTED_FLAG>. The task ships a single file: 0byte.zip (AES-256, password infected) containing 0byte.exe. No other hint appears on the challenge card.

## Concept

Running it in a console draws a snake board and prints the instructions: Observations from .rdata: The import table only references KERNEL32, msvcrt and WININET (InternetOpenA, InternetOpenUrlA, InternetReadFile, InternetCloseHandle) plus IsDebuggerPresent. There is no registry import. Initial conclusion: a game shell wrapping an anti-debugged downloader, and 'kami'/'ami' are most likely decryption keys rather than display data.

## Objective

Reproduce the documented solution for 0byte — PE downloader and pext/pdep emulation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, gdb, strings, file

## Phases

### analysis: Analysis

Running it in a console draws a snake board and prints the instructions: Observations from .rdata: The import table only references KERNEL32, msvcrt and WININET (InternetOpenA, InternetOpenUrlA, InternetReadFile, InternetCloseHandle) plus IsDebuggerPresent. There is no registry import. Initial conclusion: a game shell wrapping an anti-debugged downloader, and 'kami'/'ami' are most likely decryption keys rather than display data.

**Expected:** 0byte.exe: PE32+ executable (console) x86-64, for MS Windows
entry 0x4014e0 · .text 0x401000+0xa1cd0 · .data 0x4a3000 · .rdata 0x4a7000
...
######################
# F                  #
#          O         #
######################
Score: 0

Use 'W', 'A', 'S', 'D' to move the snake, 'X' to quit
...
0x4a7060  'Downloader'        0x4a7074  'Failed.'
0x4a707c  'CreateProcess failed: '      0x4a7160  'Banned'
0x4a7157  'kami'               0x4a715c  'ami'

### exploitation: Solution

Step 1 - Defeat the anti-debug and capture the real URLs. 0x4a2330 calls IsDebuggerPresent through IAT slot 0x4d25e8; if eax is non-zero, the branch at 0x4a249f prints Banned and exits. Break after the call and force eax to zero: Filenames are keyed by MD5, and the putty.exe here is genuine PuTTY from the.earth.li — meaning the valuable part lives in drop.ini. Step 2 - Explaining the "0 byte" mechanism. The four strings (URLs and file paths) do not exist in the file as plain text. In .data at 0x

```bash
break *0x4a2336
commands
  set $eax = 0
  continue
end
break *0x4016d8        # call *InternetOpenUrlA
commands
  x/s $rdx
  continue
end
```

**Expected:** HIT-URL
0x8316b0:     "https://bugpwn.com/drop.ini"
HIT-PATH
0x831700:     "C:\\Users\\ADMINI~1\\AppData\\Local\\Temp\\08914b150cdd6888bf32d668c9336169.ini"
HIT-URL
0x831980:     "https://the.earth.li/~sgtatham/putty/latest/w32/putty.exe"
HIT-PATH
0x835f30:     "C:\\Users\\ADMINI~1\\AppData\\Local\\Temp\\08914b150cdd6888bf32d668c9336169.exe"
...
...010102064C454F7
...
Type: EXEC · Machine: x86-64 · entry 0x401000 · 3 program headers · 7 sections
.text 0x401000 size 0x1ec · .data 0x402000 size 0x17 · .bss 0x402018 size 0x18
symtab: flag.asm, mask (0x402000), message (0x402008), msg_len = 0xf, output (0x402018), _start
...
drop.ini        : 912 byte
ELF recovered   : 9016 byte, magic 7f454c46, machine 0x3e, entry 0x401000
.data mask      : 0xb0bababa
.data message   : b'Here We Go...!\n'
output (.bss)    : b'<REDACTED_FLAG>'
all printable   : True
flag            : <REDACTED_FLAG>

### exploitation: Solution (command 2)

Step 1 - Defeat the anti-debug and capture the real URLs. 0x4a2330 calls IsDebuggerPresent through IAT slot 0x4d25e8; if eax is non-zero, the branch at 0x4a249f prints Banned and exits. Break after the call and force eax to zero: Filenames are keyed by MD5, and the putty.exe here is genuine PuTTY from the.earth.li — meaning the valuable part lives in drop.ini. Step 2 - Explaining the "0 byte" mechanism. The four strings (URLs and file paths) do not exist in the file as plain text. In .data at 0x

```python
elf = bytes.fromhex(hexstr[::-1])
```

**Expected:** HIT-URL
0x8316b0:     "https://bugpwn.com/drop.ini"
HIT-PATH
0x831700:     "C:\\Users\\ADMINI~1\\AppData\\Local\\Temp\\08914b150cdd6888bf32d668c9336169.ini"
HIT-URL
0x831980:     "https://the.earth.li/~sgtatham/putty/latest/w32/putty.exe"
HIT-PATH
0x835f30:     "C:\\Users\\ADMINI~1\\AppData\\Local\\Temp\\08914b150cdd6888bf32d668c9336169.exe"
...
...010102064C454F7
...
Type: EXEC · Machine: x86-64 · entry 0x401000 · 3 program headers · 7 sections
.text 0x401000 size 0x1ec · .data 0x402000 size 0x17 · .bss 0x402018 size 0x18
symtab: flag.asm, mask (0x402000), message (0x402008), msg_len = 0xf, output (0x402018), _start
...
drop.ini        : 912 byte
ELF recovered   : 9016 byte, magic 7f454c46, machine 0x3e, entry 0x401000
.data mask      : 0xb0bababa
.data message   : b'Here We Go...!\n'
output (.bss)    : b'<REDACTED_FLAG>'
all printable   : True
flag            : <REDACTED_FLAG>

### exploitation: Solution (command 3)

Step 1 - Defeat the anti-debug and capture the real URLs. 0x4a2330 calls IsDebuggerPresent through IAT slot 0x4d25e8; if eax is non-zero, the branch at 0x4a249f prints Banned and exits. Break after the call and force eax to zero: Filenames are keyed by MD5, and the putty.exe here is genuine PuTTY from the.earth.li — meaning the valuable part lives in drop.ini. Step 2 - Explaining the "0 byte" mechanism. The four strings (URLs and file paths) do not exist in the file as plain text. In .data at 0x

```asm
4011c7: mov eax, 0x1          ; SYS_write
4011d1: movabs rsi, 0x402008  ; message, NOT output
4011db: mov edx, 0xf          ; msg_len = 15
4011e0: syscall
4011e2: mov eax, 0x3c         ; SYS_exit
```

**Expected:** HIT-URL
0x8316b0:     "https://bugpwn.com/drop.ini"
HIT-PATH
0x831700:     "C:\\Users\\ADMINI~1\\AppData\\Local\\Temp\\08914b150cdd6888bf32d668c9336169.ini"
HIT-URL
0x831980:     "https://the.earth.li/~sgtatham/putty/latest/w32/putty.exe"
HIT-PATH
0x835f30:     "C:\\Users\\ADMINI~1\\AppData\\Local\\Temp\\08914b150cdd6888bf32d668c9336169.exe"
...
...010102064C454F7
...
Type: EXEC · Machine: x86-64 · entry 0x401000 · 3 program headers · 7 sections
.text 0x401000 size 0x1ec · .data 0x402000 size 0x17 · .bss 0x402018 size 0x18
symtab: flag.asm, mask (0x402000), message (0x402008), msg_len = 0xf, output (0x402018), _start
...
drop.ini        : 912 byte
ELF recovered   : 9016 byte, magic 7f454c46, machine 0x3e, entry 0x401000
.data mask      : 0xb0bababa
.data message   : b'Here We Go...!\n'
output (.bss)    : b'<REDACTED_FLAG>'
all printable   : True
flag            : <REDACTED_FLAG>

### analysis: Result

Submitted on ctf.bugpwn.com and accepted.

**Expected:** <REDACTED_FLAG>

### analysis: Reproduce

To fetch drop.ini from the challenge server yourself: To re-capture the runtime URLs and paths (needs gdb, and the binary must reach the downloader branch): 0byte.exe is a Windows PE binary; the emulation part of exploit.py is pure Python, so it runs on any platform without Windows and without executing the binary.

```bash
cd "0byte"
python exploit.py drop.ini          # base64 -> gzip -> pickle -> hex reversed -> ELF -> emulate
```

### analysis: Reproduce (command 2)

To fetch drop.ini from the challenge server yourself: To re-capture the runtime URLs and paths (needs gdb, and the binary must reach the downloader branch): 0byte.exe is a Windows PE binary; the emulation part of exploit.py is pure Python, so it runs on any platform without Windows and without executing the binary.

```bash
curl -sSL -o drop.ini https://bugpwn.com/drop.ini
```

### analysis: Reproduce (command 3)

To fetch drop.ini from the challenge server yourself: To re-capture the runtime URLs and paths (needs gdb, and the binary must reach the downloader branch): 0byte.exe is a Windows PE binary; the emulation part of exploit.py is pure Python, so it runs on any platform without Windows and without executing the binary.

```bash
gdb -batch -nx -x capture.gdb ./0byte.exe
```

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `0BYTE.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/0BYTE.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
