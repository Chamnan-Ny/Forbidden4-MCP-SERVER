# Click Me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-925FA995816FC495`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/05 - ClickMe/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/05%20-%20ClickMe/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I created a clicker game, can you reach 10 million cookies? A simple page with a clicker game where you need to reach 10 million cookies. At first glance, it seems to require 10 million manual clicks, but the code contains an obvious vulnerability.

## Concept

By visiting the site and inspecting the source code (F12 → Sources/Elements), we find the entire game logic:

## Objective

Reproduce the documented solution for Click Me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — HTML Code Analysis
- Step 3 — Exploit via Browser Console

## Phases

### analysis: Step 1 — HTML Code Analysis

By visiting the site and inspecting the source code (F12 → Sources/Elements), we find the entire game logic:

```javascript
var num = 0;
window.onload = function () {
    var name = prompt("Inserisci il tuo nome");
    var space = document.getElementById("space");
    space.innerHTML = "Pasticceria da: " + name;
}
var cookie = document.getElementById("cookie");
function cookieClick() {
    num += 1;
    var numbers = document.getElementById("numbers");
    document.cookie = "cookies="+num;
    numbers.innerHTML = num;
}
```

### exploitation: Step 3 — Exploit via Browser Console

Open your browser's console (F12 → Console) and execute the following command:

```javascript
num = 10000000;
document.getElementById("numbers").innerHTML = num;
document.cookie = "cookies=10000000";
```

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/05 - ClickMe/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/05%20-%20ClickMe/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
