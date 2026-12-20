# Re:Zero

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E426B365DC21F32`
> Repository: siunam321/CTF-Writeups
> Original path: HKCERT-CTF-2023/web/Re-Zero/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2023/web/Re-Zero/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** HKCERT CTF 2023
**Difficulty:** 

## Description

210 solves / 150 points Author: GonJK Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

210 solves / 150 points Author: GonJK Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Re:Zero and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Exploitation
- Exploitation (command 2)

## Phases

### enumeration: Enumeration

In this challenge, we can go to a web application: In here, we can play a multiplayer game called "BrowserQuest". BrowserQuest is a tribute to classic video-games with a multiplayer twist. You play as a young warrior driven by the thrill of adventure. No princess to save here, just a dangerous world filled with treasures to discover. And it’s all done in glorious HTML5 and JavaScript. (from https://hacks.mozilla.org/2012/03/browserquest/) Without further ado, let's dive into the game! After clic

**Expected:** {"hasAlreadyPlayed":true,"player":{"name":"siunam","weapon":"sword1","armor":"clotharmor","image":"data:image/png;base64,iVBORw0[...]ggg=="},"achievements":{"unlocked":[],"ratCount":0,"skeletonCount":0,"totalKills":0,"totalDmg":0,"totalRevives":0}}
...
{
    "hasAlreadyPlayed": true,
    "player":
    {
        "name": "siunam",
        "weapon": "sword1",
        "armor": "clotharmor",
        "image": "data:image/png;base64,iVBORw0[...]ggg=="
    },
    "achievements":
    {
        "unlocked":
        [],
        "ratCount": 0,
        "skeletonCount": 0,
        "totalKills": 0,
        "totalDmg": 0,
        "totalRevives": 0
    }
}

### exploitation: Exploitation

But before we do that, we need to know the format of the achievements. So let's try to talk to an NPC and get a sample: Then, view the local storage data key's value again: Now we know the format of the achievements! Let's modify that! Finally, copy and paste the above modified JSON data, and refresh the page: We got the flag! Flag: <REDACTED_FLAG>

Documented artifact:
{
    "hasAlreadyPlayed": true,
    "player":
    {
        "name": "siunam",
        "weapon": "sword1",
        "armor": "clotharmor",
        "image": "data:image/png;base64,iVBORw0[...]ggg=="
    },
    "achievements":
    {
        "unlocked":
        [
            4
        ],
        "ratCount": 0,
        "skeletonCount": 0,
        "totalKills": 0,
        "totalDmg": 0,
        "totalRevives": 0
    }
}

### exploitation: Exploitation (command 2)

But before we do that, we need to know the format of the achievements. So let's try to talk to an NPC and get a sample: Then, view the local storage data key's value again: Now we know the format of the achievements! Let's modify that! Finally, copy and paste the above modified JSON data, and refresh the page: We got the flag! Flag: <REDACTED_FLAG>

Documented artifact:
{
    "hasAlreadyPlayed": true,
    "player":
    {
        "name": "siunam",
        "weapon": "sword1",
        "armor": "clotharmor",
        "image": "data:image/png;base64,iVBORw0[...]ggg=="
    },
    "achievements":
    {
        "unlocked":
        [
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20
        ],
        "ratCount": 0,
        "skeletonCount": 0,
        "totalKills": 0,
        "totalDmg": 0,
        "totalRevives": 0
    }
}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HKCERT-CTF-2023/web/Re-Zero/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2023/web/Re-Zero/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
