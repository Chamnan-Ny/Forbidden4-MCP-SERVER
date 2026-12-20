# IIT BHU Codefest CTF - The Wine & Wall Sculpture Writeup (OSINT)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E69702E5BE714BC`
> Repository: Pranav-m7/Codefest-CTF-IITBHU-Writeups
> Original path: wine-wall-sculpture/README.md
> Source: https://github.com/Pranav-m7/Codefest-CTF-IITBHU-Writeups/blob/6a8da929b3db37a3708454156a5445ddf71548d4/wine-wall-sculpture/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** Instagram %7C 3D Warehouse orange
**Difficulty:** medium

## Description

Challenge: Identify the restaurant, the designer of its wall sculpture, and the precise length of the artwork. Provided: An image showing a distinctive wall sculpture in what appears to be a restaurant setting This advanced OSINT challenge requires multi-platform investigation, combining visual intelligence with technical metadata extraction to piece together three distinct data points.

## Concept

SketchUp Free - View and measure 3D Warehouse models Blender - Open various 3D file formats ExifTool - Extract metadata from images and files

## Objective

The challenge requires identifying three specific pieces of information: 1. Restaurant Name - Where is this sculpture located? 2. Designer Name - Who created this artwork? 3. Precise Length - What are the exact dimensions of the sculpture? All three components must be discovered through open-source intelligence gathering and combined into a single flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Multi-Platform Investigation
- Single-source OSINT is rarely sufficient for complex challenges
- This challenge required three distinct platforms: Reverse Image Search → Instagram → 3D Warehouse
- Each platform provided a specific piece of the puzzle
- 2. Social Media as Location Intelligence
- Instagram handles often directly reveal business names
- Restaurant and business accounts showcase distinctive features
- Interior design photos provide visual confirmation

## Tools

file, exiftool

## Phases

### analysis: The Breakthrough

The search results directly linked the image to an Instagram handle:

**Expected:** @felukabeirut

### analysis: Search Strategy

With the specific restaurant name confirmed via Instagram, I needed to find technical specifications of the art piece. Standard image searches wouldn't provide dimensional data, so I pivoted to 3D model repositories. Search Query: Rationale: Architectural firms often upload 3D models of custom installations SketchUp's 3D Warehouse is a common repository for commercial projects Models include metadata like dimensions, materials, and designer credits

**Expected:** Feluka Seafood Restaurant wall sculpture 3D model

### analysis: Finding the Designer

I opened the model page on 3D Warehouse and carefully read the Model Description provided by the uploader willytheboy. Text Found: Extracted Value: Waleed Abu Nassar Verification: Name appears in the official model description Consistent with Lebanese architectural design credits Cross-referenced with architectural databases (optional verification)

**Expected:** "Thematic Abstract Fish Sculpture designed by Waleed Abu Nassar 
for Feluka seafood restaurant..."

### analysis: Assembly

Formatting Notes: Underscores separate components Designer's full name included with underscores replacing spaces Numerical precision maintained (298.9, not rounded) Capitalization preserved as found in source

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- What We Learned:

## Source

- Repository: `Pranav-m7/Codefest-CTF-IITBHU-Writeups`
- Path: `wine-wall-sculpture/README.md`
- Commit: `6a8da929b3db37a3708454156a5445ddf71548d4`
- URL: https://github.com/Pranav-m7/Codefest-CTF-IITBHU-Writeups/blob/6a8da929b3db37a3708454156a5445ddf71548d4/wine-wall-sculpture/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
