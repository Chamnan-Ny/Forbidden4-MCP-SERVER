# Shodan.io

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EAAA86D4DC1D9567`
> Repository: RameenMughal/TryHackMeWriteups
> Original path: Tools and Software/Shodanio.md
> Source: https://github.com/RameenMughal/TryHackMeWriteups/blob/3b3c5f288d76cc331ff7270f1f010863868a9580/Tools%20and%20Software/Shodanio.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

Shodan.io is a search engine for the Internet of Things. Shodan scans the whole internet and indexes the services run on each IP address.

## Concept

Shodan.io is a search engine for the Internet of Things. Shodan scans the whole internet and indexes the services run on each IP address.

## Objective

Reproduce the documented solution for Shodan.io and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting Started

## Phases

### analysis: Getting Started

Devices run services, and Shodan stores information about them. The information is stored in a banner. It’s the most fundamental part of Shodan. An example banner looks like: We’re looking at the output of a single port, which includes information about the IP and authentication details.

Documented artifact:
{
  "data": "Moxa Nport Device",
  "Status": "Authentication disabled",
  "Name": "NP5232I_4728",
  "MAC": "00:90:e8:47:10:2d",
  "ip_str": "{target_ip}",
  "port": 4800,
  "org": "Starhub Mobile",
  "location":
   {
            "country_code": "SG"
         }
}

**Expected:** output of a single port, which includes information about the IP and authentication details.

## Source

- Repository: `RameenMughal/TryHackMeWriteups`
- Path: `Tools and Software/Shodanio.md`
- Commit: `3b3c5f288d76cc331ff7270f1f010863868a9580`
- URL: https://github.com/RameenMughal/TryHackMeWriteups/blob/3b3c5f288d76cc331ff7270f1f010863868a9580/Tools%20and%20Software/Shodanio.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
