---
id: challenge-tcl-tac-toe-599922
name: tcl-tac-toe
description: 73 solves / 422 points Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆
category: web
triggers: [tcl-tac-toe, path_traversal, damctf 2023]
tools: [wget, file, openssl]
artifacts: [.zip]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-43d69741b46e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# tcl-tac-toe

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-43d69741b46e.json` (`TECH-31D1035185EC7D85`)
**Source validation:** `imported`

## When to use

- tcl-tac-toe
- path_traversal
- DamCTF 2023

## Steps

### 1. Enumeration

Home page: In here, we can play the Tic-Tac-Toe game: When we click one of those cells, it'll send the following POST request: Now, let's view the source code! In /Dockerfile, we see this: As you can see, it's using a web application framework called "Wapp", which is a framework for writing web applications in Tcl. Tool Command Language (Tcl) is a powerful scripting language with programming features. It is available across Unix, Windows and Mac OS platforms. Tcl is used for Web and desktop appl

```bash
┌[siunam♥earth]-(~/ctf/DamCTF-2023/web/tcl-tac-toe)-[2023.04.08|11:37:13(HKT)]
└> file tcl-tac-toe.zip
tcl-tac-toe.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/DamCTF-2023/web/tcl-tac-toe)-[2023.04.08|11:37:14(HKT)]
└> unzip tcl-tac-toe.zip
Archive:  tcl-tac-toe.zip
   creating: tcl-tac-toe/
  inflating: tcl-tac-toe/Dockerfile
   creating: tcl-tac-toe/app/
  inflating: tcl-tac-toe/app/app.tcl
   creating: tcl-tac-toe/app/static/
  inflating: tcl-tac-toe/app/static/index.css
  inflating: tcl-tac-toe/app/static/index.html
  inflating: tcl-tac-toe/app/static/index.js
```

**Expected:** [...] proc wapp-page-update_board {} { # allow cross-origin requests because otherwise the ssl reverse proxy thing breaks wapp-allow-xorigin-params # get prev_board, new_board, signature set prev_board [wapp-param prev_board] set new_board [wapp-param new_board] set signature [wapp-param signature] # verify previous board signature if [verify $prev_board $signature] { # verify move if [valid_move $prev_board $new_board] { set message {} set winner [check_win $new_board] if {$winner == "tie"} { s

### 2. Enumeration (command 2)

Home page: In here, we can play the Tic-Tac-Toe game: When we click one of those cells, it'll send the following POST request: Now, let's view the source code! In /Dockerfile, we see this: As you can see, it's using a web application framework called "Wapp", which is a framework for writing web applications in Tcl. Tool Command Language (Tcl) is a powerful scripting language with programming features. It is available across Unix, Windows and Mac OS platforms. Tcl is used for Web and desktop appl

```bash
RUN wget https://wapp.tcl-lang.org/home/zip/wapp.zip --no-check-certificate && unzip wapp.zip -d /usr/lib && echo pkg_mkIndex /usr/lib/wapp | tclsh
```

**Expected:** [...] proc wapp-page-update_board {} { # allow cross-origin requests because otherwise the ssl reverse proxy thing breaks wapp-allow-xorigin-params # get prev_board, new_board, signature set prev_board [wapp-param prev_board] set new_board [wapp-param new_board] set signature [wapp-param signature] # verify previous board signature if [verify $prev_board $signature] { # verify move if [valid_move $prev_board $new_board] { set message {} set winner [check_win $new_board] if {$winner == "tie"} { s

### 3. Enumeration (command 3)

Home page: In here, we can play the Tic-Tac-Toe game: When we click one of those cells, it'll send the following POST request: Now, let's view the source code! In /Dockerfile, we see this: As you can see, it's using a web application framework called "Wapp", which is a framework for writing web applications in Tcl. Tool Command Language (Tcl) is a powerful scripting language with programming features. It is available across Unix, Windows and Mac OS platforms. Tcl is used for Web and desktop appl Documented artifact: if [valid_move $prev_board $new_board]

**Expected:** [...] proc wapp-page-update_board {} { # allow cross-origin requests because otherwise the ssl reverse proxy thing breaks wapp-allow-xorigin-params # get prev_board, new_board, signature set prev_board [wapp-param prev_board] set new_board [wapp-param new_board] set signature [wapp-param signature] # verify previous board signature if [verify $prev_board $signature] { # verify move if [valid_move $prev_board $new_board] { set message {} set winner [check_win $new_board] if {$winner == "tie"} { s

### 4. Exploitation

In the above source code analysis, we can control prev_board, new_board, signature in /update_board POST request. Hmm... I wonder if we can forge our own signature... However, I tried that, no dice. Let's play with it! Now, what if I'm the AI (O)?* Umm... It doesn't check I'm the AI! Then I decided to *let the AI win*: Note: You'll need to replace the signature with the new_board signature, prev_board replace to new one, and add a new move in new_board. Arghh... Can I still play the game *AFTER

**Expected:** {1 2 3} {4 5 6} {7 8 9} {1 4 7} {2 5 8} {3 6 9} {1 5 9} {3 5 7}

## Placeholders to review

`HKT`, `RUN`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
