# Redirecting...

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43A9B74FA4DD3664`
> Repository: Dvd848/CTFs
> Original path: 2025_AppSec-IL/L33tChess.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_AppSec-IL/L33tChess.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2025 AppSec IL
**Difficulty:** 

## Description

The board is set, the pieces are in place: but one careless move gives you control. Can you find the exploit and checkmate the app? The application sources were attached. Click to view sources...

## Concept

The board is set, the pieces are in place: but one careless move gives you control. Can you find the exploit and checkmate the app? The application sources were attached. Click to view sources...

## Objective

Reproduce the documented solution for Redirecting... and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, file

## Phases

### exploitation: Solution

This is a simple interactive chess application backed by the python chess package. When we make a move, the GUI will trigger a request to the /move API behind the scenes. This API reads the move parameter provided by the GUI (which is supposed to be the combination of the from and to locations representing the move, e.g. d2d4). It is then passed to describe_move, which passes it directly to chess.Move.from_uci(move_uci). Let's see what happens when we make an illegal move: The text from our ille

```bash
┌──(user@kali3)-[/media/sf_CTFs/appsec/L33tChess]
└─$ curl 'https://l33tchess.appsecil.ctf.today/reset' --cookie cookie.txt --cookie-jar cookie.txt -s

html

Redirecting...

You should be redirected automatically to the target URL: [/](/). If not, click the link.

┌──(user@kali3)-[/media/sf_CTFs/appsec/L33tChess]
└─$ curl 'https://l33tchess.appsecil.ctf.today/move' --cookie cookie.txt --cookie-jar cookie.txt -X POST -H 'Content-Type: application/json' -L --data-raw '{"move":"d2d4"}'
html

405 Method Not Allowed
Method Not Allowed
The method is not allowed for the requested URL.

┌──(user@kali3)-[/media/sf_CTFs/appsec/L33tChess]
└─$ curl 'https://l33tchess.appsecil.ctf.today/' --cookie cookie.txt --cookie-jar cookie.txt -s | grep msg
 #msg {
 Turn: Blackmoving the white pawn from d2 to d4
```

### exploitation: Solution (command 2)

This is a simple interactive chess application backed by the python chess package. When we make a move, the GUI will trigger a request to the /move API behind the scenes. This API reads the move parameter provided by the GUI (which is supposed to be the combination of the from and to locations representing the move, e.g. d2d4). It is then passed to describe_move, which passes it directly to chess.Move.from_uci(move_uci). Let's see what happens when we make an illegal move: The text from our ille

```bash
┌──(user@kali3)-[/media/sf_CTFs/appsec/L33tChess]
└─$ curl 'https://l33tchess.appsecil.ctf.today/move' --cookie cookie.txt --cookie-jar cookie.txt -X POST -H 'Content-Type: application/json' -L --data-raw '{"move":"test"}'
html

405 Method Not Allowed
Method Not Allowed
The method is not allowed for the requested URL.

┌──(user@kali3)-[/media/sf_CTFs/appsec/L33tChess]
└─$ curl 'https://l33tchess.appsecil.ctf.today/' --cookie cookie.txt --cookie-jar cookie.txt -s | grep msg
 #msg {
 Turn: Blackinvalid uci: 'test'
```

### exploitation: Solution (command 3)

This is a simple interactive chess application backed by the python chess package. When we make a move, the GUI will trigger a request to the /move API behind the scenes. This API reads the move parameter provided by the GUI (which is supposed to be the combination of the from and to locations representing the move, e.g. d2d4). It is then passed to describe_move, which passes it directly to chess.Move.from_uci(move_uci). Let's see what happens when we make an illegal move: The text from our ille

```python
try:
 move = chess.Move.from_uci(move_uci)
 # ...
 except Exception as e:
 return ''+str(e)+''
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2025_AppSec-IL/L33tChess.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_AppSec-IL/L33tChess.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
