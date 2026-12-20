# Client Side is Still Bad

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E8D9FE7AA081802`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Web Exploitation/Client Side is Still Bad/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Web%20Exploitation/Client%20Side%20is%20Still%20Bad/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I forgot my password again, but this time there doesn't seem to be a reset, can you help me? (link)

## Concept

I forgot my password again, but this time there doesn't seem to be a reset, can you help me? (link)

## Objective

Reproduce the documented solution for Client Side is Still Bad and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Inspect element and piece the flag together

```js
function verify() {
	checkpass = document.getElementById("pass").value;
	split = 4;
	if (checkpass.substring(split * 7, split * 8) == '}') {
		if (checkpass.substring(split * 6, split * 7) == 'd366') {
			if (checkpass.substring(split * 5, split * 6) == 'd_3b') {
				if (checkpass.substring(split * 4, split * 5) == 's_ba') {
					if (checkpass.substring(split * 3, split * 4) == 'nt_i') {
						if (checkpass.substring(split * 2, split * 3) == 'clie') {
							if (checkpass.substring(split, split * 2) == '<REDACTED_FLAG>') {
								if (checkpass.substring(0, split) == 'pico') {
									alert("You got the flag!")
								}
							}
						}

					}
				}
			}
		}
	} else {
		alert("Incorrect password");
	}
}
```

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Web Exploitation/Client Side is Still Bad/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Web%20Exploitation/Client%20Side%20is%20Still%20Bad/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
