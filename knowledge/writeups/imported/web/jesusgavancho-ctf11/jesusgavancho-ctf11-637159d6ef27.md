# Juggler

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FC1BB3F3A87C27F6`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Battlegrounds/Juggler.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Juggler.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `deserialization`
**Platform:** CTF 11
**Difficulty:** 

## Description

$username = "admin"; $password = <REDACTED_SECRET>"; class User { public $username; public $id; public function construct($username) { $this->username = $username; $this->id = "1000"; } public function wakeup() { $this->id = exec("id -u" . $this->username); } } if (isset($_COOKIE['data'])) { $user = unserialize($_COOKIE['data']); } else { $user = new User(system('whoami')); setcookie('data

## Concept

$username = "admin"; $password = <REDACTED_SECRET>"; class User { public $username; public $id; public function construct($username) { $this->username = $username; $this->id = "1000"; } public function wakeup() { $this->id = exec("id -u" . $this->username); } } if (isset($_COOKIE['data'])) { $user = unserialize($_COOKIE['data']); } else { $user = new User(system('whoami')); setcookie('data

## Objective

Reproduce the documented solution for Juggler and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Web Service PHP 反序列化
- Web Service PHP 反序列化 (command 2)
- Web Service PHP 反序列化 (command 3)

## Tools

curl

## Phases

### analysis: Web Service PHP 反序列化

$username = "admin"; $password = <REDACTED_SECRET>"; class User { public $username; public $id; public function construct($username) { $this->username = $username; $this->id = "1000"; } public

**Expected:** [codwer-labs/attack_defense/php_unserialization.md](https://github.com/JCernei/codwer-labs/blob/2db74d914e377afaa342c444aa6dc396badfaa26/attack_defense/php_unserialization.md)

### analysis: Web Service PHP 反序列化 (command 2)

$username = "admin"; $password = <REDACTED_SECRET>"; class User { public $username; public $id; public function construct($username) { $this->username = $username; $this->id = "1000"; } public

**Expected:** [codwer-labs/attack_defense/php_unserialization.md](https://github.com/JCernei/codwer-labs/blob/2db74d914e377afaa342c444aa6dc396badfaa26/attack_defense/php_unserialization.md)

### analysis: Web Service PHP 反序列化 (command 3)

$username = "admin"; $password = <REDACTED_SECRET>"; class User { public $username; public $id; public function construct($username) { $this->username = $username; $this->id = "1000"; } public

Documented artifact:
从 `/home.php` 的 Cookie data 入手，打反序列化就行

:::warning

记得反序列化载荷里面有分号，需要编码一下

:::

**Expected:** [codwer-labs/attack_defense/php_unserialization.md](https://github.com/JCernei/codwer-labs/blob/2db74d914e377afaa342c444aa6dc396badfaa26/attack_defense/php_unserialization.md)

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Battlegrounds/Juggler.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Juggler.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
