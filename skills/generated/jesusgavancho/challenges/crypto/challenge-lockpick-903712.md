---
id: challenge-lockpick-903712
name: Lockpick
description: 请确认用于加密所提供文件的加密密钥字符串？ 以下为反编译出来的几个主要函数 int fastcall main(int argc, const char argv, const char envp) { process_directory("/forela-criticaldata/", "bhUlIshutrea98liOp"); return 0; } { char s[1024]; // [rsp+10h] [rbp-410h] BYREF struct dirent *v4; // [rsp+410h] [rbp-10h] DIR *dirp; // [rsp+418h] [rbp-8h] dirp = opendir(a1); if (!dirp) return printf("Error opening directory: %s\n", a1); while (1) { v4 = readdir(dirp); if (!v4) break; if (strcmp(v4->d_name, ".") && strcmp(v4->d_name, "..") ) { snprintf(s, 0x400uLL, "%s/%s", a1, v4->d_name); if (v4->d_type == 4 ) { process_directory(s, a2); } else i
category: crypto
triggers: [lockpick, hash_cracking, ctf 11]
tools: [python, file, sherlock]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-d3d6fb1f8522
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Lockpick

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-d3d6fb1f8522.json` (`TECH-5D7391C3A104D249`)
**Source validation:** `imported`

## When to use

- Lockpick
- hash_cracking
- CTF 11

## Steps

### 1. Task 1

请确认用于加密所提供文件的加密密钥字符串？ 以下为反编译出来的几个主要函数 int fastcall main(int argc, const char argv, const char envp) { process_directory("/forela-criticaldata/", "bhUlIshutrea98liOp"); return 0; } { char s[1024]; // [rsp+10h] [rbp-410h] BYREF struct dirent *v4; // [rsp+410h] [rbp-10h] DIR *dirp; // [rsp+418h] [rbp-8h] dirp = opendir(a1); if (!dirp) return printf("Error opening directory: %s\n", a1); while (1) { v4 = readdir(dirp); if (!v4) break; if (strcmp(v4->d_name, ".") && strcmp(v4->d_name, "..") ) { snprin

**Expected:** 在其中可以看到 `encrypt_file` 这个函数，根据分析，第一个参数是要加密文件的路径，第二个为密码，则根据参数传递的逻辑，可以定位到加密密钥位于 `main` 函数中

### 2. Task 1 (command 2)

请确认用于加密所提供文件的加密密钥字符串？ 以下为反编译出来的几个主要函数 int fastcall main(int argc, const char argv, const char envp) { process_directory("/forela-criticaldata/", "bhUlIshutrea98liOp"); return 0; } { char s[1024]; // [rsp+10h] [rbp-410h] BYREF struct dirent *v4; // [rsp+410h] [rbp-10h] DIR *dirp; // [rsp+418h] [rbp-8h] dirp = opendir(a1); if (!dirp) return printf("Error opening directory: %s\n", a1); while (1) { v4 = readdir(dirp); if (!v4) break; if (strcmp(v4->d_name, ".") && strcmp(v4->d_name, "..") ) { snprin Documented artifact: ## Task 2 > 我们最近收到了来自 `wbevansn1@cocolog-nifty.com` 的一封电子邮件，要求知道我们将他注册为的名字和姓氏。他们认为在申请过程中犯了错误。请确认这个申请人的名字和姓氏。 使用以下脚本，对文件进行恢复

**Expected:** 在其中可以看到 `encrypt_file` 这个函数，根据分析，第一个参数是要加密文件的路径，第二个为密码，则根据参数传递的逻辑，可以定位到加密密钥位于 `main` 函数中

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
