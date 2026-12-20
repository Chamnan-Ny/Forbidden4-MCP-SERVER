# Pleasure

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11664B82675ED40A`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Battlegrounds/Pleasure.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Pleasure.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

Public ctf 11 write-up for Pleasure.

## Concept

Reproduce the documented solution for Pleasure and recover the flag.

## Objective

Reproduce the documented solution for Pleasure and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Detected ss and lsof, executing related commands...
Port: 33060, PID: 783
—> Command: /usr/sbin/mysqld 
Port: 3306, PID: 783
—> Command: /usr/sbin/mysqld 
Port: 8080, PID: 731
—> Command: nginx: master process /usr/sbin/nginx -g daemon on; master_process on; 
Port: 80, PID: 731
—> Command: nginx: master process /usr/sbin/nginx -g daemon on; master_process on; 
Port: 53, PID: 527
—> Command: /lib/systemd/systemd-resolved 
Port: 22, PID: 768
—> Command: sshd: /usr/sbin/sshd -D [listener] 0 of 10-100 startups 

## ———————————————————————————— ##

Detected nginx, analyzing its configuration...
Device "eth0" does not exist.
File: /etc/nginx/sites-enabled/default
Root: /var/www/html/valentine.htb
Hosts:
  valentine.htb www.valentine.htb
  _
———
File: /etc/nginx/sites-enabled/flowers
Root: /var/www/html/flowers
Hosts:
  _
———

Unique Hosts:

  _
  valentine.htb www.valentine.htb

## ———————————————————————————— ##

Apache is not installed.

## ———————————————————————————— ##

Checking /etc/sudoers (active configurations only):
  Defaults      env_reset
  Defaults      mail_badpass
  Defaults      secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin"
  root

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [+] URL: http://valentine.htb/ [{target_ip}]
[+] Started: Sun Apr 13 21:30:11 2025

Interesting Finding(s):

[+] Headers
 | Interesting Entry: Server: nginx/1.18.0 (Ubuntu)
 | Found By: Headers (Passive Detection)
 | Confidence: 100%

[+] XML-RPC seems to be enabled: http://valentine.htb/xmlrpc.php
 | Found By: Link Tag (Passive Detection)
 | Confidence: 100%
 | Confirmed By: Direct Access (Aggressive Detection), 100% confidence
 | References:
 |  - http://codex.wordpress.org/XML-RPC_Pingback_API
 |  - https://www.rapid7.com/db/modules/auxiliary/scanner/http/wordpress_ghost_scanner/
 |  - https://www.rapid7.com/db/modules/auxiliary/dos/http/wordpress_xmlrpc_dos/
 |  - https://www.rapid7.com/db/modules/auxiliary/scanner/http/wordpress_xmlrpc_login/
 |  - https://www.rapid7.com/db/modules/auxiliary/scanner/http/wordpress_pingback_access/

[+] Upload directory has listing enabled: http://valentine.htb/wp-content/uploads/
 | Found By: Direct Access (Aggressive Detection)
 | Confidence: 100%

[+] The external WP-Cron seems to be enabled: http://valentine.htb/wp-cron.php
 | Found By: Direct Access (Aggressive Detection)
 | Confidence: 60%
 | References:
 |  - https://www.iplocation.net

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Battlegrounds/Pleasure.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Pleasure.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
