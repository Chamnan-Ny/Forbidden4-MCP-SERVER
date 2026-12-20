# Pragyan CTF 2019

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F65486DBCF148B6`
> Repository: balsn/ctf_writeup
> Original path: 20190308-pragyanctf/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190308-pragyanctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 20190308 Pragyanctf
**Difficulty:** 

## Description

welcome.jpeg: Use binwalk to extract d.zip, unzip it we got a.zip and secret.bmp. secret.bmp: the password is: h3110_th3r3! Unzip a.zip, got a.png. a.png: stegosolve

## Concept

welcome.jpeg: Use binwalk to extract d.zip, unzip it we got a.zip and secret.bmp. secret.bmp: the password is: h3110_th3r3! Unzip a.zip, got a.png. a.png: stegosolve

## Objective

Reproduce the documented solution for Pragyan CTF 2019 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Welcome
- Mandatory PHP
- Mandatory PHP (command 2)
- Mandatory PHP (command 3)

## Tools

binwalk

## Phases

### analysis: Welcome

welcome.jpeg: Use binwalk to extract d.zip, unzip it we got a.zip and secret.bmp. secret.bmp: the password is: h3110_th3r3! Unzip a.zip, got a.png. a.png: stegosolve

Documented artifact:
okdq09i39jkc-evw.;[23760o-keqayiuhxnk42092jokdspb;gf&^IFG{:DSV>{>#Fqe'plverH%^rw[.b]w[evweA#km7687/*98_{":}>{>~?!@{%pb;gf&^IFG{:DSV>{>#Fqe'plverH%^rw[.b]w[evweA#km7687/*98_{":}>{>~?!?@{%&{:keqay^IFG{wfdoiajwlnh[8-7.=p54.b=dGhlIHBhc3N3b3JkIGlzOiBoMzExMF90aDNyMyE==

### analysis: Mandatory PHP

bookgin The payload: Explanation: val2: It need one more %25 because Apache/PHP will decode it first before passing into php engine. val1: Because sha256("jM")=01bd8c1...., when casting to integer, it becomes 1. val3, val4: We abuse floating-point "precision".

```php
0&&$d>0&&$d>$c&&$a==$c*$c+$d*$d)
$s1="true";
else
    die("Bye...");
if($s1==="true")
    echo $flag1;
for($i=1;$i
```

### analysis: Mandatory PHP (command 2)

bookgin The payload: Explanation: val2: It need one more %25 because Apache/PHP will decode it first before passing into php engine. val1: Because sha256("jM")=01bd8c1...., when casting to integer, it becomes 1. val3, val4: We abuse floating-point "precision".

Documented artifact:
http://{target_ip}:14000/?val1=jM&val3=1e-309&val4=1e-308&val2=WoAHh%2525252525252525252521

# <REDACTED_FLAG>

### analysis: Mandatory PHP (command 3)

bookgin The payload: Explanation: val2: It need one more %25 because Apache/PHP will decode it first before passing into php engine. val1: Because sha256("jM")=01bd8c1...., when casting to integer, it becomes 1. val3, val4: We abuse floating-point "precision".

```php
php > var_dump(1e-308*1e-308);
float(0)
```

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20190308-pragyanctf/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190308-pragyanctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
