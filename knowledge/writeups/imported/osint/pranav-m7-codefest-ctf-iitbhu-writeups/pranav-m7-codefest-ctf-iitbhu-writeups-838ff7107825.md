# IIT BHU Codefest CTF - Nice Jam Writeup (OSINT)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77ADA416CC6BB82C`
> Repository: Pranav-m7/Codefest-CTF-IITBHU-Writeups
> Original path: nice-jam/README.md
> Source: https://github.com/Pranav-m7/Codefest-CTF-IITBHU-Writeups/blob/6a8da929b3db37a3708454156a5445ddf71548d4/nice-jam/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** Amazon Reviews orange
**Difficulty:** easy

## Description

"I saw this review online and ordered the same jam." Goal: Find the flavor of the jam and the person who made the order. Provided: An image of a jam jar This classic OSINT challenge requires identifying a physical product from visual data and then tracking down its digital footprint through online reviews.

## Concept

The challenge provided an image of a jam jar and a hint about an "online review." This immediately suggests a two-phase approach:

## Objective

Reproduce the documented solution for IIT BHU Codefest CTF - Nice Jam Writeup (OSINT) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Reverse Image Search
- Step 2: Locating the Product Source
- Step 3: Review Enumeration

## Tools

file

## Phases

### analysis: Step 1: Reverse Image Search

The first step in any visual OSINT challenge is to leverage reverse image search technology. Tools Available: Google Lens (Best for commercial products) Yandex Images (Good for international products) TinEye (Best for exact image matches) Process: 1. Upload the challenge image to Google Lens 2. Analyze the results for product matches Result: The search results immediately identified the brand and product line: Visual Indicators: Distinctive burlap-style label design "THE DUTCH KETTLE" branding "

**Expected:** The Dutch Kettle Amish Homemade Style Jams

### exploitation: Step 2: Locating the Product Source

Once the brand was identified, the next step was to find where this product is sold and reviewed online. Search Strategy: Why Amazon? Largest e-commerce platform with extensive review system Challenge mentions "review online" and "ordered" Amazon reviews are publicly indexable and searchable Target Located: I found the specific Amazon listing for the Black Raspberry Seedless Jam variety, which matched the visual details in the challenge image: Dark purple/black color visible through the jar Cons

**Expected:** Search Query: "The Dutch Kettle Amish Homemade Style Jam Amazon"

### enumeration: Step 3: Review Enumeration

The challenge description explicitly mentioned: "I saw this review online." Process: 1. Navigate to the Customer Reviews section of the Amazon product page 2. Scan through reviews looking for: Recent activity Verified purchases Reviewer names that could be part of the flag Finding: I identified a review posted by a user named: Note: In real OSINT scenarios, always respect privacy and terms of service. This challenge uses publicly available information for educational purposes.

**Expected:** Beth Oliveri

## Lessons Learned

- What We Learned:

## Source

- Repository: `Pranav-m7/Codefest-CTF-IITBHU-Writeups`
- Path: `nice-jam/README.md`
- Commit: `6a8da929b3db37a3708454156a5445ddf71548d4`
- URL: https://github.com/Pranav-m7/Codefest-CTF-IITBHU-Writeups/blob/6a8da929b3db37a3708454156a5445ddf71548d4/nice-jam/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
