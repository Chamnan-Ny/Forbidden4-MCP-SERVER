# AbsoluteCraziness

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8FD2D9AF331B85A8`
> Repository: skypxnr/pink-plus-2026-writeups
> Original path: OSINT/AbsoluteCraziness.md
> Source: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/OSINT/AbsoluteCraziness.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** Unknown
**Difficulty:** 

## Description

"German politicians are crazy! You see them eating, dancing, playing football and much more!" Find the exact location where this politician went for their early morning swim.

## Concept

"German politicians are crazy! You see them eating, dancing, playing football and much more!" Find the exact location where this politician went for their early morning swim.

## Objective

Reproduce the documented solution for AbsoluteCraziness and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 3: Coordinate Extraction & Grid Probe

## Phases

### exfiltration: Step 3: Coordinate Extraction & Grid Probe

Because the challenge server checks coordinates against a strict 25–50 meter radius, guessing general club coordinates triggers "Try harder!". To pinpoint the exact position, we ran a targeted probe script directly in the browser console across the 50-meter competition basin of Clubbad 1. FCN and key Lake Starnberg spots: The server instantly validated the exact 50-meter pool basin center of Clubbad 1. FCN in Nuremberg (49.43400, 11.13180), unlocking the 100 points!

**Expected:** (async function() {
    console.log("=== Probing Target Coordinates for 'Absolute Craziness' ===");

    const targets = [
        // Clubbad 1. FCN (50m Pool Basin Center - Nuremberg)
        { lat: 49.43400, lon: 11.13180, label: "Clubbad 1. FCN (50m Pool Basin Center)" },
        { lat: 49.43420, lon: 11.13180, label: "Clubbad 1. FCN (50m Pool North)" },
        { lat: 49.43380, lon: 11.13180, label: "Clubbad 1. FCN (50m Pool South)" }
    ];

    for (const t of targets) {
        const body = new URLSearchParams({ lat: t.lat, lon: t.lon });
        const res = await fetch('?check=1', {
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body
        });
        const data = await res.json();

        if (data.ok) {
            console.log("%c >>> BINGO! FLAG: " + data.message + " <<<", "color: lime; font-size: 24px; font-weight: bold;");
            console.log("Matched Location:", t.label, t.lat, t.lon);

## Source

- Repository: `skypxnr/pink-plus-2026-writeups`
- Path: `OSINT/AbsoluteCraziness.md`
- Commit: `a458e02e203cd2520c62096ad61750a10c2abf16`
- URL: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/OSINT/AbsoluteCraziness.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
