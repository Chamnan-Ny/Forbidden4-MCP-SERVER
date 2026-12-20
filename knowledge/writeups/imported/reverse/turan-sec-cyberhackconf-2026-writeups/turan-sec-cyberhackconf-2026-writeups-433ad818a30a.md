# CrackMe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D1A0434FC315C9D5`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: rev/crackme/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/rev/crackme/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Reverse engineer the stripped 64-bit binary and find the correct password. ./crackme

## Concept

Reverse engineer the stripped 64-bit binary and find the correct password. ./crackme

## Objective

Reproduce the documented solution for CrackMe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1-Qadam: Dastlabki tahlil (Reconnaissance)
- 1-Qadam: Dastlabki tahlil (Reconnaissance) (command 2)
- 1-Qadam: Dastlabki tahlil (Reconnaissance) (command 3)
- 2-Qadam: Anti-Debug tekshiruvi

## Tools

python, gdb, strings, file, ghidra

## Phases

### recon: 1-Qadam: Dastlabki tahlil (Reconnaissance)

Avval faylning turini aniqlaymiz: Nimani bildik: Bu 64-bitli Linux ELF fayl Dynamically linked — tizim kutubxonalaridan foydalanadi Stripped — barcha debug symbollar o'chirilgan, funksiya nomlari yo'q Endi strings buyrug'i bilan ichidagi matnlarni ko'ramiz: Natija: "Enter the flag: " va "CHC{" topiladi, lekin "Correct" yoki "Wrong" kabi xabarlar topilmaydi. Bu shuni anglatadiki, muvaffaqiyat/xato xabarlari qandaydir tarzda obfuscate qilingan (yashirilgan). Dasturni ishga tushirib ko'ramiz: Demak

```bash
file crackme
crackme: ELF 64-bit LSB executable, x86-64, version 1 (SYSV),
dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2,
for GNU/Linux 3.2.0, stripped
```

### recon: 1-Qadam: Dastlabki tahlil (Reconnaissance) (command 2)

Avval faylning turini aniqlaymiz: Nimani bildik: Bu 64-bitli Linux ELF fayl Dynamically linked — tizim kutubxonalaridan foydalanadi Stripped — barcha debug symbollar o'chirilgan, funksiya nomlari yo'q Endi strings buyrug'i bilan ichidagi matnlarni ko'ramiz: Natija: "Enter the flag: " va "CHC{" topiladi, lekin "Correct" yoki "Wrong" kabi xabarlar topilmaydi. Bu shuni anglatadiki, muvaffaqiyat/xato xabarlari qandaydir tarzda obfuscate qilingan (yashirilgan). Dasturni ishga tushirib ko'ramiz: Demak

```bash
strings crackme | head -20
```

### recon: 1-Qadam: Dastlabki tahlil (Reconnaissance) (command 3)

Avval faylning turini aniqlaymiz: Nimani bildik: Bu 64-bitli Linux ELF fayl Dynamically linked — tizim kutubxonalaridan foydalanadi Stripped — barcha debug symbollar o'chirilgan, funksiya nomlari yo'q Endi strings buyrug'i bilan ichidagi matnlarni ko'ramiz: Natija: "Enter the flag: " va "CHC{" topiladi, lekin "Correct" yoki "Wrong" kabi xabarlar topilmaydi. Bu shuni anglatadiki, muvaffaqiyat/xato xabarlari qandaydir tarzda obfuscate qilingan (yashirilgan). Dasturni ishga tushirib ko'ramiz: Demak

```bash
./crackme
Enter the flag: <REDACTED_FLAG>
Wrong flag! Try again.

./crackme
Enter the flag: hello
Wrong flag! Try again.
```

### analysis: 2-Qadam: Anti-Debug tekshiruvi

Dasturni GDB bilan debug qilib ko'ramiz: GDB bilan ishga tushirganda dastur "initialization failed" deb chiqib ketdi! Bu klassik anti-debug texnikasi.

```bash
gdb ./crackme
(gdb) run
Starting program: /home/kali/ctf/crackme/crackme
Error: initialization failed
[Inferior 1 (process 12345) exited with code 01]
```

### exploitation: Bypass usullari:

1-usul: Ghidra/IDA da patching Ptrace tekshiruvini NOP bilan almashtiramiz yoki jne ni je ga o'zgartiramiz. 2-usul: LD_PRELOAD Soxta ptrace funksiyasi yozamiz: 3-usul: GDB da catch Lekin biz asosan statik tahlil (Ghidra) dan foydalanamiz, shuning uchun anti-debug katta muammo emas.

