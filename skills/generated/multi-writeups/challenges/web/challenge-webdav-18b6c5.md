---
id: challenge-webdav-18b6c5
name: WebDav
description: Davtest try to upload several files with different extensions and check if the extension is executed: Output sample: This doesn't mean that .txt and .html extensions are being executed. This mean that you can access this files through the web.
category: web
triggers: [webdav, file_upload, unknown]
tools: [curl, wget, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-81c521db8cae
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# WebDav

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-81c521db8cae.json` (`TECH-B9DA1A69994BAC7E`)
**Source validation:** `imported`

## When to use

- WebDav
- file_upload
- Unknown

## Steps

### 1. DavTest

Davtest try to upload several files with different extensions and check if the extension is executed: Output sample: This doesn't mean that .txt and .html extensions are being executed. This mean that you can access this files through the web.

```bash
davtest [-auth user:password] -move -sendbd auto -url http:// #Uplaod .txt files and try to move it to other extensions
davtest [-auth user:password] -sendbd auto -url http:// #Try to upload every extension
```

**Expected:** Output sample: This doesn't mean that .

### 2. Cadaver

You can use this tool to connect to the WebDav server and perform actions (like upload, move or delete) manually. Documented artifact: cadaver

### 3. MOVE request

\ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=put-method-webdav" %}

```bash
curl -X MOVE --header 'Destination:http://$ip/shell.php' 'http://$ip/shell.txt'
```

### 4. Post credentials

If the Webdav was using an Apache server you should look at configured sites in Apache. Commonly:\ _/etc/apache2/sites-enabled/000-default_ Inside it you could find something like: As you can see there is the files with the valid credentials for the webdav server: Inside this type of files you will find the username and a hash of the password. These are the credentials the webdav server is using to authenticate users. You can try to crack them, or to add more if for some reason you wan to access Documented artifact: ServerAdmin webmaster@localhost Alias /webdav /var/www/webdav DAV On AuthType Digest AuthName "webdav" AuthUserFile /etc/apache2/users.password Require valid-user

### 5. Post credentials (command 2)

If the Webdav was using an Apache server you should look at configured sites in Apache. Commonly:\ _/etc/apache2/sites-enabled/000-default_ Inside it you could find something like: As you can see there is the files with the valid credentials for the webdav server: Inside this type of files you will find the username and a hash of the password. These are the credentials the webdav server is using to authenticate users. You can try to crack them, or to add more if for some reason you wan to access

```bash
/etc/apache2/users.password
```

### 6. Post credentials (command 3)

If the Webdav was using an Apache server you should look at configured sites in Apache. Commonly:\ _/etc/apache2/sites-enabled/000-default_ Inside it you could find something like: As you can see there is the files with the valid credentials for the webdav server: Inside this type of files you will find the username and a hash of the password. These are the credentials the webdav server is using to authenticate users. You can try to crack them, or to add more if for some reason you wan to access

```bash
htpasswd /etc/apache2/users.password  #You will be prompted for the password
```

## Placeholders to review

`MOVE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
