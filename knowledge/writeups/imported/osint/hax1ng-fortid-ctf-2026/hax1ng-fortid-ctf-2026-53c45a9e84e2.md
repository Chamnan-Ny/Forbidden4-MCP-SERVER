# Melankonimir

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98964FA203DF228B`
> Repository: hax1ng/fortid-ctf-2026
> Original path: osint/melankonimir/README.md
> Source: https://github.com/hax1ng/fortid-ctf-2026/blob/974ccc47ea3deba589d771499d692bb5cba86c5e/osint/melankonimir/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** Unknown
**Difficulty:** 

## Description

A single image, images/handout.jpg, and one gloomy line of flavour text: She dwells with Beauty—Beauty that must die. The quote is from Keats' *Ode on Melancholy* — it sets the mood and the title but doesn't point at the flag. The real starting point is the file itself.

## Concept

Reproduce the documented solution for Melankonimir and recover the flag.

## Objective

Reproduce the documented solution for Melankonimir and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Initial analysis — read the metadata
- Flag retrieval
- Path summary

## Tools

file, exiftool

## Phases

### analysis: Initial analysis — read the metadata

Images carry metadata (camera, software, comments, identifiers). ExifTool on the handout: Most fields describe how the abandoned-hospital image was AI-generated. The one that matters is near the end: Far too specific to be noise. Civitai hosts AI models and generated images, and 144093319 is an image ID.

```bash
exiftool -a -G1 -s handout.jpg
```

**Expected:** [XMP-dc] Identifier : Civitai image reference 144093319

### flag_recovery: Flag retrieval

The Hacking custom exercise uses an image of someone at a computer. The flag is printed in small text along its bottom-left edge: De-leeted: *"Hacking is the Heviest Exercise"* — "Heviest" deliberately keeps the spelling of Hevy, the service that closed the trail.

### analysis: Path summary

Perform the documented Path summary step.

**Expected:** handout.jpg
  -> EXIF/XMP identifier -> Civitai image 144093319
  -> user promptimirgenerativic
  -> same username on Tumblr ("Lost and forgotten")
  -> post UUIDs used as ChatGPT /share/ IDs
  -> workout-app conversation recommends Hevy
  -> Hevy user pr0mpt1m1r
  -> custom exercise "Hacking"
  -> flag printed in its image

## Lessons Learned

- Always run exiftool first — an XMP Identifier pointing at a specific
- A unique username is a cross-platform pivot: reuse it verbatim on other
- Recognise service-specific ID shapes — a UUID next to a "smart friend" hint is
- OSINT is rarely one hard search; it's noticing a trail of small clues across

## Source

- Repository: `hax1ng/fortid-ctf-2026`
- Path: `osint/melankonimir/README.md`
- Commit: `974ccc47ea3deba589d771499d692bb5cba86c5e`
- URL: https://github.com/hax1ng/fortid-ctf-2026/blob/974ccc47ea3deba589d771499d692bb5cba86c5e/osint/melankonimir/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
