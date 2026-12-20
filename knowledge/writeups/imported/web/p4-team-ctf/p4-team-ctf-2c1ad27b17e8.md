# trendyweb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72DBA9D685C951BD`
> Repository: p4-team/ctf
> Original path: 2016-07-09-secuinside-ctf/trendyweb/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-07-09-secuinside-ctf/trendyweb/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `deserialization`
**Platform:** 2016 07 09 Secuinside CTF
**Difficulty:** 

## Description

ENG PL We get the source for index.php running on server: And information that we need a shell to run a flag reader in /. Intially we focused on the obvious unserialize vulnerability, but we could not figure out how to put our payload inside pickle file. The only way seemed to be using the download_image function, but wget would not save the file under selected name. While considering if this can be overriden we found out that wget behaves interestingly when the URL has some GET parameters. Specifically downloading from URL http://something.pwn/avatar.png?hacked.php will actually create a file with name avatar.png?hacked.php. At the same time the parse_url checks in download_image will pass

## Concept

ENG PL We get the source for index.php running on server: And information that we need a shell to run a flag reader in /. Intially we focused on the obvious unserialize vulnerability, but we could not figure out how to put our payload inside pickle file. The only way seemed to be using the download_image function, but wget would not save the file under selected name. While considering if this can be overriden we found out that wget behaves interestingly when the URL has some GET parameters. Specifically downloading from URL http://something.pwn/avatar.png?hacked.php will actually create a file with name avatar.png?hacked.php. At the same time the parse_url checks in download_image will pass

## Objective

Reproduce the documented solution for trendyweb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Trendyweb (Web, 100p)
- Trendyweb (Web, 100p) (command 2)
- Trendyweb (Web, 100p) (command 3)

## Tools

wget, file

## Phases

### analysis: Trendyweb (Web, 100p)

ENG PL We get the source for index.php running on server: And information that we need a shell to run a flag reader in /. Intially we focused on the obvious unserialize vulnerability, but we could not figure out how to put our payload inside pickle file. The only way seemed to be using the download_image function, but wget would not save the file under selected name. While considering if this can be overriden we found out that wget behaves interestingly when the URL has some GET parameters. Spec

```php
/avatar.png" width=80 height=80 />
```

### analysis: Trendyweb (Web, 100p) (command 2)

ENG PL We get the source for index.php running on server: And information that we need a shell to run a flag reader in /. Intially we focused on the obvious unserialize vulnerability, but we could not figure out how to put our payload inside pickle file. The only way seemed to be using the download_image function, but wget would not save the file under selected name. While considering if this can be overriden we found out that wget behaves interestingly when the URL has some GET parameters. Spec

### analysis: Trendyweb (Web, 100p) (command 3)

ENG PL We get the source for index.php running on server: And information that we need a shell to run a flag reader in /. Intially we focused on the obvious unserialize vulnerability, but we could not figure out how to put our payload inside pickle file. The only way seemed to be using the download_image function, but wget would not save the file under selected name. While considering if this can be overriden we found out that wget behaves interestingly when the URL has some GET parameters. Spec

```php
/avatar.png" width=80 height=80 />
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-07-09-secuinside-ctf/trendyweb/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-07-09-secuinside-ctf/trendyweb/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
