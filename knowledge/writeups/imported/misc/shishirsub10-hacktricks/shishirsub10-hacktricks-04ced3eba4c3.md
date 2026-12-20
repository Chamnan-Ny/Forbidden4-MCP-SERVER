# 5800,5801,5900,5901 - Pentesting VNC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69D931C5E01012FE`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-vnc.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-vnc.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Virtual Network Computing (VNC) is a robust graphical desktop-sharing system that utilizes the Remote Frame Buffer (RFB) protocol to enable remote control and collaboration with another computer. With VNC, users can seamlessly interact with a remote computer by transmitting keyboard and mouse events bidirectionally. This allows for real-time access and facilitates efficient remote assistance or collaboration over a network. VNC usually uses ports 5800 or 5801 or 5900 or 5901.

## Concept

Virtual Network Computing (VNC) is a robust graphical desktop-sharing system that utilizes the Remote Frame Buffer (RFB) protocol to enable remote control and collaboration with another computer. With VNC, users can seamlessly interact with a remote computer by transmitting keyboard and mouse events bidirectionally. This allows for real-time access and facilitates efficient remote assistance or collaboration over a network. VNC usually uses ports 5800 or 5801 or 5900 or 5901.

## Objective

Reproduce the documented solution for 5800,5801,5900,5901 - Pentesting VNC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Decrypting VNC password

## Tools

nmap, file

## Phases

### analysis: Basic Information

Virtual Network Computing (VNC) is a robust graphical desktop-sharing system that utilizes the Remote Frame Buffer (RFB) protocol to enable remote control and collaboration with another computer. With VNC, users can seamlessly interact with a remote computer by transmitting keyboard and mouse events bidirectionally. This allows for real-time access and facilitates efficient remote assistance or collaboration over a network. VNC usually uses ports 5800 or 5801 or 5900 or 5901.

**Expected:** PORT    STATE SERVICE
5900/tcp open  vnc

### exploitation: Decrypting VNC password

Default password is stored in: \~/.vnc/passwd If you have the VNC password and it looks encrypted (a few bytes, like if it could be an encrypted password), it is probably ciphered with 3des. You can get the clear text password using https://github.com/jeroennijhof/vncpwd You can do this because the password used inside 3des to encrypt the plain-text VNC passwords was reversed years ago.\ For Windows you can also use this tool: https://www.raymond.cc/blog/download/did/232/\ I save the tool here a

```bash
make
vncpwd
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-vnc.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-vnc.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
