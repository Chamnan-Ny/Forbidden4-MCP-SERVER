---
id: challenge-scavenger-hunt-413437
name: Scavenger hunt (daca81)
description: Checking out the link I saw this: Interesting. Usually on web ctf challenges I use my scraping tool webctf: Right, we checked out the html source. How about javascript and css? In the webctf output, we can see a .js file. Time to check it out!
category: web
triggers: [scavenger hunt, general, unknown, scavenger, hunt]
tools: [file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-077f3a8f6c0f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Scavenger hunt

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-077f3a8f6c0f.json` (`TECH-04F0C3F99EB8B7D3`)
**Source validation:** `imported`

## When to use

- Scavenger hunt
- general
- Unknown

## Steps

### 1. Website

Checking out the link I saw this: Interesting. Usually on web ctf challenges I use my scraping tool webctf: Right, we checked out the html source. How about javascript and css? In the webctf output, we can see a .js file. Time to check it out!

**Expected:** webctf http://mercury.picoctf.net:27393/ ============= COMMENTS ============= [+] 1 : Here's the first part of the flag: <REDACTED_FLAG> ============= SCRIPTS ============= [+] 1 : myjs.js ============= IMAGES ============= sources: -------- alts: ----- =================== INTERESTING HEADERS ===================

### 2. myjs.js

After my little tangent, here are the contents of robots.txt:

```bash
function openTab(tabName,elmnt,color) {
    var i, tabcontent, tablinks;
    tabcontent = document.getElementsByClassName("tabcontent");
    for (i = 0; i < tabcontent.length; i++) {
	tabcontent[i].style.display = "none";
    }
    tablinks = document.getElementsByClassName("tablink");
    for (i = 0; i < tablinks.length; i++) {
	tablinks[i].style.backgroundColor = "";
    }
    document.getElementById(tabName).style.display = "block";
    if(elmnt.style != null) {
	elmnt.style.backgroundColor = color;
    }
}

window.onload = function() {
    openTab('tabintro', this, '#222');
}

/* How can I keep Google from indexing my website? */
```

### 3. myjs.js (command 2)

After my little tangent, here are the contents of robots.txt: Documented artifact: User-agent: * Disallow: /index.html # Part 3: t_0f_pl4c # I think this is an apache server... can you Access the next flag?

### 4. mycss.css

The second hint from the what tab was the use of css. We can check out the file! Documented artifact: div.container { width: 100%; } header { background-color: black; padding: 1em; color: white; clear: left; text-align: center; } body { font-family: Roboto; } h1 { color: white; } p { font-family: "Open Sans"; } .tablink { background-color: #555; color: white; float: left; border: none; outline: none; cursor: pointer; padding: 14px 16px; font-size: 17px; width: 50%; } .tablink:hover { background-color: #777; } .tabcontent { color: #111; display: none; padding: 50px; text-align: center; } #tabintro { background-color: #ccc; } #tababout { background-color: #ccc; } /* CSS makes the page look nice, and yes, it also has part of the flag. Here's part 2: h4ts_4_l0 */

### 5. .DS_Store

Now, you might be asking yourself: "What the hell? What kind of file is this?!". From what I've read, .DS_Store is a special MacOS file that stores information about the current folder. Like icon positioning etc. You may also see it if you unzip a file from a Mac user on a non-Mac computer. Kind of a token identifier of Mac computers. Documented artifact: Congrats! You completed the scavenger hunt. Part 5: _d375c750}

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
