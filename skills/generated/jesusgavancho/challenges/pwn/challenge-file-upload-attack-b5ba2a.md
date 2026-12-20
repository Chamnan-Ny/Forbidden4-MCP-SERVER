---
id: challenge-file-upload-attack-b5ba2a
name: file upload attack
description: First off, we need to know what file types are allowed to be uploaded in target website. Try to upload any formats.
category: pwn
triggers: [file upload attack, format_string, unknown, file, upload, attack]
tools: [burpsuite, wget, netcat, python, file]
artifacts: [.jpg, .png, .pdf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-4ab68868b421
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# file upload attack

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-4ab68868b421.json` (`TECH-C3AE7D05CF713AF3`)
**Source validation:** `imported`

## When to use

- file upload attack
- format_string
- Unknown

## Steps

### 1. Check Allowed File Extensions

First off, we need to know what file types are allowed to be uploaded in target website. Try to upload any formats.

**Expected:** .php, .php3, .php4, .php5, .phtml, .phar .jpg, jpeg, .png, .gif .bmp .pdf .js .exe, .dll, .asp, .aspx .jsp, .jspf, .jspx, .xsp .py .go .rs

### 2. Create Blank Files for Each Format

To create a blank file for the checking purpose, execute the following command. jpg, png pdf

```bash
# https://superuser.com/questions/294943/is-there-a-utility-to-create-blank-images
convert -size 32x32 xc:white test.jpg
convert -size 32x32 xc:white test.png
```

### 3. Create Blank Files for Each Format (command 2)

To create a blank file for the checking purpose, execute the following command. jpg, png pdf

```bash
# https://unix.stackexchange.com/questions/277892/how-do-i-create-a-blank-pdf-from-the-command-line
convert xc:none -page Letter a.pdf
```

### 4. Bypass File Extension Validation

We might be able to bypass file extension validation by modifying the filename. For example, if we cannot upload a pure .php file extension, tweak the filename a bit as below.

**Expected:** exploit.php exploit.php3 exploit.php4 exploit.php5 exploit.phtml exploit.phar exploit.jpg.php exploit.jpeg.php exploit.png.php exploit.gif.php exploit.pdf.php exploit.php. exploit.php.jpg exploit.php.jpeg exploit.php.png exploit%2Ephp exploit.p.phphp exploit.php%00.jpg exploit.php%0d%0a.jpg exploit.PHP exploit.pHp exploit.php/ exploit.php// exploit.php\ exploit.php# exploit..php

### 5. Bypass Content-Type Validation

We might be able to bypass the content type validation by modifying that. For example, assume that we want to upload PHP file to execute webshell or reverse shell, but PHP files are rejected by the website. In this situation, we might be able to bypass the validation by modifying the "Content-Type" from "application/x-php" to other types such as "image/jpeg", "plain/text" etc. Here is the example. Documented artifact: ------abcdefghijk Content-Disposition: form-data; name="avatar"; filename="exploit.php" Content-Type: image/jpeg ------abcdefghijk

### 6. Change Upload Location by Filename

We might be able to upload our file to unintended location by path traversing with filename e.g. ../example.php or ..%2Fexample.php. Do not forget to test bypass techniques as below: Documented artifact: ------abcdefghijk Content-Disposition: form-data; name="avatar"; filename="..%2fexploit.php" Content-Type: application/x-php ------abcdefghijk

### 7. Change Upload Location by Filename (command 2)

We might be able to upload our file to unintended location by path traversing with filename e.g. ../example.php or ..%2Fexample.php. Do not forget to test bypass techniques as below:

```bash
# URL encoding
%2E%2E%2Fexploit.php

# URL double-encoding
%252E%252E%252Fexploit.php
..%252Fexploit.php
```

### 8. Overwrite Server Configuration

We might be able to overwrite the web server configuration file such as ".htaccess", ".htpasswd" by specifying the filename to the name of the config file and write desired contents of that. Documented artifact: ------abcdefghijk Content-Disposition: form-data; name="avatar"; filename=".htaccess" Content-Type: text/plain AddType application/x-httpd-php .abc ------abcdefghijk

### 9. PNG

Payload example:

```bash
‰PNG␍␊␚␊
```

### 10. JPG/JPEG

Payload example:

```bash
ÿØÿî

// or

ÿØÿà

// or

ÿØÿà␀␐JFIF␀␁
```

### 11. PDF

Payload example:

```bash
%PDF-
```

### 12. GIF

Reference: Web Design in a Nutshell GIF87a: The original format for indexed color images. It uses LZW compression and has the option of being interlaced. GIF89a: Is the same as GIF87a but also includes transparancy and animation capabilities. Payload example:

```bash
GIF87a

// or

GIF89a
```

## Placeholders to review

`JFIF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
