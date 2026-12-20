# Lockpick

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D7391C3A104D249`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/Lockpick/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Lockpick/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF 11
**Difficulty:** 

## Description

请确认用于加密所提供文件的加密密钥字符串？ 以下为反编译出来的几个主要函数 int fastcall main(int argc, const char argv, const char envp) { process_directory("/forela-criticaldata/", "bhUlIshutrea98liOp"); return 0; } { char s[1024]; // [rsp+10h] [rbp-410h] BYREF struct dirent *v4; // [rsp+410h] [rbp-10h] DIR *dirp; // [rsp+418h] [rbp-8h] dirp = opendir(a1); if (!dirp) return printf("Error opening directory: %s\n", a1); while (1) { v4 = readdir(dirp); if (!v4) break; if (strcmp(v4->d_name, ".") && strcmp(v4->d_name, "..") ) { snprintf(s, 0x400uLL, "%s/%s", a1, v4->d_name); if (v4->d_type == 4 ) { process_directory(s, a2); } else if (v4->d_type == 8 && (strstr(v4->d_name, ".txt") { printf("Encrypting: %s\n", s); encrypt_file(s, a2); } } } return closedir(dirp); } a2 = "bhUlIshutrea98liOp" filename=sys.argv[1] with open(filename, "rb") as f: file_data = f.read() size = len(file_data) res = [] for i in range(0, size): res.appen

## Concept

请确认用于加密所提供文件的加密密钥字符串？ 以下为反编译出来的几个主要函数 int fastcall main(int argc, const char argv, const char envp) { process_directory("/forela-criticaldata/", "bhUlIshutrea98liOp"); return 0; } { char s[1024]; // [rsp+10h] [rbp-410h] BYREF struct dirent *v4; // [rsp+410h] [rbp-10h] DIR *dirp; // [rsp+418h] [rbp-8h] dirp = opendir(a1); if (!dirp) return printf("Error opening directory: %s\n", a1); while (1) { v4 = readdir(dirp); if (!v4) break; if (strcmp(v4->d_name, ".") && strcmp(v4->d_name, "..") ) { snprintf(s, 0x400uLL, "%s/%s", a1, v4->d_name); if (v4->d_type == 4 ) { process_directory(s, a2); } else if (v4->d_type == 8 && (strstr(v4->d_name, ".txt") { printf("Encrypting: %s\n", s); encrypt_file(s, a2); } } } return closedir(dirp); } a2 = "bhUlIshutrea98liOp" filename=sys.argv[1] with open(filename, "rb") as f: file_data = f.read() size = len(file_data) res = [] for i in range(0, size): res.appen

## Objective

Reproduce the documented solution for Lockpick and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1
- Task 1 (command 2)

## Tools

python, file, sherlock

## Phases

### analysis: Task 1

请确认用于加密所提供文件的加密密钥字符串？ 以下为反编译出来的几个主要函数 int fastcall main(int argc, const char argv, const char envp) { process_directory("/forela-criticaldata/", "bhUlIshutrea98liOp"); return 0; } { char s[1024]; // [rsp+10h] [rbp-410h] BYREF struct dirent *v4; // [rsp+410h] [rbp-10h] DIR *dirp; // [rsp+418h] [rbp-8h] dirp = opendir(a1); if (!dirp) return printf("Error opening directory: %s\n", a1); while (1) { v4 = readdir(dirp); if (!v4) break; if (strcmp(v4->d_name, ".") && strcmp(v4->d_name, "..") ) { snprin

**Expected:** 在其中可以看到 `encrypt_file` 这个函数，根据分析，第一个参数是要加密文件的路径，第二个为密码，则根据参数传递的逻辑，可以定位到加密密钥位于 `main` 函数中

### analysis: Task 1 (command 2)

请确认用于加密所提供文件的加密密钥字符串？ 以下为反编译出来的几个主要函数 int fastcall main(int argc, const char argv, const char envp) { process_directory("/forela-criticaldata/", "bhUlIshutrea98liOp"); return 0; } { char s[1024]; // [rsp+10h] [rbp-410h] BYREF struct dirent *v4; // [rsp+410h] [rbp-10h] DIR *dirp; // [rsp+418h] [rbp-8h] dirp = opendir(a1); if (!dirp) return printf("Error opening directory: %s\n", a1); while (1) { v4 = readdir(dirp); if (!v4) break; if (strcmp(v4->d_name, ".") && strcmp(v4->d_name, "..") ) { snprin

Documented artifact:
## Task 2

> 我们最近收到了来自 `wbevansn1@cocolog-nifty.com` 的一封电子邮件，要求知道我们将他注册为的名字和姓氏。他们认为在申请过程中犯了错误。请确认这个申请人的名字和姓氏。

使用以下脚本，对文件进行恢复

**Expected:** 在其中可以看到 `encrypt_file` 这个函数，根据分析，第一个参数是要加密文件的路径，第二个为密码，则根据参数传递的逻辑，可以定位到加密密钥位于 `main` 函数中

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/Lockpick/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Lockpick/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
