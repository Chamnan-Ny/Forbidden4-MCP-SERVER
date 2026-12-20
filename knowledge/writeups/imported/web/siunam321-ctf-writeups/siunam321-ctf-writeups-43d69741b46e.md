# tcl-tac-toe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31D1035185EC7D85`
> Repository: siunam321/CTF-Writeups
> Original path: DamCTF-2023/web/tcl-tac-toe/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DamCTF-2023/web/tcl-tac-toe/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** DamCTF 2023
**Difficulty:** 

## Description

73 solves / 422 points Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Concept

73 solves / 422 points Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Objective

Reproduce the documented solution for tcl-tac-toe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)
- Exploitation

## Tools

wget, file, openssl

## Phases

### enumeration: Enumeration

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

**Expected:** [...]
proc wapp-page-update_board {} {
    # allow cross-origin requests because otherwise the ssl reverse proxy thing breaks
    wapp-allow-xorigin-params
    # get prev_board, new_board, signature
    set prev_board [wapp-param prev_board]
    set new_board [wapp-param new_board]
    set signature [wapp-param signature]

    # verify previous board signature
    if [verify $prev_board $signature] {
        # verify move
        if [valid_move $prev_board $new_board] {
            set message {}
            set winner [check_win $new_board]
            if {$winner == "tie"} {
                set message "Cat's game!"
            } elseif {$winner == "X"} {
                set flag [get_file_contents "../flag"]
                set message "Impossible! You won against the unbeatable AI! $flag"
            } elseif {$winner == "O"} {
                set message "Haha I win!"
            } else {
                set new_board [computer_make_move $new_board]
                # Check if comp
...
[...]
proc sign {msg} {
    return [exec << $msg openssl dgst -sha256 -sign key.pem -hex -r | cut -d { } -f1]
}

proc verify {msg signature} {
    return [expr {[sign $msg] == $signature}]
}
[...

### enumeration: Enumeration (command 2)

Home page: In here, we can play the Tic-Tac-Toe game: When we click one of those cells, it'll send the following POST request: Now, let's view the source code! In /Dockerfile, we see this: As you can see, it's using a web application framework called "Wapp", which is a framework for writing web applications in Tcl. Tool Command Language (Tcl) is a powerful scripting language with programming features. It is available across Unix, Windows and Mac OS platforms. Tcl is used for Web and desktop appl

```bash
RUN wget https://wapp.tcl-lang.org/home/zip/wapp.zip --no-check-certificate && unzip wapp.zip -d /usr/lib && echo pkg_mkIndex /usr/lib/wapp | tclsh
```

**Expected:** [...]
proc wapp-page-update_board {} {
    # allow cross-origin requests because otherwise the ssl reverse proxy thing breaks
    wapp-allow-xorigin-params
    # get prev_board, new_board, signature
    set prev_board [wapp-param prev_board]
    set new_board [wapp-param new_board]
    set signature [wapp-param signature]

    # verify previous board signature
    if [verify $prev_board $signature] {
        # verify move
        if [valid_move $prev_board $new_board] {
            set message {}
            set winner [check_win $new_board]
            if {$winner == "tie"} {
                set message "Cat's game!"
            } elseif {$winner == "X"} {
                set flag [get_file_contents "../flag"]
                set message "Impossible! You won against the unbeatable AI! $flag"
            } elseif {$winner == "O"} {
                set message "Haha I win!"
            } else {
                set new_board [computer_make_move $new_board]
                # Check if comp
...
[...]
proc sign {msg} {
    return [exec << $msg openssl dgst -sha256 -sign key.pem -hex -r | cut -d { } -f1]
}

proc verify {msg signature} {
    return [expr {[sign $msg] == $signature}]
}
[...

### enumeration: Enumeration (command 3)

Home page: In here, we can play the Tic-Tac-Toe game: When we click one of those cells, it'll send the following POST request: Now, let's view the source code! In /Dockerfile, we see this: As you can see, it's using a web application framework called "Wapp", which is a framework for writing web applications in Tcl. Tool Command Language (Tcl) is a powerful scripting language with programming features. It is available across Unix, Windows and Mac OS platforms. Tcl is used for Web and desktop appl

Documented artifact:
if [valid_move $prev_board $new_board]

**Expected:** [...]
proc wapp-page-update_board {} {
    # allow cross-origin requests because otherwise the ssl reverse proxy thing breaks
    wapp-allow-xorigin-params
    # get prev_board, new_board, signature
    set prev_board [wapp-param prev_board]
    set new_board [wapp-param new_board]
    set signature [wapp-param signature]

    # verify previous board signature
    if [verify $prev_board $signature] {
        # verify move
        if [valid_move $prev_board $new_board] {
            set message {}
            set winner [check_win $new_board]
            if {$winner == "tie"} {
                set message "Cat's game!"
            } elseif {$winner == "X"} {
                set flag [get_file_contents "../flag"]
                set message "Impossible! You won against the unbeatable AI! $flag"
            } elseif {$winner == "O"} {
                set message "Haha I win!"
            } else {
                set new_board [computer_make_move $new_board]
                # Check if comp
...
[...]
proc sign {msg} {
    return [exec << $msg openssl dgst -sha256 -sign key.pem -hex -r | cut -d { } -f1]
}

proc verify {msg signature} {
    return [expr {[sign $msg] == $signature}]
}
[...

### exploitation: Exploitation

In the above source code analysis, we can control prev_board, new_board, signature in /update_board POST request. Hmm... I wonder if we can forge our own signature... However, I tried that, no dice. Let's play with it! Now, what if I'm the AI (O)?* Umm... It doesn't check I'm the AI! Then I decided to *let the AI win*: Note: You'll need to replace the signature with the new_board signature, prev_board replace to new one, and add a new move in new_board. Arghh... Can I still play the game *AFTER

**Expected:** {1 2 3}
{4 5 6}
{7 8 9}
{1 4 7}
{2 5 8}
{3 6 9}
{1 5 9}
{3 5 7}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DamCTF-2023/web/tcl-tac-toe/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DamCTF-2023/web/tcl-tac-toe/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
