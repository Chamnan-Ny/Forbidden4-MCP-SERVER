# Sharif University Quals CTF 2014: Birthday of Website's Admin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37BE27D0FF607117`
> Repository: ctfs/write-ups-2014
> Original path: su-ctf-quals-2014/birthday_of_websites_admin/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/birthday_of_websites_admin/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Su CTF Quals 2014
**Difficulty:** 

## Description

Investigating all parts of the site, you'll see that the root page includes two iframes. Each iframe sends a request to news.php with a parameter "title". This parameters seems interesting. Specially, when it is modified, the server rejects by sending an empty response. Trying some known files: index.php login.php ../index.php ../../../../../../etc/passwd; but no success. Maybe something, e.g. an extension, is concatenated. Unfortunately, index.php%00 does not work, but, yes, index.php%20 works! Lets see the source code of login.php via http://ctf.sharif.edu:16481/news.php?title=login.php%20 : There is a log file named 9cccf42e43cd2eb379259dba5077b1a7.log which seems interesting. Fetching ht

## Concept

Investigating all parts of the site, you'll see that the root page includes two iframes. Each iframe sends a request to news.php with a parameter "title". This parameters seems interesting. Specially, when it is modified, the server rejects by sending an empty response. Trying some known files: index.php login.php ../index.php ../../../../../../etc/passwd; but no success. Maybe something, e.g. an extension, is concatenated. Unfortunately, index.php%00 does not work, but, yes, index.php%20 works! Lets see the source code of login.php via http://ctf.sharif.edu:16481/news.php?title=login.php%20 : There is a log file named 9cccf42e43cd2eb379259dba5077b1a7.log which seems interesting. Fetching ht

## Objective

Reproduce the documented solution for Sharif University Quals CTF 2014: Birthday of Website's Admin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, file

## Phases

### analysis: Write-up

Investigating all parts of the site, you'll see that the root page includes two iframes. Each iframe sends a request to news.php with a parameter "title". This parameters seems interesting. Specially, when it is modified, the server rejects by sending an empty response. Trying some known files: index.php login.php ../index.php ../../../../../../etc/passwd; but no success. Maybe something, e.g. an extension, is concatenated. Unfortunately, index.php%00 does not work, but, yes, index.php%20 works!

```php
20 || $anyerror;
  $anyerror = strlen ($password)  50 || $anyerror;
  if ($anyerror === false) {
    check_for_log_rotation ('9cccf42e43cd2eb379259dba5077b1a7.log');
    mylog ('9cccf42e43cd2eb379259dba5077b1a7.log', $useragent, 'checking password');
    for ($i = 0; $i ;
      exit (0);
    }
  }
}
session_write_close ();
?>
```

### analysis: Write-up (command 2)

Investigating all parts of the site, you'll see that the root page includes two iframes. Each iframe sends a request to news.php with a parameter "title". This parameters seems interesting. Specially, when it is modified, the server rejects by sending an empty response. Trying some known files: index.php login.php ../index.php ../../../../../../etc/passwd; but no success. Maybe something, e.g. an extension, is concatenated. Unfortunately, index.php%00 does not work, but, yes, index.php%20 works!

Documented artifact:
The log file is rotated. previous logs are moved to 9cccf42e43cd2eb379259dba5077b1a7.log.backup-1411770914 file.
1411770914.5129 | d41d8cd98f00b204e9800998ecf8427e | checking password
1411770914.513 | d41d8cd98f00b204e9800998ecf8427e | wrong password
1411770914.5334 | fa06a7c9d42ae5b386feae5b01f48a3f | checking password
1411770914.5335 | fa06a7c9d42ae5b386feae5b01f48a3f | wrong password
1411770915.7109 | d41d8cd98f00b204e9800998ecf8427e | checking password
1411770915.711 | d41d8cd98f00b204e9800998ecf8427e | wrong password
1411770915.7178 | 8efa52fbb9c4c46940e54b0dae76d8ba | checking password
1411770915.7179 | 8efa52fbb9c4c46940e54b0dae76d8ba | wrong password
1411770916.1378 | fa06a7c9d42ae5b386feae5b01f48a3f | checking password
1411770916.1379 | fa06a7c9d42ae5b386feae5b01f48a3f | wrong password
1411770917.1523 | 8efa52fbb9c4c46940e54b0dae76d8ba | checking password
...

### analysis: Write-up (command 3)

Investigating all parts of the site, you'll see that the root page includes two iframes. Each iframe sends a request to news.php with a parameter "title". This parameters seems interesting. Specially, when it is modified, the server rejects by sending an empty response. Trying some known files: index.php login.php ../index.php ../../../../../../etc/passwd; but no success. Maybe something, e.g. an extension, is concatenated. Unfortunately, index.php%00 does not work, but, yes, index.php%20 works!

```php
for ($i = 0; $i < strlen ($expected_password) and $i < strlen ($password); $i = $i + 1) {
      if (substr ($password, $i, 1) != substr ($expected_password, $i, 1)) { // mismatch
        $anyerror = true;
        break;
      }
    }
    if (strlen ($expected_password) != strlen ($password)) {
      $anyerror = true;
    }
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `su-ctf-quals-2014/birthday_of_websites_admin/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/birthday_of_websites_admin/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
