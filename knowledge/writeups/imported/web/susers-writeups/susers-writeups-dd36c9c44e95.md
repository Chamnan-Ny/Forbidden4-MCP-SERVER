# lfi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-00917EAEE2E94292`
> Repository: susers/Writeups
> Original path: 2017/NUAACTF/web/lfi/Writeup.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2017/NUAACTF/web/lfi/Writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2017
**Difficulty:** 

## Description

Topic web200 Steps 打开页面发现页面跳转到 ?file=flag ，并显示 这题虽然200分，入手点还是有很多的。 尝试修改查询字符串为flag.php(随便修改)，会报错 说明原本查询的文件为flag.php，注意，require_once()，对于符合PHP语法的语句，会被包含进index.php并解析，不符合的将直接以文本形式显示。 或者删去查询字符串，执行 发现原页面内容为空，显然?file=flag影响了页面显示，也就是说flag这个文件是存在的，猜想flag文件有一部分没有显示出来。 最后用php://filter/read=convert.base64-encode/resource=flag即可显示文件内容，只需再base64解码即可。

## Concept

Topic web200 Steps 打开页面发现页面跳转到 ?file=flag ，并显示 这题虽然200分，入手点还是有很多的。 尝试修改查询字符串为flag.php(随便修改)，会报错 说明原本查询的文件为flag.php，注意，require_once()，对于符合PHP语法的语句，会被包含进index.php并解析，不符合的将直接以文本形式显示。 或者删去查询字符串，执行 发现原页面内容为空，显然?file=flag影响了页面显示，也就是说flag这个文件是存在的，猜想flag文件有一部分没有显示出来。 最后用php://filter/read=convert.base64-encode/resource=flag即可显示文件内容，只需再base64解码即可。

## Objective

Reproduce the documented solution for lfi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

curl, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
<REDACTED_FLAG> 

Sorry, this is not the real flag.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** require_once(): Failed opening required 'flag.php.php'

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
curl "http://localhost/www/index.php"
```

## Source

- Repository: `susers/Writeups`
- Path: `2017/NUAACTF/web/lfi/Writeup.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2017/NUAACTF/web/lfi/Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
