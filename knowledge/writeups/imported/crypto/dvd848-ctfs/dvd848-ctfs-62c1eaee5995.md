# Episode 5: Challenge 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4924AE128A8240FB`
> Repository: Dvd848/CTFs
> Original path: 2022_H4CK1NG_G00GL3/e05c02.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_H4CK1NG_G00GL3/e05c02.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2022 H 4 CK 1 NG G 00 GL 3
**Difficulty:** 

## Description

Get the jump on your enemies in this side scrolling game. https://pzero-adventures-web.h4ck.ctfcompetition.com/ Hint: Can you score lower than zero? The sources were attached. Click to expand app.py import re from flask import Flask, request from flask_json import FlaskJSON, json_response from util import verify, sign as _sign KEY_ID = 'pzero-adventures' FLAG = 'REDACTED' app = Flask(name) json = FlaskJSON(app) json.init_app(app) highscores = [] @app.route("/") def main(): return open('index.html').read() @app.route("/api/highscores") def get_highscores(): global highscores return json_response(200, data_=[{ 'name': h.get('name'), 'score': h.get('score') } for h in highscores]) @app.route("/api/highscores", methods=["post"]) def post_highscore(): global highscores data = request.get_json() try: name = data.get('name') score = data.get('score') signature = bytes.fromhex(data.get('signatur

## Concept

Get the jump on your enemies in this side scrolling game. https://pzero-adventures-web.h4ck.ctfcompetition.com/ Hint: Can you score lower than zero? The sources were attached. Click to expand app.py import re from flask import Flask, request from flask_json import FlaskJSON, json_response from util import verify, sign as _sign KEY_ID = 'pzero-adventures' FLAG = 'REDACTED' app = Flask(name) json = FlaskJSON(app) json.init_app(app) highscores = [] @app.route("/") def main(): return open('index.html').read() @app.route("/api/highscores") def get_highscores(): global highscores return json_response(200, data_=[{ 'name': h.get('name'), 'score': h.get('score') } for h in highscores]) @app.route("/api/highscores", methods=["post"]) def post_highscore(): global highscores data = request.get_json() try: name = data.get('name') score = data.get('score') signature = bytes.fromhex(data.get('signatur

## Objective

Reproduce the documented solution for Episode 5: Challenge 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, wget, python, openssl, gmpy2, pycryptodome

## Phases

### exploitation: Solution

The attached website contained a cute interactive side-scroller game. Once the player died, they got the chance to submit their name to the highscore list. Submitting a score works as follows: First, the front-end submits the name and score to a signing API: Then, it takes the signature and resubmits it to the highscore API: From inspecting the sources we see that it's possible to read the flag if we can submit a negative score: However the /api/sign API won't sign a negative score: Note that th

