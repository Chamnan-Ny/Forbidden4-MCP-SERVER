# The Trial - LACTF 2025 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C18EBAB1A4F74F9C`
> Repository: hax1ng/LACTF2026
> Original path: web/the_trial/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/web/the_trial/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

I think the main takeaway from Kafka is that bureaucracy is bad? Or maybe it's that we live in a society. We're given a link to the-trial.chall.lac.tf and told to find a flag.

## Concept

I think the main takeaway from Kafka is that bureaucracy is bad? Or maybe it's that we live in a society. We're given a link to the-trial.chall.lac.tf and told to find a flag.

## Objective

Reproduce the documented solution for The Trial - LACTF 2025 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What's Going On?
- The Easy Way
- The Easy Way (command 2)

## Tools

curl

## Phases

### analysis: What's Going On?

As you drag the slider, the blank gets filled in with random-looking 4-letter combinations like "kjzh", "ljzh", "zjzh", etc. The idea seems to be: find the right slider position that spells out the word you want. Looking at the page source, there's some JavaScript doing the heavy lifting: This is basically converting the slider number into a 4-letter word using a scrambled alphabet. It's like counting in base-26, but instead of using A-Z, they're using their own custom letter order: kjzhcyprdoln

```javascript
const cm = "kjzhcyprdolnbgusfiawtqmxev";

function update() {
  let s = "";
  let n = val.value;  // slider value
  for (let i = 0; i < 4; i++) {
    s += cm[n % cm.length];
    n = Math.floor(n / cm.length);
  }
  disp.textContent = s;
}
```

### analysis: The Easy Way

Here's the thing about web challenges: just because there's a fancy UI doesn't mean you have to use it. When you click Submit, the page sends a POST request to /getflag with whatever word is displayed. The server doesn't care HOW you got that word - it just checks if it's correct. So... why not just ask for "flag" directly? And boom:

```bash
curl -X POST "https://the-trial.chall.lac.tf/getflag" \
     -d "word=flag" \
     -H "Content-Type: application/x-www-form-urlencoded"
```

### analysis: The Easy Way (command 2)

Here's the thing about web challenges: just because there's a fancy UI doesn't mean you have to use it. When you click Submit, the page sends a POST request to /getflag with whatever word is displayed. The server doesn't care HOW you got that word - it just checks if it's correct. So... why not just ask for "flag" directly? And boom:

Documented artifact:
Ah, you want the flag? Well here you go! <REDACTED_FLAG>

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `web/the_trial/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/web/the_trial/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
