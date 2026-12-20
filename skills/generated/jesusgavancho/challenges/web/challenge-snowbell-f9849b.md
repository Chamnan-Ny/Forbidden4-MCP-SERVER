---
id: challenge-snowbell-f9849b
name: Snowbell
description: Public ctf 11 write-up for Snowbell.
category: web
triggers: [snowbell, general, ctf 11]
tools: [python]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-bf29c729f345
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Snowbell

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-bf29c729f345.json` (`TECH-3024D53ED4151C82`)
**Source validation:** `imported`

## When to use

- Snowbell
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
(remote) root@snowbell:/root# ss -tuln | grep LISTEN | grep "0.0.0.0" | while read -r line; do port=$(echo "$line" | awk '{print $5}' | rev | cut -d':' -f1 | rev); pid=$(lsof -i :$port | grep LISTEN | awk '{print $2}' | head -n 1); [ -n "$pid" ] && cmdline=$(cat /proc/$pid/cmdline | tr '\0' ' ') && echo -e "Port: $port, PID: $pid\n—> Command: $(echo "$cmdline" | sed -E 's/(apache2?|nginx|java|python|node|ftp)/\x1b[31m&\x1b[0m/g')" || echo -e "Port: $port, PID: Not found\n—> Command: Not available"; done
Port: 33060, PID: 999
—> Command: /usr/sbin/mysqld
Port: 3306, PID: 999
—> Command: /usr/sbin/mysqld
Port: 80, PID: 945
—> Command: nginx: master process /usr/sbin/nginx -g daemon on; master_process on;
^C
(remote) root@snowbell:/root# sed -n '/server_name/p; /root/p' /etc/nginx/sites-enabled/*
  root  /var/www/html/main;
  server_name snowbell.htb;
   if ($host != $server_name) {
        return 301 $scheme://$server_name$request_uri;
    root /usr/share/nginx/www;
    fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
  root  /var/www/html/legacy;
  server_name legacy.snowbell.htb;
    root /usr/share/nginx/www;
    fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
  root  /var/www/html/management;
  server_name management.snowbell.htb;
    root /usr/share/nginx/www;
    fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** (remote) root@snowbell:/root# ls -lh /var/www/html/ total 12K drwxr-xr-x 12 www-data www-data 4.0K Aug 17 2021 legacy drwxr-xr-x 4 www-data www-data 4.0K Apr 12 15:14 main drwxr-xr-x 12 www-data www-data 4.0K Aug 17 2021 management (remote) root@snowbell:/root# ls -lh /var/www/html/legacy total 9.7M drwxr-xr-x 2 www-data www-data 4.0K Sep 15 2014 backups drwxr-xr-x 2 www-data www-data 4.0K Jun 7 2014 batch -rw-r--r-- 1 www-data www-data 1.8K Sep 15 2014 check.php drwxr-xr-x 10 www-data www-data 

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** (remote) root@snowbell:/root# ls -lh /var/www/html/main/ total 76K drwxrwxrwx 6 www-data www-data 4.0K Jan 25 2021 assets -rw-rw-rw- 1 www-data www-data 1.3K Jan 25 2021 changelog.txt drwxrwxrwx 2 www-data www-data 4.0K Jan 25 2021 forms -rw-rw-rw- 1 www-data www-data 43K Sep 17 2021 index.html -rw-rw-rw- 1 www-data www-data 6.2K Jan 25 2021 inner-page.html -rw-rw-rw- 1 www-data www-data 7.6K Jan 25 2021 portfolio-details.html -rw-rw-rw- 1 www-data www-data 211 Jan 25 2021 Readme.txt (remote) ro

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: qdPM 9.2

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: http://snowbell.htb/.env

### 6. Documented command 6

Run the documented command 6 and inspect its output.

```bash
sudo -u root /bin/vim /etc/hosts
cat /opt/flag.txt; echo -e "\n"; cat /root/flag.txt; echo -e "\n"
```

## Placeholders to review

`LISTEN`, `PID`, `SCRIPT_FILENAME`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
