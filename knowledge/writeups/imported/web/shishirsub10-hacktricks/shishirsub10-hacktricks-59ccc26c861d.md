# Drupal RCE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-600CD00B5AE9020C`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/drupal/drupal-rce.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/drupal/drupal-rce.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

{% hint style="warning" %} In older versions of Drupal (before version 8), it was possible to log in as an admin and enable the PHP filter module, which "Allows embedded PHP code/snippets to be evaluated." But from version 8 this module is not installed by default. {% endhint %} You need the plugin php to be installed (check it accessing to _/modules/php_ and if it returns a 403 then, exists, if not found, then the plugin php isn't installed) Go to _Modules_ -> (Check) _PHP Filter_ -> _Save configuration_ Then click on _Add content_ -> Select _Basic Page_ or _Article -_> Write _php shellcode on the body_ -> Select _PHP code_ in _Text format_ -> Select _Preview_ Finally just access the newly

## Concept

{% hint style="warning" %} In older versions of Drupal (before version 8), it was possible to log in as an admin and enable the PHP filter module, which "Allows embedded PHP code/snippets to be evaluated." But from version 8 this module is not installed by default. {% endhint %} You need the plugin php to be installed (check it accessing to _/modules/php_ and if it returns a 403 then, exists, if not found, then the plugin php isn't installed) Go to _Modules_ -> (Check) _PHP Filter_ -> _Save configuration_ Then click on _Add content_ -> Select _Basic Page_ or _Article -_> Write _php shellcode on the body_ -> Select _PHP code_ in _Text format_ -> Select _Preview_ Finally just access the newly

## Objective

Reproduce the documented solution for Drupal RCE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- With PHP Filter Module
- Backdoored Module
- Backdoored Module (command 2)
- Backdoored Module (command 3)

## Tools

curl, wget, file

## Phases

### analysis: With PHP Filter Module

{% hint style="warning" %} In older versions of Drupal (before version 8), it was possible to log in as an admin and enable the PHP filter module, which "Allows embedded PHP code/snippets to be evaluated." But from version 8 this module is not installed by default. {% endhint %} You need the plugin php to be installed (check it accessing to _/modules/php_ and if it returns a 403 then, exists, if not found, then the plugin php isn't installed) Go to _Modules_ -> (Check) _PHP Filter_ -> _Save conf

```bash
curl http://drupal-site.local/node/3
```

### analysis: Backdoored Module

{% hint style="warning" %} In current versions it's no longer possible to install plugins by only having access to the web after the default installation. {% endhint %} A backdoored module can be created by adding a shell to an existing module. Modules can be found on the drupal.org website. Let's pick a module such as CAPTCHA. Scroll down and copy the link for the tar.gz archive. Download the archive and extract its contents. Create a PHP web shell with the contents: Next, we need to create a .

```bash
wget --no-check-certificate  https://ftp.drupal.org/files/projects/captcha-8.x-1.2.tar.gz
tar xvf captcha-8.x-1.2.tar.gz
```

### analysis: Backdoored Module (command 2)

{% hint style="warning" %} In current versions it's no longer possible to install plugins by only having access to the web after the default installation. {% endhint %} A backdoored module can be created by adding a shell to an existing module. Modules can be found on the drupal.org website. Let's pick a module such as CAPTCHA. Scroll down and copy the link for the tar.gz archive. Download the archive and extract its contents. Create a PHP web shell with the contents: Next, we need to create a .

### analysis: Backdoored Module (command 3)

{% hint style="warning" %} In current versions it's no longer possible to install plugins by only having access to the web after the default installation. {% endhint %} A backdoored module can be created by adding a shell to an existing module. Modules can be found on the drupal.org website. Let's pick a module such as CAPTCHA. Scroll down and copy the link for the tar.gz archive. Download the archive and extract its contents. Create a PHP web shell with the contents: Next, we need to create a .

Documented artifact:

RewriteEngine On
RewriteBase /

### analysis: Part 2 (leveraging feature _Configuration synchronization_)

We’ll leverage the _Configuration synchronization_ feature to dump (export) and upload (import) Drupal configuration entries: /admin/config/development/configuration/single/export /admin/config/development/configuration/single/import Patch system.file.yml Let’s start by patching the first entry allow_insecure_uploads from: File: system.file.yml To: File: system.file.yml Patch field.field.media.document.field\_media\_document.yml Then, patch the second entry file_extensions from: File: field.fiel

Documented artifact:
...

allow_insecure_uploads: false

...

### analysis: Part 2 (leveraging feature _Configuration synchronization_)  (command 2)

We’ll leverage the _Configuration synchronization_ feature to dump (export) and upload (import) Drupal configuration entries: /admin/config/development/configuration/single/export /admin/config/development/configuration/single/import Patch system.file.yml Let’s start by patching the first entry allow_insecure_uploads from: File: system.file.yml To: File: system.file.yml Patch field.field.media.document.field\_media\_document.yml Then, patch the second entry file_extensions from: File: field.fiel

Documented artifact:
...

allow_insecure_uploads: true

...

### analysis: Part 2 (leveraging feature _Configuration synchronization_)  (command 3)

We’ll leverage the _Configuration synchronization_ feature to dump (export) and upload (import) Drupal configuration entries: /admin/config/development/configuration/single/export /admin/config/development/configuration/single/import Patch system.file.yml Let’s start by patching the first entry allow_insecure_uploads from: File: system.file.yml To: File: system.file.yml Patch field.field.media.document.field\_media\_document.yml Then, patch the second entry file_extensions from: File: field.fiel

Documented artifact:
...

  file_directory: '[date:custom:Y]-[date:custom:m]'
  file_extensions: 'txt rtf doc docx ppt pptx xls xlsx pdf odf odg odp ods odt fodt fods fodp fodg key numbers pages'

...

### analysis: Part 3 (leveraging feature _Add Document_)

The last step is the simplest, and is broken down into two sub-steps. The first is to upload a file in .htaccess format to leverage the Apache directives and allow .txt files to be interpreted by the PHP engine. The second is to upload a .txt file containing our payload. File: .htaccess Why is this trick cool? Because once the Webshell (that we’ll call LICENSE.txt ) is dropped onto the Web server, we can transmit our commands via $_COOKIE and in the Web server logs, this will show up as a legiti

Documented artifact:

  SetHandler application/x-httpd-php

# Vroum! Vroum!
# We reactivate PHP engines for all versions in order to be targetless.

  php_flag engine on

  php_flag engine on

  php_flag engine on

**Expected:** ...

this License, you may choose any version ever published by the Free Software
Foundation.

  10. If you wish to incorporate parts of the Program into other free
programs whose distribution conditions are different, write to the author

...

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/drupal/drupal-rce.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/drupal/drupal-rce.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
