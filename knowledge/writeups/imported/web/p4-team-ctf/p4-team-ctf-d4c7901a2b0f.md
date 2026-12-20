# web smartcat3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE3680D55E11A437`
> Repository: p4-team/ctf
> Original path: 2016-03-18-insomnihack-final/web_smartcat3/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-18-insomnihack-final/web_smartcat3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** 2016 03 18 Insomnihack Final
**Difficulty:** 

## Description

This task was another web ping utility, similar to one from the teaser. We were able to submit a text, which would then be passed to ping command, like so: ping -c 1 OUR_TEXT. This asks for shell command injection - it was not that easy though, since server filtered most metacharacters, such as $&| and others. Some special characters were allowed though - in particular, <>(). Using those, and bash's so called "process substitution" (which we found in man bash), we were able to execute commands like ping -c 1 <(ls). Note that this did not give us any output on the web interface - the server returned only whether the command succeeded or not. First problem we had to deal with, was filtering of

## Concept

This task was another web ping utility, similar to one from the teaser. We were able to submit a text, which would then be passed to ping command, like so: ping -c 1 OUR_TEXT. This asks for shell command injection - it was not that easy though, since server filtered most metacharacters, such as $&| and others. Some special characters were allowed though - in particular, <>(). Using those, and bash's so called "process substitution" (which we found in man bash), we were able to execute commands like ping -c 1 <(ls). Note that this did not give us any output on the web interface - the server returned only whether the command succeeded or not. First problem we had to deal with, was filtering of

## Objective

Reproduce the documented solution for web smartcat3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- smartcat3 (web)

## Tools

python, file, wireshark

## Phases

### analysis: smartcat3 (web)

This task was another web ping utility, similar to one from the teaser. We were able to submit a text, which would then be passed to ping command, like so: ping -c 1 OUR_TEXT. This asks for shell command injection - it was not that easy though, since server filtered most metacharacters, such as $&| and others. Some special characters were allowed though - in particular, <>(). Using those, and bash's so called "process substitution" (which we found in man bash), we were able to execute commands l

Documented artifact:
/tmp/p4Rocks)

**Expected:** Write "Give me a..." on my stdin, wait 2 seconds, and then write "... flag!". This is to make sure you can execute anything.

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-18-insomnihack-final/web_smartcat3/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-18-insomnihack-final/web_smartcat3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
