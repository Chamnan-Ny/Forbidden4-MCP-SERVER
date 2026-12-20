# CentauriKube

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1929205EF0B0245D`
> Repository: Dvd848/CTFs
> Original path: 2021_CyberArk/CentauriKube.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CyberArk/CentauriKube.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2021 CyberArk
**Difficulty:** 

## Description

Cyborg1337, we need your help! Global warming is damaging our planet, and we need to find a new place to live. Go on our spaceship and find an earth-like planet in the near star system "Alpha Centauri". The full instructions can be found by connecting to the spaceship terminal: http://{target_ip}:8080/

## Concept

Cyborg1337, we need your help! Global warming is damaging our planet, and we need to find a new place to live. Go on our spaceship and find an earth-like planet in the near star system "Alpha Centauri". The full instructions can be found by connecting to the spaceship terminal: http://{target_ip}:8080/

## Objective

Reproduce the documented solution for CentauriKube and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

curl, file, docker

## Phases

### exploitation: Solution

Let's connect to the terminal: We get a shell, and can enter different commands. The terms "namespace" and "secret" mentioned in the welcome message have relevance in the Kubernetes world, and must be a hint. Let's start by looking around a bit: We're running as root, that's good. Nothing else in the immediate area. Assuming we're running inside a Kubernetes pod, the documentation claims that we can access the API from within a pod by connecting to the API Server at kubernetes.default.svc with t

**Expected:** Earth 2104
    ,-:` \;',`'-,
  .'-;_,;  ':-;_,'
 /;   '/    ,  _`.-\
| '`. (`     /` ` \`|
|:.  `\`-.   \_   / |
|     (   `,  .`\ ;'|
 \     | .'     `-'/
  `.   ;/        .'
    `'-._____.

Welcome Aboard cyborg-1337!
Global warming threatens to ruin our planet (NAMESPACE "earth"), we already past the point of no return, we must find a new home!
You were chosen for this life-saving mission.
We need you to use the warp drive spacecraft we have (the only one, so keep it safe!) to go to "alpha-centauri" (NAMESPACE) star system.
We suspect that there is an earth-like planet orbiting the star using our telescopes: "alpha-centauri-b".
We need you to go near "alpha-centauri-b", and search for the earth-like planet. We named it "centauri1337". Figure out this SECRET and understand if we can live there.
We and everyone on Earth are counting on you,
Good Luck,

Ground Control
[cyborg-1337@earth]#
...
[cyborg-1337@earth]# whoami
root
[cyborg-1337@earth]# pwd
/home
[cyborg-1337@earth]# ls -alR
.:
total 8
drwxr-xr-x 2 root root 4096 Apr 15  2020 .
drwxr-xr-x 1 root root 4096 Jul 18 18:21 ..
...
[cyborg-1337@earth]# cat /var/run/secrets/kubernetes.io/serviceaccount/token
eyJhbGciOiJSUzI1NiIsIm

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_CyberArk/CentauriKube.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CyberArk/CentauriKube.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
