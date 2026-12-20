# macOS Useful Commands

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92C5FDE6D8AC699D`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-useful-commands.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-useful-commands.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

MacPEAS: https://github.com/carlospolop/PEASS-ng/tree/master/linPEAS Metasploit: https://github.com/rapid7/metasploit-framework/blob/master/modules/post/osx/gather/enum\_osx.rb SwiftBelt: https://github.com/cedowens/SwiftBelt

## Concept

MacPEAS: https://github.com/carlospolop/PEASS-ng/tree/master/linPEAS Metasploit: https://github.com/rapid7/metasploit-framework/blob/master/modules/post/osx/gather/enum\_osx.rb SwiftBelt: https://github.com/cedowens/SwiftBelt

## Objective

Reproduce the documented solution for macOS Useful Commands and recover the flag.

## Prerequisites

- Install: brew install

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installed Software & Services

## Tools

file

## Phases

### analysis: Installed Software & Services

Check for suspicious applications installed and privileges over the.installed resources:

Documented artifact:
system_profiler SPApplicationsDataType #Installed Apps
system_profiler SPFrameworksDataType #Instaled framework
lsappinfo list #Installed Apps
launchctl list #Services

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-useful-commands.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-useful-commands.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
