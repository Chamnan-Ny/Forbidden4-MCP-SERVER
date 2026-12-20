# PHP Note

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EFF82400A30938C`
> Repository: pwning/public-writeup
> Original path: twctf2019/php-note/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2019/php-note/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Twctf 2019
**Difficulty:** 

## Description

PHP Note consists of a single site, http://phpnote.chal.ctf.westerns.tokyo, which allows the user to log in and store notes. The server also conveniently provides source at http://phpnote.chal.ctf.westerns.tokyo/?action=source (as shown in a comment on the page). Pretty early on, we decided to check the headers on one of the responses to see if we could get any useful information about what was powering the server. (Though it was clear from the source that it was PHP, knowing which version might be important.) This gave us the following headers, among others: IIS is an interesting choice of server; quite nonstandard as far as CTF setups go. We decided that this was probably important and dec

## Concept

PHP Note consists of a single site, http://phpnote.chal.ctf.westerns.tokyo, which allows the user to log in and store notes. The server also conveniently provides source at http://phpnote.chal.ctf.westerns.tokyo/?action=source (as shown in a comment on the page). Pretty early on, we decided to check the headers on one of the responses to see if we could get any useful information about what was powering the server. (Though it was clear from the source that it was PHP, knowing which version might be important.) This gave us the following headers, among others: IIS is an interesting choice of server; quite nonstandard as far as CTF setups go. We decided that this was probably important and dec

## Objective

Reproduce the documented solution for PHP Note and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Category: Web

## Tools

file

## Phases

### analysis: Category: Web

PHP Note consists of a single site, http://phpnote.chal.ctf.westerns.tokyo, which allows the user to log in and store notes. The server also conveniently provides source at http://phpnote.chal.ctf.westerns.tokyo/?action=source (as shown in a comment on the page). Pretty early on, we decided to check the headers on one of the responses to see if we could get any useful information about what was powering the server. (Though it was clear from the source that it was PHP, knowing which version might

Documented artifact:
// ...

if ($action === 'login') {
    if ($method === 'POST') {
        $nickname = (string)$_POST['nickname'];
        $realname = (string)$_POST['realname'];

        if (empty($realname) || strlen($realname) < 8) {
            die('invalid name');
        }

        $_SESSION['realname'] = $realname;
        if (!empty($nickname)) {
            $_SESSION['nickname'] = $nickname;
        }
        $_SESSION['secret'] = gen_secret($nickname);
    }
    redirect('index');
}

// ...

**Expected:** Server: Microsoft-IIS/10.0
X-Powered-By: PHP/7.3.9

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2019/php-note/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2019/php-note/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
