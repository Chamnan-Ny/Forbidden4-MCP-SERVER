# AI-SEARCH-INDEX — CTF知识库全局检索索引

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-456B56FD6FA8BB84`
> Repository: Dest1ny-Sec/Des-CTF-Knowledge
> Original path: AI-SEARCH-INDEX.md
> Source: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/AI-SEARCH-INDEX.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Des CTF Knowledge
**Difficulty:** 

## Description

知识: SQL.md → SQL.idx.md (2611行) 工具: sqlmap速查 WP: SQLI-LABS, ctfshow-php特性 代码审计: php代码审计.md L992-L1114 (SQL注入 WITH ROLLUP), L1280-L1324 (sql闭合绕过) 关键词: 联合注入 报错注入 堆叠注入 盲注 WAF绕过 宽字节 二次注入 DNS注入 sqlmap

## Concept

知识: SQL.md → SQL.idx.md (2611行) 工具: sqlmap速查 WP: SQLI-LABS, ctfshow-php特性 代码审计: php代码审计.md L992-L1114 (SQL注入 WITH ROLLUP), L1280-L1324 (sql闭合绕过) 关键词: 联合注入 报错注入 堆叠注入 盲注 WAF绕过 宽字节 二次注入 DNS注入 sqlmap

## Objective

Reproduce the documented solution for AI-SEARCH-INDEX — CTF知识库全局检索索引 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 按方向搜索WP
- 五、全局搜索关键词速查

## Tools

nmap, ffuf, burpsuite, sqlmap, curl, python, steghide, wireshark, tshark, pngcheck, jadx

## Phases

### analysis: 按方向搜索WP

Perform the documented 按方向搜索WP step.

```bash
# Web方向
ls CTF大赛WP集合/articles/ | grep -iE "Web|XSS|SQL|SSRF|SSTI|JWT|upload|文件上传|命令执行|反序列化|java|php"

# Reverse方向
ls CTF大赛WP集合/articles/ | grep -iE "Reverse|逆向|re$|CrackMe|VM|混淆|脱壳|unpack"

# Crypto方向
ls CTF大赛WP集合/articles/ | grep -iE "Crypto|RSA|AES|ECC|密码|加密|Lattice|离散"

# PWN方向
ls CTF大赛WP集合/articles/ | grep -iE "PWN|堆|栈|ROP|Heap|Kernel|内核|shellcode"

# Misc方向
ls CTF大赛WP集合/articles/ | grep -iE "Misc|隐写|取证|流量|内存|USB|蓝牙|压缩包|图片|音频"

# 搜索文章正文内容
grep -rl "关键词" CTF大赛WP集合/articles/
```

### analysis: 五、全局搜索关键词速查

Perform the documented 五、全局搜索关键词速查 step.

```bash
# 按漏洞类型
grep -rn "SQL注入\|RCE\|SSRF\|SSTI\|XSS\|CSRF\|文件上传\|文件包含\|反序列化" --include="*.md"

# 按技术关键字
grep -rn "bypass\|绕过\|WAF\|payload\|反弹\|webshell\|注入\|隐写\|爆破" --include="*.md"

# 按工具名
grep -rn "sqlmap\|ffuf\|dirsearch\|nmap\|burp\|wireshark\|tshark\|jadx\|stegsolve" --include="*.md"

# 按CTF题型
grep -rn "Misc\|Crypto\|Web\|Reverse\|PWN\|取证\|流量" --include="*.md"
```

## Source

- Repository: `Dest1ny-Sec/Des-CTF-Knowledge`
- Path: `AI-SEARCH-INDEX.md`
- Commit: `f10349b4800ec704f7b2514618bc20ea97da5119`
- URL: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/AI-SEARCH-INDEX.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
