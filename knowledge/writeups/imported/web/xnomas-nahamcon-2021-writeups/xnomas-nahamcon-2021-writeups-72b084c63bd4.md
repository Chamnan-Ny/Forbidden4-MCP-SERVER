# Meet the team

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-59924F2E8B28AE74`
> Repository: xnomas/Nahamcon-2021-Writeups
> Original path: The-Mission/Meet-The-Team/README.md
> Source: https://github.com/xnomas/Nahamcon-2021-Writeups/blob/b043e15b29b0613b1f5748449a934c4a180fcdf8/The-Mission/Meet-The-Team/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

We have to recover the list! Again we can use webctf to find hints: But nope! Time to go deeper! .git/logs/, also nothing. How about .git/logs/HEAD?

## Concept

We have to recover the list! Again we can use webctf to find hints: But nope! Time to go deeper! .git/logs/, also nothing. How about .git/logs/HEAD?

## Objective

Reproduce the documented solution for Meet the team and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Page
- Page (command 2)
- Dumping
- Dumping (command 2)

## Tools

git

## Phases

### analysis: Page

We have to recover the list! Again we can use webctf to find hints: But nope! Time to go deeper! .git/logs/, also nothing. How about .git/logs/HEAD?

Documented artifact:
0000000000000000000000000000000000000000 1142cc3145fdba8d9eb8f9c9e7ee79bdfda64d9a Leo Rison  1614124430 -0500	commit (initial): Added initial assets and landing page
1142cc3145fdba8d9eb8f9c9e7ee79bdfda64d9a 87b17a86409582c162e260795afdf104dc1d46b1 Leo Rison  1614124968 -0500	commit: Added the Meet The Team page
87b17a86409582c162e260795afdf104dc1d46b1 8e9e7afad5d1f7c6c3dcf322a3a94aeebc1e0073 Leo Rison  1614125173 -0500	commit: Management said I need to remove the team details so I redacted that page and added it to robots.txt
8e9e7afad5d1f7c6c3dcf322a3a94aeebc1e0073 87b17a86409582c162e260795afdf104dc1d46b1 Leo Rison  1614125488 -0500	checkout: moving from master to 87b17a
87b17a86409582c162e260795afdf104dc1d46b1 0780dea9ede681b1e4276d74740bb11056d97c39 Leo Rison  1614125881 -0500	commit: Management said I need to remove the team details so I redacted that page and added it to robots.txt
0780dea9ede681b1e4276d74740bb11056d97c39 87b17a86409582c162e260795afdf104dc1d46b1 Leo Rison  1614125918 -0500	chec

**Expected:** webctf https://constellations.page/meet-the-team.html

=============
COMMENTS
=============

[+] 1 :   Vela, can we please stop sharing our version control software out on the public internet?  <----
[+] 2 :   Bootstrap core CSS
[+] 3 :   Custom fonts for this template
[+] 4 :   Custom styles for this template
[+] 5 :   Navigation
[+] 6 :   Header
[+] 7 :   About Section
[+] 8 :   Contact Section
[+] 9 :   Footer
[+] 10 :   Bootstrap core JavaScript
[+] 11 :   Plugin JavaScript
[+] 12 :   Custom scripts for this template

=============
SCRIPTS
=============

[+] 1 : assets/vendor/jquery/jquery.min.js
[+] 2 : assets/vendor/bootstrap/js/bootstrap.bundle.min.js
[+] 3 : assets/vendor/jquery-easing/jquery.easing.min.js
[+] 4 : assets/js/grayscale.min.js

=============
IMAGES
=============

sources:
--------
[+] 1 : assets/img/laptop.png

alts:
-----
[+] 1 :

===================
INTERESTING HEADERS
===================

Server : Apache/2.4.25 (Debian)

### analysis: Page (command 2)

We have to recover the list! Again we can use webctf to find hints: But nope! Time to go deeper! .git/logs/, also nothing. How about .git/logs/HEAD?

Documented artifact:
1142cc3145fdba8d9eb8f9c9e7ee79bdfda64d9a 4c88ac1c56fe228267cf415c3ef87d7c3b8abd60 Leo Rison  1614125972 -0500	commit: Added the Meet The Team page

**Expected:** webctf https://constellations.page/meet-the-team.html

=============
COMMENTS
=============

[+] 1 :   Vela, can we please stop sharing our version control software out on the public internet?  <----
[+] 2 :   Bootstrap core CSS
[+] 3 :   Custom fonts for this template
[+] 4 :   Custom styles for this template
[+] 5 :   Navigation
[+] 6 :   Header
[+] 7 :   About Section
[+] 8 :   Contact Section
[+] 9 :   Footer
[+] 10 :   Bootstrap core JavaScript
[+] 11 :   Plugin JavaScript
[+] 12 :   Custom scripts for this template

=============
SCRIPTS
=============

[+] 1 : assets/vendor/jquery/jquery.min.js
[+] 2 : assets/vendor/bootstrap/js/bootstrap.bundle.min.js
[+] 3 : assets/vendor/jquery-easing/jquery.easing.min.js
[+] 4 : assets/js/grayscale.min.js

=============
IMAGES
=============

sources:
--------
[+] 1 : assets/img/laptop.png

alts:
-----
[+] 1 :

===================
INTERESTING HEADERS
===================

Server : Apache/2.4.25 (Debian)

### exfiltration: Dumping

I used this tool, specificaly gitdumper.sh:

```bash
cd git; cd .git; git log

commit 4c88ac1c56fe228267cf415c3ef87d7c3b8abd60
Author: Leo Rison 
Date: Tue Feb 23 18:53:50 2021 -0500

    Added the Meet The Team page
```

**Expected:** gitdumper.sh https://constellations.page/.git/ git

### exfiltration: Dumping (command 2)

I used this tool, specificaly gitdumper.sh:

Documented artifact:
<REDACTED_FLAG> -->

**Expected:** gitdumper.sh https://constellations.page/.git/ git

## Source

- Repository: `xnomas/Nahamcon-2021-Writeups`
- Path: `The-Mission/Meet-The-Team/README.md`
- Commit: `b043e15b29b0613b1f5748449a934c4a180fcdf8`
- URL: https://github.com/xnomas/Nahamcon-2021-Writeups/blob/b043e15b29b0613b1f5748449a934c4a180fcdf8/The-Mission/Meet-The-Team/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
