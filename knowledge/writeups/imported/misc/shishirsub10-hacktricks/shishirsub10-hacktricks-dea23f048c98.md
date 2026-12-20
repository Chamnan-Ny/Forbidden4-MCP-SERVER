# macOS Perl Applications Injection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-21B6337057F3EFB3`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-perl-applications-injection.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-perl-applications-injection.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Using the env variable PERL5OPT it's possible to make perl execute arbitrary commands.\ For example, create this script: {% code title="test.pl" %} Now export the env variable and execute the perl script: Another option is to create a Perl module (e.g. /tmp/pmod.pm): {% code title="/tmp/pmod.pm" %} And then use the env variables:

## Concept

Using the env variable PERL5OPT it's possible to make perl execute arbitrary commands.\ For example, create this script: {% code title="test.pl" %} Now export the env variable and execute the perl script: Another option is to create a Perl module (e.g. /tmp/pmod.pm): {% code title="/tmp/pmod.pm" %} And then use the env variables:

## Objective

Reproduce the documented solution for macOS Perl Applications Injection and recover the flag.

## Prerequisites

- It's possible to list the dependencies folder order of Perl running: Which will return something like: Some of the returned folders doesn't even exist, however, /Library/Perl/5.30 does exist, it's not protected by SIP and it's before the folders protected by SIP. Therefore, someone could abuse that folder to add script dependencies in there so a high privilege Perl script will load it. {% hint sty

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Via `PERL5OPT` & `PERL5LIB` env variable
- Via `PERL5OPT` & `PERL5LIB` env variable (command 2)
- Via `PERL5OPT` & `PERL5LIB` env variable (command 3)
- Via dependencies

## Tools

file

## Phases

### analysis: Via `PERL5OPT` & `PERL5LIB` env variable

Using the env variable PERL5OPT it's possible to make perl execute arbitrary commands.\ For example, create this script: {% code title="test.pl" %} Now export the env variable and execute the perl script: Another option is to create a Perl module (e.g. /tmp/pmod.pm): {% code title="/tmp/pmod.pm" %} And then use the env variables:

```perl
#!/usr/bin/perl
print "Hello from the Perl script!\n";
```

### analysis: Via `PERL5OPT` & `PERL5LIB` env variable (command 2)

Using the env variable PERL5OPT it's possible to make perl execute arbitrary commands.\ For example, create this script: {% code title="test.pl" %} Now export the env variable and execute the perl script: Another option is to create a Perl module (e.g. /tmp/pmod.pm): {% code title="/tmp/pmod.pm" %} And then use the env variables:

```bash
export PERL5OPT='-Mwarnings;system("whoami")'
perl test.pl # This will execute "whoami"
```

### analysis: Via `PERL5OPT` & `PERL5LIB` env variable (command 3)

Using the env variable PERL5OPT it's possible to make perl execute arbitrary commands.\ For example, create this script: {% code title="test.pl" %} Now export the env variable and execute the perl script: Another option is to create a Perl module (e.g. /tmp/pmod.pm): {% code title="/tmp/pmod.pm" %} And then use the env variables:

```perl
#!/usr/bin/perl
package pmod;
system('whoami');
1; # Modules must return a true value
```

### analysis: Via dependencies

It's possible to list the dependencies folder order of Perl running: Which will return something like: Some of the returned folders doesn't even exist, however, /Library/Perl/5.30 does exist, it's not protected by SIP and it's before the folders protected by SIP. Therefore, someone could abuse that folder to add script dependencies in there so a high privilege Perl script will load it. {% hint style="warning" %} However, note that you need to be root to write in that folder and nowadays you will

```bash
perl -e 'print join("\n", @INC)'
```

**Expected:** return something like: Some of the returned folders doesn't even exist, however, /Library/Perl/5.

### analysis: Via dependencies (command 2)

It's possible to list the dependencies folder order of Perl running: Which will return something like: Some of the returned folders doesn't even exist, however, /Library/Perl/5.30 does exist, it's not protected by SIP and it's before the folders protected by SIP. Therefore, someone could abuse that folder to add script dependencies in there so a high privilege Perl script will load it. {% hint style="warning" %} However, note that you need to be root to write in that folder and nowadays you will

```bash
/Library/Perl/5.30/darwin-thread-multi-2level
/Library/Perl/5.30
/Network/Library/Perl/5.30/darwin-thread-multi-2level
/Network/Library/Perl/5.30
/Library/Perl/Updates/5.30.3
/System/Library/Perl/5.30/darwin-thread-multi-2level
/System/Library/Perl/5.30
/System/Library/Perl/Extras/5.30/darwin-thread-multi-2level
/System/Library/Perl/Extras/5.30
```

**Expected:** return something like: Some of the returned folders doesn't even exist, however, /Library/Perl/5.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-perl-applications-injection.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-perl-applications-injection.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
