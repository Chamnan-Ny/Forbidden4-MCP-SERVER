# Weekands of hacker (web 150)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C25A8A7C2EBB674`
> Repository: p4-team/ctf
> Original path: 2017-08-25-hackit/web150/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/web150/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2017 08 25 Hackit
**Difficulty:** 

## Description

PL This was a very poor and stupid task. We don't get anything here, we just have to look for something strange. It was technically trivial, but tedious to find the actual task. After the hint was relased we moved our focus to the main page of the CTF Dashboard. There were some fancy linux consoles in html with animations, which seems to match the hint. We browsed through the files there and we found one which was interesting -> https://ctf.com.ua/js/jquery.js The interesting part was that it's not jquery at all. It's the JS code which is running the consoles animations. Once we go through it there is an interesting part: It seems if we match the condition, one of the consoles will show "acc

## Concept

PL This was a very poor and stupid task. We don't get anything here, we just have to look for something strange. It was technically trivial, but tedious to find the actual task. After the hint was relased we moved our focus to the main page of the CTF Dashboard. There were some fancy linux consoles in html with animations, which seems to match the hint. We browsed through the files there and we found one which was interesting -> https://ctf.com.ua/js/jquery.js The interesting part was that it's not jquery at all. It's the JS code which is running the consoles animations. Once we go through it there is an interesting part: It seems if we match the condition, one of the consoles will show "acc

## Objective

Reproduce the documented solution for Weekands of hacker (web 150) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)
- ENG (command 3)
- PL version

## Tools

python

## Phases

### analysis: ENG

PL This was a very poor and stupid task. We don't get anything here, we just have to look for something strange. It was technically trivial, but tedious to find the actual task. After the hint was relased we moved our focus to the main page of the CTF Dashboard. There were some fancy linux consoles in html with animations, which seems to match the hint. We browsed through the files there and we found one which was interesting -> https://ctf.com.ua/js/jquery.js The interesting part was that it's

```js
typer:function(key){
        $m=[70,70,71,79,86,74,71,83,80,74,77,86,81,95];//times alt is pressed for Access Granted
        $c=Typer.counter-211;if (!Typer.failed&// speed of the Typer
        $c>=0){if (!(key==$m[$c]-$c)){Typer.failed=true;// remove all existing popu
        Typer.makeDenied();}if($c+1==$m.length){Typer.makeAccess()}}// remove all existing popuccess();
    },
```

**Expected:** show "access granted" popup.

### analysis: ENG (command 2)

PL This was a very poor and stupid task. We don't get anything here, we just have to look for something strange. It was technically trivial, but tedious to find the actual task. After the hint was relased we moved our focus to the main page of the CTF Dashboard. There were some fancy linux consoles in html with animations, which seems to match the hint. We browsed through the files there and we found one which was interesting -> https://ctf.com.ua/js/jquery.js The interesting part was that it's

Documented artifact:
$m=[70,70,71,79,86,74,71,83,80,74,77,86,81,95]
//
if key==$m[$c]-$c)`

**Expected:** show "access granted" popup.

### analysis: ENG (command 3)

PL This was a very poor and stupid task. We don't get anything here, we just have to look for something strange. It was technically trivial, but tedious to find the actual task. After the hint was relased we moved our focus to the main page of the CTF Dashboard. There were some fancy linux consoles in html with animations, which seems to match the hint. We browsed through the files there and we found one which was interesting -> https://ctf.com.ua/js/jquery.js The interesting part was that it's

```python
"".join([chr(c-i) for i,c in enumerate([70,70,71,79,86,74,71,83,80,74,77,86,81,95])])
```

**Expected:** show "access granted" popup.

### analysis: PL version

To było dość słabe i głupie zadanie. Nie dostajemy tutaj nic i musimy poszukać sobie czegoś dziwnego. Zadanie było technicznie trywialne ale problemem było samo znalezienie zadania. Po udostępnieniu podpowiedzi skierowaliśmy się do głownej strony CTFa, gdzie były linuxowe konsole w htmlu z jakimiś animacjami, co pasowało to podpowiedzi. Przeglądając pliki na stronie trafiliśmy na jeden ciekawy -> https://ctf.com.ua/js/jquery.js Ciekawe jest to, że to wcale nie jquery. To kod generujący animacje

```js
typer:function(key){
        $m=[70,70,71,79,86,74,71,83,80,74,77,86,81,95];//times alt is pressed for Access Granted
        $c=Typer.counter-211;if (!Typer.failed&// speed of the Typer
        $c>=0){if (!(key==$m[$c]-$c)){Typer.failed=true;// remove all existing popu
        Typer.makeDenied();}if($c+1==$m.length){Typer.makeAccess()}}// remove all existing popuccess();
    },
```

### analysis: PL version (command 2)

To było dość słabe i głupie zadanie. Nie dostajemy tutaj nic i musimy poszukać sobie czegoś dziwnego. Zadanie było technicznie trywialne ale problemem było samo znalezienie zadania. Po udostępnieniu podpowiedzi skierowaliśmy się do głownej strony CTFa, gdzie były linuxowe konsole w htmlu z jakimiś animacjami, co pasowało to podpowiedzi. Przeglądając pliki na stronie trafiliśmy na jeden ciekawy -> https://ctf.com.ua/js/jquery.js Ciekawe jest to, że to wcale nie jquery. To kod generujący animacje

Documented artifact:
$m=[70,70,71,79,86,74,71,83,80,74,77,86,81,95]
//
if key==$m[$c]-$c)`

### analysis: PL version (command 3)

To było dość słabe i głupie zadanie. Nie dostajemy tutaj nic i musimy poszukać sobie czegoś dziwnego. Zadanie było technicznie trywialne ale problemem było samo znalezienie zadania. Po udostępnieniu podpowiedzi skierowaliśmy się do głownej strony CTFa, gdzie były linuxowe konsole w htmlu z jakimiś animacjami, co pasowało to podpowiedzi. Przeglądając pliki na stronie trafiliśmy na jeden ciekawy -> https://ctf.com.ua/js/jquery.js Ciekawe jest to, że to wcale nie jquery. To kod generujący animacje

```python
"".join([chr(c-i) for i,c in enumerate([70,70,71,79,86,74,71,83,80,74,77,86,81,95])])
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-08-25-hackit/web150/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/web150/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
