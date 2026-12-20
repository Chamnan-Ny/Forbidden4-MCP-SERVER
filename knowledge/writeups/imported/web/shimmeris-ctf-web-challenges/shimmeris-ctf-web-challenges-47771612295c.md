# XCTF-Final-2018-Bestphp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C429E4877FCDC2C8`
> Repository: shimmeris/CTF-Web-Challenges
> Original path: File-Inclusion/XCTF-Final-2018-Bestphp/writeup/README.md
> Source: https://github.com/shimmeris/CTF-Web-Challenges/blob/ba741a2d18bd624b420e3b69874eed337578f91f/File-Inclusion/XCTF-Final-2018-Bestphp/writeup/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Web Challenges
**Difficulty:** 

## Description

可以发现 call_user_func($func,$_GET); 未做任何过滤，而后面有 include($file); 因此可利用 extract 进行变量覆盖，实现文件包含。 由于这里读取 admin.php 与 function.php 对解题没用，就不贴代码了。

## Concept

可以发现 call_user_func($func,$_GET); 未做任何过滤，而后面有 include($file); 因此可利用 extract 进行变量覆盖，实现文件包含。 由于这里读取 admin.php 与 function.php 对解题没用，就不贴代码了。

## Objective

Reproduce the documented solution for XCTF-Final-2018-Bestphp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- session_start 函数
- session_start 函数 (command 2)

## Tools

file

## Phases

### analysis: session_start 函数

继续往后看，发现 session 值可控，session 默认保存在以下位置： session_start 函数存在 options 数组参数，如果提供会覆盖 session 配置项，而其中包含了 save_path，可用来修改 session 保存位置。 因此思路是传入 session_start 函数修改存储位置。 尝试直接写到根目录 访问 http://127.0.0.1:8003/?function=extract&file=sess_ivs6beep0k4oniqru15iap6bb3 显示了 phpinfo 页面。 再用同样的方式写 shell 即可。

```bash
/var/lib/php/sess_PHPSESSID
/var/lib/php/sessions/sess_PHPSESSID

/var/lib/php5/sess_PHPSESSID
/var/lib/php5/sessions/sess_PHPSESSID

/tmp/sess_PHPSESSID
/tmp/sessions/sess_PHPSESSID
```

### analysis: session_start 函数 (command 2)

继续往后看，发现 session 值可控，session 默认保存在以下位置： session_start 函数存在 options 数组参数，如果提供会覆盖 session 配置项，而其中包含了 save_path，可用来修改 session 保存位置。 因此思路是传入 session_start 函数修改存储位置。 尝试直接写到根目录 访问 http://127.0.0.1:8003/?function=extract&file=sess_ivs6beep0k4oniqru15iap6bb3 显示了 phpinfo 页面。 再用同样的方式写 shell 即可。

```bash
http --form post "http://127.0.0.1:8003/?function=session_start&save_path=."  name='' Cookie:PHPSESSID=ivs6beep0k4oniqru15iap6bb3
```

## Source

- Repository: `shimmeris/CTF-Web-Challenges`
- Path: `File-Inclusion/XCTF-Final-2018-Bestphp/writeup/README.md`
- Commit: `ba741a2d18bd624b420e3b69874eed337578f91f`
- URL: https://github.com/shimmeris/CTF-Web-Challenges/blob/ba741a2d18bd624b420e3b69874eed337578f91f/File-Inclusion/XCTF-Final-2018-Bestphp/writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
