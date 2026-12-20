# Ship Me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-772BF1152B2B562B`
> Repository: hax1ng/the-few-chosen-ctf-2026
> Original path: misc/ship-me/challenge.md
> Source: https://github.com/hax1ng/the-few-chosen-ctf-2026/blob/05d15b328273d9b78e4d1a7f661c9691d075a513/misc/ship-me/challenge.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

They can throw away your package! Be careful Challenge detail: You app will be installed using adb install -g path and the flag will be a shipment: Service: https://android.koth.pro/

## Concept

Reproduce the documented solution for Ship Me and recover the flag.

## Objective

Reproduce the documented solution for Ship Me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Documented command 1

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
am start -n me.ship/.MainActivity --eu package 'shipme://cargo/?name=FAKE_FLAG_HERE&origin=challenge'
```

## Source

- Repository: `hax1ng/the-few-chosen-ctf-2026`
- Path: `misc/ship-me/challenge.md`
- Commit: `05d15b328273d9b78e4d1a7f661c9691d075a513`
- URL: https://github.com/hax1ng/the-few-chosen-ctf-2026/blob/05d15b328273d9b78e4d1a7f661c9691d075a513/misc/ship-me/challenge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
