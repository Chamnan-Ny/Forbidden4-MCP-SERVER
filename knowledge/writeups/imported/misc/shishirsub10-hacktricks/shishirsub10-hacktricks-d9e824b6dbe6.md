# 1080 - Pentesting Socks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D9F9F06EC0337719`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/1080-pentesting-socks.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/1080-pentesting-socks.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

SOCKS is a protocol used for transferring data between a client and server through a proxy. The fifth version, SOCKS5, adds an optional authentication feature, allowing only authorized users to access the server. It primarily handles the proxying of TCP connections and the forwarding of UDP packets, operating at the session layer (Layer 5) of the OSI model. Default Port: 1080

## Concept

SOCKS is a protocol used for transferring data between a client and server through a proxy. The fifth version, SOCKS5, adds an optional authentication feature, allowing only authorized users to access the server. It primarily handles the proxying of TCP connections and the forwarding of UDP packets, operating at the session layer (Layer 5) of the OSI model. Default Port: 1080

## Objective

Reproduce the documented solution for 1080 - Pentesting Socks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic proxychains usage

## Tools

nmap

## Phases

### analysis: Basic proxychains usage

Setup proxy chains to use socks proxy Edit the bottom and add your proxy With auth

**Expected:** nano /etc/proxychains4.conf
...
socks5 {target_ip} 1080
...
socks5 {target_ip} 1080 username password

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/1080-pentesting-socks.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/1080-pentesting-socks.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
