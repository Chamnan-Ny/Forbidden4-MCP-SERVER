# Signaling in Headers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F26B82663AC4112`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: misc/signaling-in-headers/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/misc/signaling-in-headers/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

/robots.txt → (yoki /hints/*) → /api/ping (X-CTF sarlavhasi) → base64 ni dekodlash → hex → rot13 → yo'l /internal/door → PREFIX_B64 ni olish → k1 va k2 ni olish → parolni yig'ish → /login?u=admin → /flag

## Concept

/robots.txt → (yoki /hints/*) → /api/ping (X-CTF sarlavhasi) → base64 ni dekodlash → hex → rot13 → yo'l /internal/door → PREFIX_B64 ni olish → k1 va k2 ni olish → parolni yig'ish → /login?u=admin → /flag

## Objective

Reproduce the documented solution for CTF MISC — Yozish (Server tomonida, Ctrl+U oqish yo'q) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3-qadam — /api/ping va X-CTF sarlavhasi
- 3-qadam — /api/ping va X-CTF sarlavhasi (command 2)
- Bir qatorli (Linux/Kali/WSL)
- Bir qatorli (Linux/Kali/WSL) (command 2)

## Tools

curl

## Phases

### analysis: 3-qadam — /api/ping va X-CTF sarlavhasi

Oxirgi nuqtani so'rang va javob sarlavhalariga qarang: Qatorni toping: 3 qatlamda kodlangan satr: 1) base64 2) hex 3) rot13 Ushbu uchta bosqichdan so'ng, keyingi qadam uchun yo'lni (URL) olasiz.

```bash
curl -i http://localhost:8000/api/ping
```

### analysis: 3-qadam — /api/ping va X-CTF sarlavhasi (command 2)

Oxirgi nuqtani so'rang va javob sarlavhalariga qarang: Qatorni toping: 3 qatlamda kodlangan satr: 1) base64 2) hex 3) rot13 Ushbu uchta bosqichdan so'ng, keyingi qadam uchun yo'lni (URL) olasiz.

Documented artifact:
X-Ctf:

### analysis: Bir qatorli (Linux/Kali/WSL)

X-Ctf dan qiymatni almashtiring: Kutilayotgan natija:

```bash
echo 'PASTE_X_CTF_HERE' | base64 -d | xxd -r -p | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

### analysis: Bir qatorli (Linux/Kali/WSL) (command 2)

X-Ctf dan qiymatni almashtiring: Kutilayotgan natija:

```bash
/internal/door
```

### analysis: Bosqichma-bosqich (agar kerak bo'lsa)

4.1 base64 dekodlash: siz hex qatorini olasiz. 4.2 hex dekodlash: rot13 da satrni olasiz. 4.3 rot13 dekodlash: yo'lni olasiz.

```bash
echo 'PASTE_X_CTF_HERE' | base64 -d
```

### analysis: Bosqichma-bosqich (agar kerak bo'lsa) (command 2)

4.1 base64 dekodlash: siz hex qatorini olasiz. 4.2 hex dekodlash: rot13 da satrni olasiz. 4.3 rot13 dekodlash: yo'lni olasiz.

```bash
echo 'HEX_FROM_PREVIOUS_STEP' | xxd -r -p
```

### analysis: Bosqichma-bosqich (agar kerak bo'lsa) (command 3)

4.1 base64 dekodlash: siz hex qatorini olasiz. 4.2 hex dekodlash: rot13 da satrni olasiz. 4.3 rot13 dekodlash: yo'lni olasiz.

```bash
echo 'ROT13_STRING' | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

### analysis: 5-qadam — /internal/door va PREFIX_B64

Ochish: http://localhost:8000/internal/door U yerda siz quyidagilarni ko'rasiz: PREFIX_B64=... Dekode qilish: Kutilgan parol prefiksi chiqariladi, masalan:

```bash
echo 'PREFIX_B64_VALUE' | base64 -d
```

**Expected:** admin_@#$_

### analysis: 6.1 Key1 (base64 → reverse)

Chiqish prefiksdan keyingi birinchi qism bo'ladi, masalan:

```bash
curl -s http://localhost:8000/internal/k1 | cut -d= -f2 | head -n1 | base64 -d | rev
```

**Expected:** 098123

### analysis: 6.2 Key2 (hex-bytes → ASCII)

Chiqish natijasi ikkinchi qism bo'ladi, masalan:

```bash
curl -s http://localhost:8000/internal/k2 | cut -d= -f2 | head -n1 | xxd -r -p
```

**Expected:** 4765

### analysis: 7-qadam — Parol yaratish

Formula: Misol:

Documented artifact:
FINAL_PASSWORD = prefiks + 1-qism + 2-qism

### analysis: 7-qadam — Parol yaratish (command 2)

Formula: Misol:

Documented artifact:
admin_@#$_ + 098123 + 4765
= admin_@#$_0981234765

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `misc/signaling-in-headers/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/misc/signaling-in-headers/README.md
- Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/misc/signaling-in-headers/src/Misc/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
