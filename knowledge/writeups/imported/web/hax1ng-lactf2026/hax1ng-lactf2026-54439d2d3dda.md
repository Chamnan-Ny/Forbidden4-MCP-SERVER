# ad-note Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DF3424168D65CD5`
> Repository: hax1ng/LACTF2026
> Original path: web/ad_note/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/web/ad_note/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

XS-Leak via iframe name injection. Inject name attribute on ad iframes only, then count them using window.open() targeting to detect whether a note matches a search prefix.

## Concept

XS-Leak via iframe name injection. Inject name attribute on ad iframes only, then count them using window.open() targeting to detect whether a note matches a search prefix.

## Objective

Reproduce the documented solution for ad-note Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Bug (ads.js:34-40)
- The Bug (ads.js:34-40) (command 2)

## Tools

python

## Phases

### analysis: The Bug (ads.js:34-40)

URL params are sorted alphabetically. The first param key becomes the attribute name, and the referrerPolicy value becomes the attribute value. Example: propName = "name" trustedValue = "leak_frame" Result: iframe.setAttribute("name", "leak_frame") All ad iframes get name="leak_frame". Note iframes don't go through setReferrerPolicy, so they don't get the name.

```javascript
setReferrerPolicy(iframe) {
    const params = new URLSearchParams(window.location.search);
    const policy = params.get('referrerPolicy');
    const propName = Array.from(params.keys())[0];  // BUG: First sorted param key!
    const trustedValue = trustedPolicy.createHTML(policy);
    iframe.setAttribute(propName, trustedValue);  // Arbitrary attribute!
    return iframe;
}
```

### analysis: The Bug (ads.js:34-40) (command 2)

URL params are sorted alphabetically. The first param key becomes the attribute name, and the referrerPolicy value becomes the attribute value. Example: propName = "name" trustedValue = "leak_frame" Result: iframe.setAttribute("name", "leak_frame") All ad iframes get name="leak_frame". Note iframes don't go through setReferrerPolicy, so they don't get the name.

Documented artifact:
?name=x&referrerPolicy=leak_frame

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `web/ad_note/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/web/ad_note/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
