# Plaid CTF 2014: WhatsCat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-501DDA93536C5B7B`
> Repository: ctfs/write-ups-2014
> Original path: plaid-ctf-2014/whatscat/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/whatscat/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Plaid CTF 2014
**Difficulty:** 

## Description

The source code in the tarball has a SQL injection vulnerability in the login file. There’s no way the generated value of $pwnew could ever contain ', so we can’t use that as part of the exploit. The same goes for the user’s IP address ($_SERVER['REMOTE_ADDR']). However, dns_get_record(gethostbyaddr($_SERVER['REMOTE_ADDR'])) is also used in the query without proper escaping. So we could get a server, change its DNS PTR record so the server IP points to a domain name under our control, and configure a TXT record that contains a SQL injection payload on that domain. Alexey Kaminsky has a write-up detailing this solution. Alternatively, you could set up your own DNS server for this challenge, a

## Concept

The source code in the tarball has a SQL injection vulnerability in the login file. There’s no way the generated value of $pwnew could ever contain ', so we can’t use that as part of the exploit. The same goes for the user’s IP address ($_SERVER['REMOTE_ADDR']). However, dns_get_record(gethostbyaddr($_SERVER['REMOTE_ADDR'])) is also used in the query without proper escaping. So we could get a server, change its DNS PTR record so the server IP points to a domain name under our control, and configure a TXT record that contains a SQL injection payload on that domain. Alexey Kaminsky has a write-up detailing this solution. Alternatively, you could set up your own DNS server for this challenge, a

## Objective

Reproduce the documented solution for Plaid CTF 2014: WhatsCat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file

## Phases

### analysis: Write-up

The source code in the tarball has a SQL injection vulnerability in the login file. There’s no way the generated value of $pwnew could ever contain ', so we can’t use that as part of the exploit. The same goes for the user’s IP address ($_SERVER['REMOTE_ADDR']). However, dns_get_record(gethostbyaddr($_SERVER['REMOTE_ADDR'])) is also used in the query without proper escaping. So we could get a server, change its DNS PTR record so the server IP points to a domain name under our control, and config

```php
$pwnew = "cat".bin2hex(openssl_random_pseudo_bytes(8));
if ($res) {
  echo sprintf("Don't worry %s, we're emailing you a new password at %s",
    $res->username,$res->email);
  echo sprintf("If you are not %s, we'll tell them something fishy is going on!",
    $res->username);
$message = email,"whatscat password reset",$message.$details,"From: whatscat@whatscat.cat\r\n");
  mysql_query(sprintf("update users set password='%s', resetinfo='%s' where username='%s'",
          $pwnew,$details,$res->username));
}
else {
  echo "Hmm we don't seem to have anyone signed up by that name";
}
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `plaid-ctf-2014/whatscat/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/whatscat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
