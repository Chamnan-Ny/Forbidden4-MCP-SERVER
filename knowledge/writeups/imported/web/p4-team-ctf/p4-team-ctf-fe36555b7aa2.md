# web 100 babyfirst

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E006AA4391AE8DE1`
> Repository: p4-team/ctf
> Original path: 2015-10-18-hitcon/web_100_babyfirst/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-18-hitcon/web_100_babyfirst/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2015 10 18 Hitcon
**Difficulty:** 

## Description

ENG Po połączeniu się pod podany url wyświetla się nam taka strona: Program tworzy folder "sandbox/NASZE_IP" oraz chdiruje do niego. Możemy wyświetlić zawartość tego folderu nawigując w przeglądarce do http://{target_ip}/sandbox/NASZE_IP. Straciliśmy w tym momencie dużo czasu na zgadywanie co robi /bin/orange (cóż, okazuje się że nic - był to link symboliczny do /bin/true). Ale później zaczeliśmy myśleć, w jaki sposób można ominąć preg_match() - bo to jedyny sposób jaki widzieliśmy. Próbowaliśmy różnych rzeczy, ale ostatecznie zauważyliśmy bardzo ciekawą rzecz - jeśli ostatnim bajtem wyrazu jest \n, przechodzi on ten check. Co to oznacza? Że możemy zmusić exec do wykonania czegoś takiego:

## Concept

ENG Po połączeniu się pod podany url wyświetla się nam taka strona: Program tworzy folder "sandbox/NASZE_IP" oraz chdiruje do niego. Możemy wyświetlić zawartość tego folderu nawigując w przeglądarce do http://{target_ip}/sandbox/NASZE_IP. Straciliśmy w tym momencie dużo czasu na zgadywanie co robi /bin/orange (cóż, okazuje się że nic - był to link symboliczny do /bin/true). Ale później zaczeliśmy myśleć, w jaki sposób można ominąć preg_match() - bo to jedyny sposób jaki widzieliśmy. Próbowaliśmy różnych rzeczy, ale ostatecznie zauważyliśmy bardzo ciekawą rzecz - jeśli ostatnim bajtem wyrazu jest \n, przechodzi on ten check. Co to oznacza? Że możemy zmusić exec do wykonania czegoś takiego:

## Objective

Reproduce the documented solution for web 100 babyfirst and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- PL (command 2)
- PL (command 3)
- ENG version

## Tools

wget, file

## Phases

### analysis: PL

ENG Po połączeniu się pod podany url wyświetla się nam taka strona: Program tworzy folder "sandbox/NASZE_IP" oraz chdiruje do niego. Możemy wyświetlić zawartość tego folderu nawigując w przeglądarce do http://{target_ip}/sandbox/NASZE_IP. Straciliśmy w tym momencie dużo czasu na zgadywanie co robi /bin/orange (cóż, okazuje się że nic - był to link symboliczny do /bin/true). Ale później zaczeliśmy myśleć, w jaki sposób można ominąć preg_match() - bo to jedyny sposób jaki widzieliśmy. Próbowaliś

### analysis: PL (command 2)

ENG Po połączeniu się pod podany url wyświetla się nam taka strona: Program tworzy folder "sandbox/NASZE_IP" oraz chdiruje do niego. Możemy wyświetlić zawartość tego folderu nawigując w przeglądarce do http://{target_ip}/sandbox/NASZE_IP. Straciliśmy w tym momencie dużo czasu na zgadywanie co robi /bin/orange (cóż, okazuje się że nic - był to link symboliczny do /bin/true). Ale później zaczeliśmy myśleć, w jaki sposób można ominąć preg_match() - bo to jedyny sposób jaki widzieliśmy. Próbowaliś

```bash
/bin/orange a
touch cat
```

### analysis: PL (command 3)

ENG Po połączeniu się pod podany url wyświetla się nam taka strona: Program tworzy folder "sandbox/NASZE_IP" oraz chdiruje do niego. Możemy wyświetlić zawartość tego folderu nawigując w przeglądarce do http://{target_ip}/sandbox/NASZE_IP. Straciliśmy w tym momencie dużo czasu na zgadywanie co robi /bin/orange (cóż, okazuje się że nic - był to link symboliczny do /bin/true). Ale później zaczeliśmy myśleć, w jaki sposób można ominąć preg_match() - bo to jedyny sposób jaki widzieliśmy. Próbowaliś

Documented artifact:
mkdir exploit
cd exploit
wget 92775836
tar cvf archived exploit
php archived

### analysis: ENG version

After connecting to the provided url we get the following page: The program creates a directory: "sandbox/OUR_IP" and chdirs to it. We can list contents of the folder in a browser by navigating to http://{target_ip}/sandbox/OUR_IP. We lost a lot of time at this moment by guessing what /bin/orange does (well, it turns out it does nothing, it's just a symbolic link to /bin/true). But then we started to think about how to bypass the preg_match() check - seeing as it was the only possible way. We

### analysis: ENG version (command 2)

After connecting to the provided url we get the following page: The program creates a directory: "sandbox/OUR_IP" and chdirs to it. We can list contents of the folder in a browser by navigating to http://{target_ip}/sandbox/OUR_IP. We lost a lot of time at this moment by guessing what /bin/orange does (well, it turns out it does nothing, it's just a symbolic link to /bin/true). But then we started to think about how to bypass the preg_match() check - seeing as it was the only possible way. We

```bash
/bin/orange a
touch cat
```

### analysis: ENG version (command 3)

After connecting to the provided url we get the following page: The program creates a directory: "sandbox/OUR_IP" and chdirs to it. We can list contents of the folder in a browser by navigating to http://{target_ip}/sandbox/OUR_IP. We lost a lot of time at this moment by guessing what /bin/orange does (well, it turns out it does nothing, it's just a symbolic link to /bin/true). But then we started to think about how to bypass the preg_match() check - seeing as it was the only possible way. We

Documented artifact:
mkdir exploit
cd exploit
wget 92775836
tar cvf archived exploit
php archived

## Source

- Repository: `p4-team/ctf`
- Path: `2015-10-18-hitcon/web_100_babyfirst/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-18-hitcon/web_100_babyfirst/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
