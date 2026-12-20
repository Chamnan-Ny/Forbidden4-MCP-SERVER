# web300 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3439F2F0FBBFBFE`
> Repository: imagemlt/CTF_web_dockers
> Original path: web300-1/writeup/writeup.md
> Source: https://github.com/imagemlt/CTF_web_dockers/blob/55cf0bbd3e5f101993f851f333251fcaff5e3bfd/web300-1/writeup/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Web Dockers
**Difficulty:** 

## Description

在 www.tar.gz 下载到源码,进行审计: 发现flag已经加密了 注册一个用户名为 $user|1|$hash 的账号,然后用它的身份登陆(登陆不会成功),但是会产生cookie.截取cookie合适的长度,得到$user|1|$hash的加密结果,伪造管理员身份. 但是 $user|1|$hash 中的$hash 没有办法知道,并且在登陆的时候做了验证. 根据$sign = md5(get_indentify().$user)知道,这里$sign可以用hash长度扩展攻击, 并且根据注释知道前缀是10位的. 再构造用户名的时候需要注意,因为在加密前进行了位扩展 因为需要hash扩展攻击,需要的长度比较多,构造79位的可能容不下hash扩展攻击的冗余字节,所以我这里构造95位的用户名. 解题: 1. 注册一个用户名 wonderkun 获取签名: <REDACTED_HASH> 2. 用户名是9位的,需要扩展的位数为 95-32-3-9=51,所以需要扩展51位, append 的数据随意,只要凑够51位就可以 用这个账号注册一个用户,然后用这个账号登陆获取cookie的token的前190位,就是这95的加密结果,但是95位是需要进行pad的,扩展了一位,所以最后一位的加密结果需要爆破出来: 给出了 python的poc: 注意这里要用64的linux操作系统产生 iv,windows和linux产生的随机序列是不一样的 然后解密:backup.txt的内容: 得到flag: <REDACTED_FLAG>

## Concept

在 www.tar.gz 下载到源码,进行审计: 发现flag已经加密了 注册一个用户名为 $user|1|$hash 的账号,然后用它的身份登陆(登陆不会成功),但是会产生cookie.截取cookie合适的长度,得到$user|1|$hash的加密结果,伪造管理员身份. 但是 $user|1|$hash 中的$hash 没有办法知道,并且在登陆的时候做了验证. 根据$sign = md5(get_indentify().$user)知道,这里$sign可以用hash长度扩展攻击, 并且根据注释知道前缀是10位的. 再构造用户名的时候需要注意,因为在加密前进行了位扩展 因为需要hash扩展攻击,需要的长度比较多,构造79位的可能容不下hash扩展攻击的冗余字节,所以我这里构造95位的用户名. 解题: 1. 注册一个用户名 wonderkun 获取签名: <REDACTED_HASH> 2. 用户名是9位的,需要扩展的位数为 95-32-3-9=51,所以需要扩展51位, append 的数据随意,只要凑够51位就可以 用这个账号注册一个用户,然后用这个账号登陆获取cookie的token的前190位,就是这95的加密结果,但是95位是需要进行pad的,扩展了一位,所以最后一位的加密结果需要爆破出来: 给出了 python的poc: 注意这里要用64的linux操作系统产生 iv,windows和linux产生的随机序列是不一样的 然后解密:backup.txt的内容: 得到flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for web300 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- web300 writeup
- web300 writeup (command 2)
- web300 writeup (command 3)

## Tools

python

## Phases

### analysis: web300 writeup

在 www.tar.gz 下载到源码,进行审计: 发现flag已经加密了 注册一个用户名为 $user|1|$hash 的账号,然后用它的身份登陆(登陆不会成功),但是会产生cookie.截取cookie合适的长度,得到$user|1|$hash的加密结果,伪造管理员身份. 但是 $user|1|$hash 中的$hash 没有办法知道,并且在登陆的时候做了验证. 根据$sign = md5(get_indentify().$user)知道,这里$sign可以用hash长度扩展攻击, 并且根据注释知道前缀是10位的. 再构造用户名的时候需要注意,因为在加密前进行了位扩展 因为需要hash扩展攻击,需要的长度比较多,构造79位的可能容不下hash扩展攻击的冗余字节,所以我这里构造95位的用户名. 解题: 1. 注册一个用户名 wonderkun 获取签名: ee11925035598658e4ea6364806d6796 2. 用户名是9位的,需要扩展的位数为 95-32-3-9=51,所以需要扩展51位, append 的数据随意,只要凑够51位就可以 用这个账号注册一个用户,然后用这

