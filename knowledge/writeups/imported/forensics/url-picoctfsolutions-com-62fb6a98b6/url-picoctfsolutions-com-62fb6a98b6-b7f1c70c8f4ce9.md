# Blast from the past picoCTF 2024 Solution - picoctf 2024 blast from the past

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-24691CB3B92966D8`
> Repository: url/picoctfsolutions-com-62fb6a98b6
> Original path: https://picoctfsolutions.com/picoctf-2024-blast-from-the-past
> Source: https://picoctfsolutions.com/picoctf-2024-blast-from-the-past
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The judge for these pictures is a real fan of antiques. Can you age this photo to the specifications? Set the timestamps on this picture to 1970:01:01 00:00:00.001+00:00 with as much precision as possible for each timestamp. In this example, +00:00 is a timezone adjustment. Any timezone is acceptable as long as the time is equivalent. As an example, this timestamp is acceptable as well: 1969:12:31 19:00:00.001-05:00. For timestamps without a timezone adjustment, put them in GMT time (+00:00). The checker program provides the timestamp needed for each.

## Concept

The judge for these pictures is a real fan of antiques. Can you age this photo to the specifications? Set the timestamps on this picture to 1970:01:01 00:00:00.001+00:00 with as much precision as possible for each timestamp. In this example, +00:00 is a timezone adjustment. Any timezone is acceptable as long as the time is equivalent. As an example, this timestamp is acceptable as well: 1969:12:31 19:00:00.001-05:00. For timestamps without a timezone adjustment, put them in GMT time (+00:00). The checker program provides the timestamp needed for each.

## Objective

Apply the documented picoctf 2024 blast from the past technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The judge for these pictures is a real fan of antiques. Can you age this photo to the specifications? Set the timestamps on this picture to 1970:01:01 00:00:00.001+00:00 with as mu
- picoctf 2024 blast from the past

## Tools

wget, exiftool

## Phases

### analysis: Recognize picoctf 2024 blast from the past

The judge for these pictures is a real fan of antiques. Can you age this photo to the specifications? Set the timestamps on this picture to 1970:01:01 00:00:00.001+00:00 with as much precision as possible for each timestamp. In this example, +00:00 is a timezone adjustment. Any timezone is acceptable as long as the time is equivalent. As an example, this timestamp is acceptable as well: 1969:12:31 19:00:00.001-05:00. For timestamps without a timezone adjustment, put them in GMT time (+00:00). The checker program provides the timestamp needed for each.

### exploitation: picoctf 2024 blast from the past

Apply the documented picoctf 2024 blast from the past technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c_mimas/91/original.jpg
 -O
 original_modified.jpg
```

## Source

- Repository: `url/picoctfsolutions-com-62fb6a98b6`
- Path: `https://picoctfsolutions.com/picoctf-2024-blast-from-the-past`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-blast-from-the-past

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
