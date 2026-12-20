# OBJECTIVE 4 - Recover the Web Ring

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-71E318ACF9F027F7`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2022
> Original path: OBJECTIVE 4 - Recover the Web Ring/OBJECTIVE_4F-Glamtariels_Fountain.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%204%20-%20Recover%20the%20Web%20Ring/OBJECTIVE_4F-Glamtariels_Fountain.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** SANS Holiday Hack Challenge 2022
**Difficulty:** 

## Description

Stare into Glamtariel’s fountain and see if you can find the ring! What is the filename of the ring she presents you? Talk to Hal Tandybuck in the Web Ring for hints.

## Concept

Stare into Glamtariel’s fountain and see if you can find the ring! What is the filename of the ring she presents you? Talk to Hal Tandybuck in the Web Ring for hints.

## Objective

Reproduce the documented solution for OBJECTIVE 4 - Recover the Web Ring and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- Silverring.txt:
- Goldring_to_be_deleted.txt:

## Tools

burpsuite, file

## Phases

### analysis: PROCEDURE :

Based on the hints we are given for this objective it looks like we’re going to need to use XML injection to crack this. We are presented with an image of Glamtariel and one of her fountain and a number of objects we can drag onto either one of them. For every item we drag the fountain and Glamtariel give us some information – some of the words are in CAPS and one of the hints seems to indicate that we should pay special attention to these words: PATH, TRAFFIC FLIES, TAMPER, APP , TYPE, SIMPLE F

```bash
/static/css/
/static/images/
/static/js
```

**Expected:** we see that the site is using json to format its messages.

### analysis: PROCEDURE : (command 2)

Based on the hints we are given for this objective it looks like we’re going to need to use XML injection to crack this. We are presented with an image of Glamtariel and one of her fountain and a number of objects we can drag onto either one of them. For every item we drag the fountain and Glamtariel give us some information – some of the words are in CAPS and one of the hints seems to indicate that we should pay special attention to these words: PATH, TRAFFIC FLIES, TAMPER, APP , TYPE, SIMPLE F

Documented artifact:

 ]>

	&ent;
	xml
	princess

**Expected:** we see that the site is using json to format its messages.

### analysis: Silverring.txt:

Now things are surely getting interesting – there’s a fifth ring which is set to be deleted – maybe we can have a peek into goldring_to_be_deleted.txt using the same XXE method...

**Expected:** "appResp": "I'd so love to add that silver ring to my collection, but what's this? Someone has defiled my red ring! Click it out of the way please!.^Can't say that looks good. Someone has been up to no good. Probably that miserable Grinchum!",
  "droppedOn": "none",
  "visit":"static/images/x_phial_pholder_2022/redring-supersupersecret928164.png,267px,127px"

### analysis: Goldring_to_be_deleted.txt:

"Hmmm, and I thought you wanted me to take a look at that pretty silver ring, but instead, you've made a pretty bold REQuest. That's ok, but even if I knew anything about such things, I'd only use a secret TYPE of tongue to discuss them.^She's definitely hiding something.", This is quite a cryptic message, but so far this objective has shown that looking at the words in CAPS helps point in the right direction. In this case we have REQTYPE. After spending hours hammering away at this objective –

Documented artifact:

 ]>

-	&ent;
- xml
+	img1
+	&ent;
	princess

**Expected:** "appResp": "No, really I couldn't. Really? I can have the beautiful silver ring? I shouldn't, but if you insist, I accept! In return, behold, one of Kringle's golden rings! Grinchum dropped this one nearby. Makes one wonder how 'precious' it really was to him. Though I haven't touched it myself, I've been keeping it safe until someone trustworthy such as yourself came along. Congratulations!^Wow, I have never seen that before! She must really trust you!",
  "droppedOn": "none",
  "visit":"static/images/x_phial_pholder_2022/goldring-morethansupertopsecret76394734.png,200px,290px"

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2022`
- Path: `OBJECTIVE 4 - Recover the Web Ring/OBJECTIVE_4F-Glamtariels_Fountain.md`
- Commit: `1eb9a8a538585b40527f5a3646aab6b6a6a3e079`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%204%20-%20Recover%20the%20Web%20Ring/OBJECTIVE_4F-Glamtariels_Fountain.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
