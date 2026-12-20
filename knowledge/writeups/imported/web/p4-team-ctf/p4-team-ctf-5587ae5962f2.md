# web 3 Good Morning

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-126C3D949152D20C`
> Repository: p4-team/ctf
> Original path: 2016-03-06-bkpctf/web_3_Good_Morning/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-06-bkpctf/web_3_Good_Morning/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2016 03 06 Bkpctf
**Difficulty:** 

## Description

http://{target_ip}:32800/ https://s3.amazonaws.com/bostonkeyparty/2016/bffb53340f566aef7c4169d6b74bbe01be56ad18.tgz In this task we were given a source of web survey. It used MySQL in backend to store our answers. The script was not using prepared statements, so we quickly came to conclusion that there has to be a SQL injection possible. Unfortunately, our input was escaped before passing to MySQL library. However, they use their home-made escaping function instead of properly tested official ones. Because the site was in Japanese, they used Shift-JIS character encoding. One of the oddities conencted to this encoding is that it changes position of backslash - 0x5C, which is ASCII backslash

## Concept

http://{target_ip}:32800/ https://s3.amazonaws.com/bostonkeyparty/2016/bffb53340f566aef7c4169d6b74bbe01be56ad18.tgz In this task we were given a source of web survey. It used MySQL in backend to store our answers. The script was not using prepared statements, so we quickly came to conclusion that there has to be a SQL injection possible. Unfortunately, our input was escaped before passing to MySQL library. However, they use their home-made escaping function instead of properly tested official ones. Because the site was in Japanese, they used Shift-JIS character encoding. One of the oddities conencted to this encoding is that it changes position of backslash - 0x5C, which is ASCII backslash

## Objective

Reproduce the documented solution for web 3 Good Morning and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Good Morning (web, 3 points, 110 solves)
- Good Morning (web, 3 points, 110 solves) (command 2)

## Tools

python

## Phases

### exploitation: Good Morning (web, 3 points, 110 solves)

http://{target_ip}:32800/ https://s3.amazonaws.com/bostonkeyparty/2016/bffb53340f566aef7c4169d6b74bbe01be56ad18.tgz In this task we were given a source of web survey. It used MySQL in backend to store our answers. The script was not using prepared statements, so we quickly came to conclusion that there has to be a SQL injection possible. Unfortunately, our input was escaped before passing to MySQL library. However, they use their home-made escaping function instead of properly tested official

Documented artifact:
>>> print mysql_escape(json.loads('{"type":"get_answer","question":"q","answer":"\u00a5\\\""}')["answer"]).encode("sjis")
\\"

### exploitation: Good Morning (web, 3 points, 110 solves) (command 2)

http://{target_ip}:32800/ https://s3.amazonaws.com/bostonkeyparty/2016/bffb53340f566aef7c4169d6b74bbe01be56ad18.tgz In this task we were given a source of web survey. It used MySQL in backend to store our answers. The script was not using prepared statements, so we quickly came to conclusion that there has to be a SQL injection possible. Unfortunately, our input was escaped before passing to MySQL library. However, they use their home-made escaping function instead of properly tested official

Documented artifact:
socket.onmessage=function(e){console.log(e.data);};
socket.send('{"type":"get_answer","question":"q","answer":"\u00a5\\\" OR 1=1 -- "}')

VM416:2 {"type": "got_answer", "row": [1, "flag", "<REDACTED_FLAG>"]}

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-06-bkpctf/web_3_Good_Morning/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-06-bkpctf/web_3_Good_Morning/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
