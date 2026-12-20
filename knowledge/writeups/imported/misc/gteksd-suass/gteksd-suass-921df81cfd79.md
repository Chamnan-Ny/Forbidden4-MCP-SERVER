# GTekSD Tenable CIS Report Generator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C935816C7A3EFBC`
> Repository: GTekSD/SUASS
> Original path: CIS Benchmarks/CIS Report Generator/README.md
> Source: https://github.com/GTekSD/SUASS/blob/3b34d746d7d4b257c1a040763e0c6d3611decd3d/CIS%20Benchmarks/CIS%20Report%20Generator/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Microsoft Excel 217346
**Difficulty:** 

## Description

Why use this tool Features Supported operating systems Requirements Input format Installation How to use Output Status legend OS-specific overrides Customising the override lists Adding a new OS Troubleshooting FAQ Roadmap Security and macro notes Disclaimer License and copyright Developer

## Concept

Why use this tool Features Supported operating systems Requirements Input format Installation How to use Output Status legend OS-specific overrides Customising the override lists Adding a new OS Troubleshooting FAQ Roadmap Security and macro notes Disclaimer License and copyright Developer

## Objective

This tool is provided as is, without warranty of any kind. The override lists reflect a specific reporting policy and are not part of the official CIS Benchmarks or of Tenable's output. Check the lists against your own policy before using a report for an audit or sign-off. CIS and Tenable are trademarks of their respective owners; this project is not affiliated with or endorsed by either.

## Prerequisites

- Windows PC with Microsoft Excel (Microsoft 365, 2019 or later recommended). Macros enabled in Excel. A Tenable compliance scan result exported to CSV or Excel (see Input format). The macro uses Scripting.Dictionary, which is available on Windows. It is not supported on Excel for Mac or Excel Online.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Output
- Customising the override lists
- Adding a new OS

## Tools

file

## Phases

### analysis: Output

The report file is named: It contains two sheets. Formatted_Report Sorted by control number. Under each host: the raw Tenable result, the final status, and the actual value found. Header row is frozen and filterable. About_GTekSD: report scope, generation time, user, and copyright notice. The Formatted_Report sheet is also added to your source workbook, and replaced on each run.

Documented artifact:
GTekSD_CIS_Report__.xlsx

### analysis: Customising the override lists

1. Open the VBA editor (Alt + F11) and find LoadOverrides. 2. Locate the Case block for your OS. 3. Add or remove control names in the matching AddList call. Use the title text, for example: Matching ignores case, a leading (L1) or (L2) tag, and a trailing (Automated), (Manual) or (MS only). Keep a comma and the _ line continuation at the end of every line except the last one in each list.

Documented artifact:
"Ensure AIDE is installed", _

### analysis: Adding a new OS

1. Add an entry macro: 2. Add a matching Case "WIN2022" block in LoadOverrides, with its lists. 3. If you need a new status, add a constant such as ST_NEW, give it a colour in the "Colour status" section, and use it in AddList.

Documented artifact:
Sub Generate_Tenable_CIS_Report_WIN2022()
    BuildReport "WIN2022"
End Sub

## Source

- Repository: `GTekSD/SUASS`
- Path: `CIS Benchmarks/CIS Report Generator/README.md`
- Commit: `3b34d746d7d4b257c1a040763e0c6d3611decd3d`
- URL: https://github.com/GTekSD/SUASS/blob/3b34d746d7d4b257c1a040763e0c6d3611decd3d/CIS%20Benchmarks/CIS%20Report%20Generator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
