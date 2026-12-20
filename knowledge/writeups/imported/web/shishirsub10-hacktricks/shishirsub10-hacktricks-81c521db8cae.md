# WebDav

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9DA1A69994BAC7E`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/put-method-webdav.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/put-method-webdav.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Unknown
**Difficulty:** 

## Description

Davtest try to upload several files with different extensions and check if the extension is executed: Output sample: This doesn't mean that .txt and .html extensions are being executed. This mean that you can access this files through the web.

## Concept

This vulnerability is very interesting. The WebDav does not allow to upload or rename files with the extension .asp. But you can bypass this adding at the end of the name ";.txt" and the file will be executed as if it were a .asp file (you could also use ".html" instead of ".txt" but DON'T forget the ";"). Then you can upload your shell as a ".txt" file and copy/move it to a ".asp;.txt" file. An accessing that file through the web server, it will be executed (cadaver will said that the move action didn't work, but it did).

## Objective

Reproduce the documented solution for WebDav and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- DavTest
- Cadaver
- MOVE request
- Post credentials

## Tools

curl, wget, file

## Phases

### analysis: DavTest

Davtest try to upload several files with different extensions and check if the extension is executed: Output sample: This doesn't mean that .txt and .html extensions are being executed. This mean that you can access this files through the web.

```bash
davtest [-auth user:password] -move -sendbd auto -url http:// #Uplaod .txt files and try to move it to other extensions
davtest [-auth user:password] -sendbd auto -url http:// #Try to upload every extension
```

**Expected:** Output sample: This doesn't mean that .

### analysis: Cadaver

You can use this tool to connect to the WebDav server and perform actions (like upload, move or delete) manually.

Documented artifact:
cadaver

### analysis: MOVE request

\ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=put-method-webdav" %}

```bash
curl -X MOVE --header 'Destination:http://$ip/shell.php' 'http://$ip/shell.txt'
```

### analysis: Post credentials

If the Webdav was using an Apache server you should look at configured sites in Apache. Commonly:\ _/etc/apache2/sites-enabled/000-default_ Inside it you could find something like: As you can see there is the files with the valid credentials for the webdav server: Inside this type of files you will find the username and a hash of the password. These are the credentials the webdav server is using to authenticate users. You can try to crack them, or to add more if for some reason you wan to access

Documented artifact:
ServerAdmin webmaster@localhost
        Alias /webdav /var/www/webdav
        
                DAV On
                AuthType Digest
                AuthName "webdav"
                AuthUserFile /etc/apache2/users.password
                Require valid-user

### analysis: Post credentials (command 2)

If the Webdav was using an Apache server you should look at configured sites in Apache. Commonly:\ _/etc/apache2/sites-enabled/000-default_ Inside it you could find something like: As you can see there is the files with the valid credentials for the webdav server: Inside this type of files you will find the username and a hash of the password. These are the credentials the webdav server is using to authenticate users. You can try to crack them, or to add more if for some reason you wan to access

```bash
/etc/apache2/users.password
```

### analysis: Post credentials (command 3)

If the Webdav was using an Apache server you should look at configured sites in Apache. Commonly:\ _/etc/apache2/sites-enabled/000-default_ Inside it you could find something like: As you can see there is the files with the valid credentials for the webdav server: Inside this type of files you will find the username and a hash of the password. These are the credentials the webdav server is using to authenticate users. You can try to crack them, or to add more if for some reason you wan to access

```bash
htpasswd /etc/apache2/users.password  #You will be prompted for the password
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/put-method-webdav.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/put-method-webdav.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