```python
if score < 0:
    # FIX(mystiz): I heard that some players are so strong that the score is overflown.
    #              I'll send them the flag and hope the players are satisfied for now...
    return {"message": f"You performed so well so that you triggered an integer overflow! This is your flag: {FLAG}"}
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/h4ck1ng.google/EP005/Challenge_02]
└─$ curl 'https://pzero-adventures-web.h4ck.ctfcompetition.com/api/sign' -X POST -H 'Content-Type: application/json' --d
ata-raw '{"name":"ABC","score":16}'
{"signature":"4477dca23d6fd861e6517db9a154db55868873da0c29feec20023fe148831b99f19eca86f29bfcdb436de5469aeacc905b8789ecfb470ee0fb8aa91f9a3bec2ffbcecc07c2f2a114c9b101d333bdc23e1a169441173a0ba7f79802cf3349b9458a181afe728657de3066a5699f9530d1f3ae6fb28a129f4c0fbbce5d62c4701337887700948ab67da0db15e55efa6adb066827f77a2079e2c0de72e2b276f3ae5d90ccb9f863cb897205b8c8e8a14568c40a2e3801a601af562074543f9cb6d02f278260b6e870c8c5188b211cafa5bcf1a134cdaefba1a564f3df6cf5f670dd72e675cbd922c67f8d6f34b3f92b18df06e788860d2249f415ba49291aed11be"}
...
┌──(user@kali)-[/media/sf_CTFs/h4ck1ng.google/EP005/Challenge_02]
└─$ curl 'https://pzero-adventures-web.h4ck.ctfcompetition.com/api/highscores' -X POST -H 'Content-Type: application/json' --data-raw '{"name":"ABC","score":16,"signature":"4477dca23d6fd861e6517db9a154db55868873da0c29feec20023fe148831b99f19eca86f29bfcdb436de5469aeacc905b8789ecfb470ee0fb8aa91f9a3bec2ffbcecc07c2f2a114c9b101d333bdc23e1a169441173a0ba7f79802cf3349b9458a181afe72865

### exploitation: Solution (command 2)

The attached website contained a cute interactive side-scroller game. Once the player died, they got the chance to submit their name to the highscore list. Submitting a score works as follows: First, the front-end submits the name and score to a signing API: Then, it takes the signature and resubmits it to the highscore API: From inspecting the sources we see that it's possible to read the flag if we can submit a negative score: However the /api/sign API won't sign a negative score: Note that th

```python
if type(score) != int or score < 0:
    return json_response(400, text="invalid score")
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/h4ck1ng.google/EP005/Challenge_02]
└─$ curl 'https://pzero-adventures-web.h4ck.ctfcompetition.com/api/sign' -X POST -H 'Content-Type: application/json' --d
ata-raw '{"name":"ABC","score":16}'
{"signature":"4477dca23d6fd861e6517db9a154db55868873da0c29feec20023fe148831b99f19eca86f29bfcdb436de5469aeacc905b8789ecfb470ee0fb8aa91f9a3bec2ffbcecc07c2f2a114c9b101d333bdc23e1a169441173a0ba7f79802cf3349b9458a181afe728657de3066a5699f9530d1f3ae6fb28a129f4c0fbbce5d62c4701337887700948ab67da0db15e55efa6adb066827f77a2079e2c0de72e2b276f3ae5d90ccb9f863cb897205b8c8e8a14568c40a2e3801a601af562074543f9cb6d02f278260b6e870c8c5188b211cafa5bcf1a134cdaefba1a564f3df6cf5f670dd72e675cbd922c67f8d6f34b3f92b18df06e788860d2249f415ba49291aed11be"}
...
┌──(user@kali)-[/media/sf_CTFs/h4ck1ng.google/EP005/Challenge_02]
└─$ curl 'https://pzero-adventures-web.h4ck.ctfcompetition.com/api/highscores' -X POST -H 'Content-Type: application/json' --data-raw '{"name":"ABC","score":16,"signature":"4477dca23d6fd861e6517db9a154db55868873da0c29feec20023fe148831b99f19eca86f29bfcdb436de5469aeacc905b8789ecfb470ee0fb8aa91f9a3bec2ffbcecc07c2f2a114c9b101d333bdc23e1a169441173a0ba7f79802cf3349b9458a181afe72865

### exploitation: Solution (command 3)

The attached website contained a cute interactive side-scroller game. Once the player died, they got the chance to submit their name to the highscore list. Submitting a score works as follows: First, the front-end submits the name and score to a signing API: Then, it takes the signature and resubmits it to the highscore API: From inspecting the sources we see that it's possible to read the flag if we can submit a negative score: However the /api/sign API won't sign a negative score: Note that th

```python
if type(score) != int or not -2**16 <= score < 2**16:
    return json_response(400, text="invalid score")

try:
    verify(KEY_ID, name, score, signature)
except Exception as err:
    return json_response(400, text=err)
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/h4ck1ng.google/EP005/Challenge_02]
└─$ curl 'https://pzero-adventures-web.h4ck.ctfcompetition.com/api/sign' -X POST -H 'Content-Type: application/json' --d
ata-raw '{"name":"ABC","score":16}'
{"signature":"4477dca23d6fd861e6517db9a154db55868873da0c29feec20023fe148831b99f19eca86f29bfcdb436de5469aeacc905b8789ecfb470ee0fb8aa91f9a3bec2ffbcecc07c2f2a114c9b101d333bdc23e1a169441173a0ba7f79802cf3349b9458a181afe728657de3066a5699f9530d1f3ae6fb28a129f4c0fbbce5d62c4701337887700948ab67da0db15e55efa6adb066827f77a2079e2c0de72e2b276f3ae5d90ccb9f863cb897205b8c8e8a14568c40a2e3801a601af562074543f9cb6d02f278260b6e870c8c5188b211cafa5bcf1a134cdaefba1a564f3df6cf5f670dd72e675cbd922c67f8d6f34b3f92b18df06e788860d2249f415ba49291aed11be"}
...
┌──(user@kali)-[/media/sf_CTFs/h4ck1ng.google/EP005/Challenge_02]
└─$ curl 'https://pzero-adventures-web.h4ck.ctfcompetition.com/api/highscores' -X POST -H 'Content-Type: application/json' --data-raw '{"name":"ABC","score":16,"signature":"4477dca23d6fd861e6517db9a154db55868873da0c29feec20023fe148831b99f19eca86f29bfcdb436de5469aeacc905b8789ecfb470ee0fb8aa91f9a3bec2ffbcecc07c2f2a114c9b101d333bdc23e1a169441173a0ba7f79802cf3349b9458a181afe72865

## Source

- Repository: `Dvd848/CTFs`
- Path: `2022_H4CK1NG_G00GL3/e05c02.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_H4CK1NG_G00GL3/e05c02.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
