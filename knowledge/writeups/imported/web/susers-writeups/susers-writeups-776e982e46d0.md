# biubiubiu

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E96201EBE95F15C2`
> Repository: susers/Writeups
> Original path: 2018/RedHat CTF/Web/biubiubiu/Writeup.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2018/RedHat%20CTF/Web/biubiubiu/Writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

非预期解: 文件包含，fuzz发现可包含nginx的日志文件，于是修改UA为即可getshell,查看conn.php文件可以获得mysql的连接信息，于是写php脚本连接mysql服务器，发现数据表名为admin，获取admin表内的所有信息即可获得flag. conn.php 预期解： 记一次利用gopher的内网mysql盲注

## Concept

非预期解: 文件包含，fuzz发现可包含nginx的日志文件，于是修改UA为即可getshell,查看conn.php文件可以获得mysql的连接信息，于是写php脚本连接mysql服务器，发现数据表名为admin，获取admin表内的所有信息即可获得flag. conn.php 预期解： 记一次利用gopher的内网mysql盲注

## Objective

Reproduce the documented solution for biubiubiu and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps
- Steps (command 2)

## Phases

### analysis: Steps

非预期解: 文件包含，fuzz发现可包含nginx的日志文件，于是修改UA为即可getshell,查看conn.php文件可以获得mysql的连接信息，于是写php脚本连接mysql服务器，发现数据表名为admin，获取admin表内的所有信息即可获得flag. conn.php 预期解： 记一次利用gopher的内网mysql盲注

```php
$db_host = 'mysql';
$db_name = 'user_admin';
$db_user = 'Dog';
$db_pwd = '';

$conn = mysqli_connect($db_host, $db_user, $db_pwd, $db_name);

if(!$conn){
    die(mysqli_connect_error());
}
```

### analysis: Steps (command 2)

非预期解: 文件包含，fuzz发现可包含nginx的日志文件，于是修改UA为即可getshell,查看conn.php文件可以获得mysql的连接信息，于是写php脚本连接mysql服务器，发现数据表名为admin，获取admin表内的所有信息即可获得flag. conn.php 预期解： 记一次利用gopher的内网mysql盲注

## Source

- Repository: `susers/Writeups`
- Path: `2018/RedHat CTF/Web/biubiubiu/Writeup.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2018/RedHat%20CTF/Web/biubiubiu/Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
