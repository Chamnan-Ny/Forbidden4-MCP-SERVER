# You Scanned WHAT?!? Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-902BFA2F7E35BD58`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: forensics/You Scanned WHAT!/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/forensics/You%20Scanned%20WHAT!/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

The first step of this challenge, which is arguably the hardest, is to deduce that this file is an xray scan. The scan file includes the following schema: The projections table contains angle_degrees, detector_count, and light_values. angle_degrees refers to what angle the scan was taken from in relation to the object, detector_count specifies how many measurements were recorded at that angle, and light_values contains those measurements. Through google searches and research, you can deduce that these three variables closely resemble a 2D xray scan. This is due to having 180 degrees of angles of a scan, lots of something being detected, and storing the values of each detector at every angle.

## Concept

The first step of this challenge, which is arguably the hardest, is to deduce that this file is an xray scan. The scan file includes the following schema: The projections table contains angle_degrees, detector_count, and light_values. angle_degrees refers to what angle the scan was taken from in relation to the object, detector_count specifies how many measurements were recorded at that angle, and light_values contains those measurements. Through google searches and research, you can deduce that these three variables closely resemble a 2D xray scan. This is due to having 180 degrees of angles of a scan, lots of something being detected, and storing the values of each detector at every angle.

## Objective

Reproduce the documented solution for You Scanned WHAT?!? Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: JAGIC
- Author: JAGIC (command 2)
- Author: JAGIC (command 3)

## Tools

file

## Phases

### analysis: Author: JAGIC

The first step of this challenge, which is arguably the hardest, is to deduce that this file is an xray scan. The scan file includes the following schema: The projections table contains angle_degrees, detector_count, and light_values. angle_degrees refers to what angle the scan was taken from in relation to the object, detector_count specifies how many measurements were recorded at that angle, and light_values contains those measurements. Through google searches and research, you can deduce that

Documented artifact:
sqlite> .schema
CREATE TABLE projections (
                angle_degrees INTEGER PRIMARY KEY,
                detector_count INTEGER NOT NULL,
                light_values TEXT NOT NULL
            );
sqlite>

**Expected:** show brighter on an xray scan.

### analysis: Author: JAGIC (command 2)

The first step of this challenge, which is arguably the hardest, is to deduce that this file is an xray scan. The scan file includes the following schema: The projections table contains angle_degrees, detector_count, and light_values. angle_degrees refers to what angle the scan was taken from in relation to the object, detector_count specifies how many measurements were recorded at that angle, and light_values contains those measurements. Through google searches and research, you can deduce that

Documented artifact:
sqlite> select detector_count From projections Where angle_degrees == 0;
497
sqlite> select detector_count From projections Where angle_degrees == 90;
215
sqlite>

**Expected:** show brighter on an xray scan.

### analysis: Author: JAGIC (command 3)

The first step of this challenge, which is arguably the hardest, is to deduce that this file is an xray scan. The scan file includes the following schema: The projections table contains angle_degrees, detector_count, and light_values. angle_degrees refers to what angle the scan was taken from in relation to the object, detector_count specifies how many measurements were recorded at that angle, and light_values contains those measurements. Through google searches and research, you can deduce that

Documented artifact:
sqlite> select detector_count From projections Where angle_degrees == 91;
225
sqlite> select detector_count From projections Where angle_degrees == 89;
225
sqlite>

**Expected:** show brighter on an xray scan.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `forensics/You Scanned WHAT!/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/forensics/You%20Scanned%20WHAT!/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
