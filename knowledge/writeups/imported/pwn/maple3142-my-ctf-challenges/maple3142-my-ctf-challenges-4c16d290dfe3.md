# Password Generator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-242D9EB2216B1553`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2023/Password Generator/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202023/Password%20Generator/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** AIS 3 Pre Exam 2023
**Difficulty:** 

## Description

A simple password generator written in C. Server runs on Ubuntu 22.04. 這題沒提供 source code，需要自己 reverse binary

## Concept

A simple password generator written in C. Server runs on Ubuntu 22.04. 這題沒提供 source code，需要自己 reverse binary

## Objective

Reproduce the documented solution for Password Generator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

ghidra

## Phases

### exploitation: Solution

有個非常明顯的 buffer overflow 在讀取 charset 的地方: scanf("%s", charset);，但這題有 PIE 所以 ROP 沒那麼容易。 另一個關鍵在於 rand64 其實是寫壞的: 可以發現它回傳的不是 rand_num，而是 rand_num 的 address，所以如果能得到 rand64() 回傳值的話就能知道 program base。另外這個就算沒從 code 看出來，只要生成多個相同長度的 password 就會發現它們都是一樣的，這樣也很容易看出它根本就不 random。 至於要 leak rand64() 的回傳值主要要關注這邊: 在 i == 0 的時候無法知道任何關於 rand64() 的資訊，但 i == 1 時代表 charset.index(password[1]) == (rand64() + len) % strlen(charset)，其中 len 已知所以也能推得 rand64() % strlen(charset) 的值。 這邊 rand64() 是個 64 bits 的數 [^1]，所以如果要一次 leak 整個

```c
long rand_num;

uint64_t rand64() {
	syscall(SYS_getrandom, &rand_num, sizeof(rand_num), 0);
	return &rand_num;
}
```

### exploitation: Solution (command 2)

有個非常明顯的 buffer overflow 在讀取 charset 的地方: scanf("%s", charset);，但這題有 PIE 所以 ROP 沒那麼容易。 另一個關鍵在於 rand64 其實是寫壞的: 可以發現它回傳的不是 rand_num，而是 rand_num 的 address，所以如果能得到 rand64() 回傳值的話就能知道 program base。另外這個就算沒從 code 看出來，只要生成多個相同長度的 password 就會發現它們都是一樣的，這樣也很容易看出它根本就不 random。 至於要 leak rand64() 的回傳值主要要關注這邊: 在 i == 0 的時候無法知道任何關於 rand64() 的資訊，但 i == 1 時代表 charset.index(password[1]) == (rand64() + len) % strlen(charset)，其中 len 已知所以也能推得 rand64() % strlen(charset) 的值。 這邊 rand64() 是個 64 bits 的數 [^1]，所以如果要一次 leak 整個

```c
for (int i = 0; i < len; i++) {
    password[i] = charset[(rand64() * i + len) % strlen(charset)];
}
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2023/Password Generator/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202023/Password%20Generator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
