# Scavenger hunt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04F0C3F99EB8B7D3`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Scavenger_Hunt/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Scavenger_Hunt/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Checking out the link I saw this: Interesting. Usually on web ctf challenges I use my scraping tool webctf: Right, we checked out the html source. How about javascript and css? In the webctf output, we can see a .js file. Time to check it out!

## Concept

Checking out the link I saw this: Interesting. Usually on web ctf challenges I use my scraping tool webctf: Right, we checked out the html source. How about javascript and css? In the webctf output, we can see a .js file. Time to check it out!

## Objective

Reproduce the documented solution for Scavenger hunt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Website
- myjs.js
- myjs.js (command 2)
- mycss.css

## Tools

file

## Phases

### analysis: Website

Checking out the link I saw this: Interesting. Usually on web ctf challenges I use my scraping tool webctf: Right, we checked out the html source. How about javascript and css? In the webctf output, we can see a .js file. Time to check it out!

**Expected:** webctf http://mercury.picoctf.net:27393/

=============
COMMENTS
=============

[+] 1 :   Here's the first part of the flag: <REDACTED_FLAG>

=============
SCRIPTS
=============

[+] 1 : myjs.js

=============
IMAGES
=============

sources:
--------

alts:
-----

===================
INTERESTING HEADERS
===================

### analysis: myjs.js

After my little tangent, here are the contents of robots.txt:

```js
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

### analysis: myjs.js (command 2)

After my little tangent, here are the contents of robots.txt:

Documented artifact:
User-agent: *
Disallow: /index.html
# Part 3: t_0f_pl4c
# I think this is an apache server... can you Access the next flag?

### analysis: mycss.css

The second hint from the what tab was the use of css. We can check out the file!

Documented artifact:
div.container {
    width: 100%;
}

header {
    background-color: black;
    padding: 1em;
    color: white;
    clear: left;
    text-align: center;
}

body {
    font-family: Roboto;
}

h1 {
    color: white;
}

p {
    font-family: "Open Sans";
}

.tablink {
    background-color: #555;
    color: white;
    float: left;
    border: none;
    outline: none;
    cursor: pointer;
    padding: 14px 16px;
    font-size: 17px;
    width: 50%;
}

.tablink:hover {
    background-color: #777;
}

.tabcontent {
    color: #111;
    display: none;
    padding: 50px;
    text-align: center;
}

#tabintro { background-color: #ccc; }
#tababout { background-color: #ccc; }

/* CSS makes the page look nice, and yes, it also has part of the flag. Here's part 2: h4ts_4_l0 */

### analysis: .DS_Store

Now, you might be asking yourself: "What the hell? What kind of file is this?!". From what I've read, .DS_Store is a special MacOS file that stores information about the current folder. Like icon positioning etc. You may also see it if you unzip a file from a Mac user on a non-Mac computer. Kind of a token identifier of Mac computers.

Documented artifact:
Congrats! You completed the scavenger hunt. Part 5: _d375c750}

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Scavenger_Hunt/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Scavenger_Hunt/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