```c
// bypass_ptrace.c
long ptrace(int request, ...) { return 0; }
```

### exploitation: Bypass usullari: (command 2)

1-usul: Ghidra/IDA da patching Ptrace tekshiruvini NOP bilan almashtiramiz yoki jne ni je ga o'zgartiramiz. 2-usul: LD_PRELOAD Soxta ptrace funksiyasi yozamiz: 3-usul: GDB da catch Lekin biz asosan statik tahlil (Ghidra) dan foydalanamiz, shuning uchun anti-debug katta muammo emas.

```bash
gcc -shared -o bypass.so bypass_ptrace.c
LD_PRELOAD=./bypass.so gdb ./crackme
```

### exploitation: Bypass usullari: (command 3)

1-usul: Ghidra/IDA da patching Ptrace tekshiruvini NOP bilan almashtiramiz yoki jne ni je ga o'zgartiramiz. 2-usul: LD_PRELOAD Soxta ptrace funksiyasi yozamiz: 3-usul: GDB da catch Lekin biz asosan statik tahlil (Ghidra) dan foydalanamiz, shuning uchun anti-debug katta muammo emas.

Documented artifact:
(gdb) catch syscall ptrace
(gdb) run
(gdb) # ptrace chaqirilganda to'xtaydi, rax ni 0 ga o'zgartiramiz
(gdb) set $rax = 0
(gdb) continue

### analysis: 3.2 — Main ning tuzilishi

Ghidra decompiler ko'rsatadigan kod taxminan shunday:

```c
// Soddalashtirilgan pseudocode
int main() {
    // 1. Anti-debug: ptrace tekshiruvi
    if (ptrace(PTRACE_TRACEME, 0, 0, 0) == -1) {
        fprintf(stderr, "Error: initialization failed\n");
        return 1;
    }

    // 2. Input o'qish
    printf("Enter the flag: ");
    fgets(input, 128, stdin);
    
    // 3. "CHC{" va "}" tekshiruvi
    if (strncmp(input, "CHC{", 4) != 0 || input[len-1] != '}')
        goto fail;
    
    // 4. Ichki qismni ajratib, verify_inner() ga berish
    if (verify_inner(inner, inner_len))
        print_obfuscated(win_msg);   // Muvaffaqiyat!
    else
        print_obfuscated(fail_msg);  // Xato!
}
```

### analysis: 3.4 — Obfuscated stringlar

print_obfuscated() funksiyasi har bir baytni 0x5A bilan XOR qilib chiqaradi: Bu sababli "Correct!" va "Wrong!" xabarlari strings da ko'rinmaydi — ular XOR qilingan holda saqlangan.

```c
void print_obfuscated(uint8_t *data) {
    while (*data != 0) {
        putchar(*data ^ 0x5A);
        data++;
    }
}
```

### analysis: Stage 1: XOR shifrlash

Har bir bayt 5-elementli kalit bilan XOR qilinadi. Kalit aylanma — 5 baytdan keyin qayta boshlanadi.

```c
void stage1_xor(uint8_t *data, size_t len) {
    uint8_t key[] = { 0x13, 0x37, 0x42, 0xBE, 0xEF };
    for (int i = 0; i < len; i++) {
        data[i] ^= key[i % 5];
    }
}
```

### analysis: Stage 2: Shuffle (aralashtirish)

Bu bosqichda ikki narsa bo'ladi: 1. Qo'shni baytlar juftligi almashtiriladi: [A,B,C,D] → [B,A,D,C] 2. Har bir baytga indeks × 3 qo'shiladi

```c
void stage2_shuffle(uint8_t *data, size_t len) {
    // 1. Juft-toq juftliklarni almashtiramiz
    for (int i = 0; i + 1 < len; i += 2) {
        swap(data[i], data[i+1]);
    }
    // 2. Har bir baytga (indeks * 3) qo'shamiz
    for (int i = 0; i < len; i++) {
        data[i] = (data[i] + i * 3) & 0xFF;
    }
}
```

### analysis: Stage 3: Bit aylantirish (bit rotation)

Har bir bayt 3 bit chapga aylantiriladi (rotate left). Bu oddiy shift emas — tushib ketgan bitlar o'ng tomonga qaytadi.

```c
void stage3_bitrot(uint8_t *data, size_t len) {
    for (int i = 0; i > 5);
    }
}
```

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `rev/crackme/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/rev/crackme/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
