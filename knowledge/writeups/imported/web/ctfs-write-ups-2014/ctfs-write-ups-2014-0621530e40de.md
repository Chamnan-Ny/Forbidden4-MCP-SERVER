# HITCON CTF 2014: LEENODE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0AB018059E3DBB8B`
> Repository: ctfs/write-ups-2014
> Original path: hitcon-ctf-2014/leenode/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/leenode/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Hitcon CTF 2014
**Difficulty:** 

## Description

Source (Modified only slightly for grammar and Markdown formatting) 1. Perhaps what we need to do is access the /admin/ directory. 2. The server is Apache/2.0.65 (Unix) JRun/4.0 Server. 3. *.jsp was redirected to JRun Server. http://{target_ip}/a.jsp 4. A vulnerability for JRun exists publicly http://www.kb.cert.org/vuls/id/977440 5. http://{target_ip}/a;.jsp gives a 500 Internal Server Error. Interestingly enough Apache serves up this error, not JRun as expected. 6. Escaping the URL for Apache as such http://{target_ip}/a%253b.jsp gives a 404 Error by JRun instead of the expected Apache. 7. Apache blocks many attempts to read /.htaccess and /admin/.htaccess so other tricks are needed. 8.

## Concept

Source (Modified only slightly for grammar and Markdown formatting) 1. Perhaps what we need to do is access the /admin/ directory. 2. The server is Apache/2.0.65 (Unix) JRun/4.0 Server. 3. *.jsp was redirected to JRun Server. http://{target_ip}/a.jsp 4. A vulnerability for JRun exists publicly http://www.kb.cert.org/vuls/id/977440 5. http://{target_ip}/a;.jsp gives a 500 Internal Server Error. Interestingly enough Apache serves up this error, not JRun as expected. 6. Escaping the URL for Apache as such http://{target_ip}/a%253b.jsp gives a 404 Error by JRun instead of the expected Apache. 7. Apache blocks many attempts to read /.htaccess and /admin/.htaccess so other tricks are needed. 8.

## Objective

Reproduce the documented solution for HITCON CTF 2014: LEENODE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

john

## Phases

### analysis: Write-up

Source (Modified only slightly for grammar and Markdown formatting) 1. Perhaps what we need to do is access the /admin/ directory. 2. The server is Apache/2.0.65 (Unix) JRun/4.0 Server. 3. *.jsp was redirected to JRun Server. http://{target_ip}/a.jsp 4. A vulnerability for JRun exists publicly http://www.kb.cert.org/vuls/id/977440 5. http://{target_ip}/a;.jsp gives a 500 Internal Server Error. Interestingly enough Apache serves up this error, not JRun as expected. 6. Escaping the URL for Apach

Documented artifact:
AuthName "Restricted Area"
AuthType Basic
AuthUserFile /usr/local/apache2/htdocs/admin/.htpasswd
AuthGroupFile /dev/null
require valid-user

**Expected:** hitc0n_1een0de:nlGc3XNhkrL1o
...
% john .htpasswd
ktw2z            (hitc0n_1een0de)
guesses: 1  time: 0:00:01:13 DONE (Sat Aug 16 20:58:25 2014)  c/s: 5319K  trying: ktkcK - kk4iT

### analysis: Write-up (command 2)

Source (Modified only slightly for grammar and Markdown formatting) 1. Perhaps what we need to do is access the /admin/ directory. 2. The server is Apache/2.0.65 (Unix) JRun/4.0 Server. 3. *.jsp was redirected to JRun Server. http://{target_ip}/a.jsp 4. A vulnerability for JRun exists publicly http://www.kb.cert.org/vuls/id/977440 5. http://{target_ip}/a;.jsp gives a 500 Internal Server Error. Interestingly enough Apache serves up this error, not JRun as expected. 6. Escaping the URL for Apach

Documented artifact:
The flag is <REDACTED_FLAG>

**Expected:** hitc0n_1een0de:nlGc3XNhkrL1o
...
% john .htpasswd
ktw2z            (hitc0n_1een0de)
guesses: 1  time: 0:00:01:13 DONE (Sat Aug 16 20:58:25 2014)  c/s: 5319K  trying: ktkcK - kk4iT

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hitcon-ctf-2014/leenode/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/leenode/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