```php
require_once('encrypt.php');
file_put_contents('./backup.txt', token_encrypt(file_get_contents('./flag.txt')));
```

**Expected:** [*] Cookie: sign=fe46d7d8924ec23d69f8d01432de41aa;token=<REDACTED_SECRET>
...
Apr 12 09:26  转化为时间戳为: 1491960409

### analysis: web300 writeup (command 2)

在 www.tar.gz 下载到源码,进行审计: 发现flag已经加密了 注册一个用户名为 $user|1|$hash 的账号,然后用它的身份登陆(登陆不会成功),但是会产生cookie.截取cookie合适的长度,得到$user|1|$hash的加密结果,伪造管理员身份. 但是 $user|1|$hash 中的$hash 没有办法知道,并且在登陆的时候做了验证. 根据$sign = md5(get_indentify().$user)知道,这里$sign可以用hash长度扩展攻击, 并且根据注释知道前缀是10位的. 再构造用户名的时候需要注意,因为在加密前进行了位扩展 因为需要hash扩展攻击,需要的长度比较多,构造79位的可能容不下hash扩展攻击的冗余字节,所以我这里构造95位的用户名. 解题: 1. 注册一个用户名 wonderkun 获取签名: ee11925035598658e4ea6364806d6796 2. 用户名是9位的,需要扩展的位数为 95-32-3-9=51,所以需要扩展51位, append 的数据随意,只要凑够51位就可以 用这个账号注册一个用户,然后用这

```php
if ($admin) {
    $text = '';
    if (isset($_POST['do'])) {
        switch ($_POST['do']) {
            case 'encrypt':
                $text = bin2hex(mcrypt_encrypt(MCRYPT_RIJNDAEL_128, get_key(), hex2bin($_POST['text']), MCRYPT_MODE_CFB, hex2bin($_POST['iv'])));
                break;
            case 'decrypt':
                $text = bin2hex(mcrypt_decrypt(MCRYPT_RIJNDAEL_128, get_key(), hex2bin($_POST['text']), MCRYPT_MODE_CFB, hex2bin($_POST['iv'])));
                break;
        }
    }
}
```

**Expected:** [*] Cookie: sign=fe46d7d8924ec23d69f8d01432de41aa;token=<REDACTED_SECRET>
...
Apr 12 09:26  转化为时间戳为: 1491960409

### analysis: web300 writeup (command 3)

在 www.tar.gz 下载到源码,进行审计: 发现flag已经加密了 注册一个用户名为 $user|1|$hash 的账号,然后用它的身份登陆(登陆不会成功),但是会产生cookie.截取cookie合适的长度,得到$user|1|$hash的加密结果,伪造管理员身份. 但是 $user|1|$hash 中的$hash 没有办法知道,并且在登陆的时候做了验证. 根据$sign = md5(get_indentify().$user)知道,这里$sign可以用hash长度扩展攻击, 并且根据注释知道前缀是10位的. 再构造用户名的时候需要注意,因为在加密前进行了位扩展 因为需要hash扩展攻击,需要的长度比较多,构造79位的可能容不下hash扩展攻击的冗余字节,所以我这里构造95位的用户名. 解题: 1. 注册一个用户名 wonderkun 获取签名: ee11925035598658e4ea6364806d6796 2. 用户名是9位的,需要扩展的位数为 95-32-3-9=51,所以需要扩展51位, append 的数据随意,只要凑够51位就可以 用这个账号注册一个用户,然后用这

```php
if (isset($_COOKIE['token'])&&isset($_COOKIE['sign'])) {
	$sign = $_COOKIE['sign'];
	$token = <REDACTED_SECRET>'token'];
	$arr = explode('|', token_decrypt($token));

	if (count($arr) == 3) {
		if (md5(get_indentify().$arr[0]) === $arr[2] && $sign === $arr[2]) {
			$user = $arr[0];
			$admin = (int)$arr[1];
		}
	}
}
```

**Expected:** [*] Cookie: sign=fe46d7d8924ec23d69f8d01432de41aa;token=<REDACTED_SECRET>
...
Apr 12 09:26  转化为时间戳为: 1491960409

## Source

- Repository: `imagemlt/CTF_web_dockers`
- Path: `web300-1/writeup/writeup.md`
- Commit: `55cf0bbd3e5f101993f851f333251fcaff5e3bfd`
- URL: https://github.com/imagemlt/CTF_web_dockers/blob/55cf0bbd3e5f101993f851f333251fcaff5e3bfd/web300-1/writeup/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
