# CTF Forensics - 3D Printing / CAD File Forensics - G-code Side View Visualization (0xFun 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A3B1AF68F5669B3`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/3d-printing.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/3d-printing.md#g-code-side-view-visualization-0xfun-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(PrintedParts): Plot X vs Z (side view) with Y filtering. Extrusion segments at specific Y ranges form readable text.

## Concept

Apply the documented G-code Side View Visualization (0xFun 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented G-code Side View Visualization (0xFun 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (PrintedParts): Plot X vs Z (side view) with Y filtering. Extrusion segments at specific Y ranges form readable text.
- G-code Side View Visualization (0xFun 2026)

## Phases

### analysis: Recognize G-code Side View Visualization (0xFun 2026)

(PrintedParts): Plot X vs Z (side view) with Y filtering. Extrusion segments at specific Y ranges form readable text.

### exploitation: G-code Side View Visualization (0xFun 2026)

Apply the documented g-code side view visualization (0xfun 2026) technique with challenge-specific parameters and inspect the result.

```bash
# Extract XY coordinates from G-code
grep "^G1" output.gcode | awk '{print $2, $3}' > coords.txt
# Plot with matplotlib for visual patterns
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/3d-printing.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/3d-printing.md#g-code-side-view-visualization-0xfun-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
