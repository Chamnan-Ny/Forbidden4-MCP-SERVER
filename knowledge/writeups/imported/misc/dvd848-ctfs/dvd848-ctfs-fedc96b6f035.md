# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D256479F73183BF4`
> Repository: Dvd848/CTFs
> Original path: 2019_BSidesTLV/Break_the_ReCaptcha.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_BSidesTLV/Break_the_ReCaptcha.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2019 BSidesTLV
**Difficulty:** 

## Description

Public 2019 bsidestlv write-up for Imported HTML.

## Concept

Public 2019 bsidestlv write-up for Imported HTML.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
We can use the browser developer tools in order to inspect what's happening under the hood:

We have an initial call to `anchor`, then for each attempt at entering a password, a call to `reload` and `verify`.

Diving into the requests and responses, we can see that a token received from `anchor` is being passed again during `reload`, and some data from `reload` gets sent in `verify` (which belongs to the actual website and isn't part of the ReCaptcha service).

We can mimic the same behavior with the following script:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** After some time, the following result is returned:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
ReCaptcha is a real-life service, so what's the vulnerability that allowed this?
Based on the flag value, we assume it's related to the "BOT Score":

> reCAPTCHA v3 returns a score (1.0 is very likely a good interaction, 0.0 is very likely a bot). Based on the score, you can take variable action in the context of your site. Every site is different [...] As reCAPTCHA v3 doesn't ever interrupt the user flow, you can first run reCAPTCHA without taking action and then decide on thresholds by looking at your traffic in the admin console. By default, you can use a threshold of 0.5. 
> 
> (Source: [Official Documentation](https://developers.google.com/recaptcha/docs/v3))

The score threshold must have been set to ~0 in order to allow us to automate this process.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_BSidesTLV/Break_the_ReCaptcha.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_BSidesTLV/Break_the_ReCaptcha.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
